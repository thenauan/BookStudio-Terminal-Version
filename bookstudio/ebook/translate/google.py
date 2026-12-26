"""Tradução grátis com Google, sem chave.

Primeiro pelo endpoint público do Google Tradutor com o texto no corpo do pedido (POST): aceita lotes de
~4.500 caracteres, então são bem menos pedidos (mais rápido e menos bloqueios). Se ele recusar, o
deep-translator (outra página do Google, com o texto na URL e por isso em pedaços de até 1.800 caracteres).
Poucos pedidos simultâneos e pausas, para não ser bloqueado. Os parágrafos do lote são separados por
marcadores numerados; se o Google bagunçar a separação, o lote é refeito parágrafo a parágrafo.
"""

from __future__ import annotations

import asyncio
import json
import logging
import random
import re
import urllib.error
import urllib.parse
import urllib.request

import httpx

from .base import TranslateError, Translator

log = logging.getLogger(__name__)

SEP_RE = re.compile(r"\[\[\s*§?\s*(\d+)\s*\]\]")
MAX_CHARS = 4200          # lote pelo pedido direto (POST, sem limite de URL)
MAX_CHARS_URL = 1800      # deep-translator: o texto vai na URL (GET), que cresce ~3x com acentos codificados
PAUSE = 0.35
MAX_ATTEMPTS = 5
_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
_HTTP = httpx.Client(timeout=35.0, follow_redirects=True, headers={"User-Agent": _UA})


class _Limitado(Exception):
    """O Google recusou por excesso de pedidos (429)."""


def _direto(text: str, source: str, target: str) -> str:
    url = "https://translate.googleapis.com/translate_a/single"
    params = {"client": "gtx", "sl": source or "auto", "tl": target, "dt": "t", "ie": "UTF-8", "oe": "UTF-8"}
    r = _HTTP.post(url, params=params, data={"q": text})
    if r.status_code == 429:
        raise _Limitado()
    r.raise_for_status()
    dados = r.json()
    res = "".join(seg[0] for seg in (dados[0] or []) if seg and seg[0])
    if not res.strip():
        raise ValueError("tradução vazia")
    return res


class GoogleFreeTranslator(Translator):
    batch_chars = MAX_CHARS
    batch_units = 30
    keeps_tags = False  # o Google costuma mexer nos marcadores: usamos texto puro

    def __init__(self, source_google: str, target_google: str, parallel: int = 2):
        super().__init__(source_google, target_google, min(2, max(1, parallel)))
        self.limiter.min_interval = 0.55  # ritmo suave para evitar bloqueio 429 em livros longos
        self.engine_id = "google-free"
        self._source, self._target = source_google or "auto", target_google
        self._client = None  # deep-translator, só se o pedido direto falhar

    def _reserva(self, text: str) -> str:
        """deep-translator, em pedaços que cabem na URL (cortados entre parágrafos, que é onde ficam os marcadores)."""
        if self._client is None:
            from deep_translator import GoogleTranslator

            self._client = GoogleTranslator(source=self._source, target=self._target)
        if len(text) <= MAX_CHARS_URL:
            return self._client.translate(text) or ""
        pedacos, atual = [], ""
        for par in text.split("\n\n"):
            if atual and len(atual) + len(par) + 2 > MAX_CHARS_URL:
                pedacos.append(atual)
                atual = ""
            atual = f"{atual}\n\n{par}" if atual else par
        if atual:
            pedacos.append(atual)
        return "\n\n".join((self._client.translate(p) or "") for p in pedacos)

    def _uma_vez(self, text: str) -> str:
        try:
            return _direto(text, self._source, self._target)
        except _Limitado:
            raise
        except Exception as exc:  # noqa: BLE001 - endpoint fora do ar ou formato mudou: usa a reserva
            log.info("Google direto falhou (%s); usando o deep-translator", type(exc).__name__)
            return self._reserva(text)

    async def _translate_text(self, text: str) -> str:
        for attempt in range(MAX_ATTEMPTS):
            try:
                async with self.limiter:
                    result = await asyncio.to_thread(self._uma_vez, text)
                    await asyncio.sleep(PAUSE + random.uniform(0, 0.3))
                await self.limiter.success()
                if not result:
                    raise TranslateError("resposta vazia")
                return result
            except TranslateError:
                raise
            except Exception as exc:  # noqa: BLE001 - deep-translator lança vários tipos
                msg = str(exc).lower()
                wait = min(60.0, 2 ** (attempt + 1)) + random.uniform(0, 2)
                if isinstance(exc, _Limitado) or "too many" in msg or "429" in msg:
                    self.limiter.rate_limited()
                    wait = max(wait, 12.0 * (attempt + 1))
                    self.limiter.hold(wait)
                log.info("Google falhou (%s); esperando %.1fs", type(exc).__name__, wait)
                await asyncio.sleep(wait)
        raise TranslateError("O Google não respondeu depois de várias tentativas (possível bloqueio temporário).")

    async def _translate_long(self, text: str) -> str:
        """Parágrafo maior que o limite: traduz em pedaços de frases inteiras."""
        if len(text) <= MAX_CHARS:
            return await self._translate_text(text)
        sentences = re.split(r"(?<=[.!?…])\s+", text)
        chunks, cur = [], ""
        for s in sentences:
            while len(s) > MAX_CHARS:  # frase gigante: corta no espaço mais próximo
                cut = s.rfind(" ", 0, MAX_CHARS)
                cut = cut if cut > 0 else MAX_CHARS
                chunks.append(s[:cut])
                s = s[cut:].lstrip()
            if cur and len(cur) + len(s) + 1 > MAX_CHARS:
                chunks.append(cur)
                cur = ""
            cur = f"{cur} {s}".strip()
        if cur:
            chunks.append(cur)
        parts = [await self._translate_text(c) for c in chunks]
        return " ".join(parts)

    async def translate_batch(self, items: dict[str, str], context: str = "") -> dict[str, str]:
        keys = list(items)
        if len(keys) == 1:
            k = keys[0]
            return {k: await self._translate_long(items[k])}
        joined = "\n\n".join(f"[[§{k}]] {items[k]}" for k in keys)
        result = await self._translate_text(joined)
        parts = SEP_RE.split(result)
        out: dict[str, str] = {}
        # parts = [antes, id1, texto1, id2, texto2, ...]
        key_set = set(keys)
        for i in range(1, len(parts) - 1, 2):
            k, val = parts[i], parts[i + 1].strip()
            if k in key_set and val:
                out[k] = val
        missing = [k for k in keys if k not in out]
        if missing:
            log.info("Google devolveu %d/%d itens no lote; refazendo %d faltantes", len(out), len(keys), len(missing))
            for k in missing:
                out[k] = await self._translate_long(items[k])
        return out
