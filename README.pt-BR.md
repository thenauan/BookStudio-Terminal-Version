> 🇺🇸 **English:** [Read this README in English](README.md)

# 📚 BookStudio Terminal Version

**Audiobooks, tradução e conversão de e-books e texto sincronizado — no terminal, no Windows, macOS e Linux.**

BookStudio Terminal Version é o novo nome do **Audiobook Generator (edição de terminal)**, agora unido ao **Ebook Studio**. Um único app, um único menu:

| | O que faz |
|---|---|
| 🎧 **Criar um audiobook** | E-book (EPUB, PDF, MOBI, AZW3, TXT) → audiobook (M4B, MP3, Opus, FLAC, WAV) com capítulos, capa, metadados e, se quiser, texto sincronizado. 313 vozes neurais da Microsoft em 73 idiomas. |
| 🌍 **Traduzir e criar um audiobook** | Traduz o livro (IA ou Google gratuito) e depois narra no novo idioma. |
| 📝 **Gerar texto sincronizado** | Para um audiobook que você já tem: com o **áudio e o e-book** (mais preciso), **apenas áudio** (transcrição com IA) ou **apenas texto** (sem IA, aproximado). |
| 🌍 **Traduzir e gerar texto sincronizado** | Traduz o e-book para o idioma do audiobook e alinha os dois. |
| 📖 **Gerar um e-book a partir de um audiobook** | A IA transcreve o áudio em um e-book, um capítulo por capítulo de áudio. |
| 🔁 **Converter o formato de um audiobook** | M4B ⇄ MP3 ⇄ Opus ⇄ FLAC ⇄ WAV ⇄ um MP3 por capítulo, mantendo capítulos, capa, metadados e texto sincronizado. |
| 🔄 **Converter o formato de um e-book** | EPUB, PDF, TXT e, com o [Calibre](https://calibre-ebook.com), MOBI, AZW3, DOCX, FB2, RTF, ODT. |
| 🌐 **Traduzir um e-book** | Mantém capítulos, títulos, itálico, negrito, links e imagens (EPUB), no mesmo formato ou em outro. |
| ✏️ **Editar metadados** | Título, autor, série, editora, ano, gêneros, ISBN, idioma, descrição. |

A interface fala **inglês, espanhol, português, russo, árabe, francês, italiano, turco, híndi, chinês e urdu** e abre no idioma do seu sistema (ou em inglês, se o seu não estiver na lista).

```
╭───────────────────────────────────────────────────╮
│   📚  BookStudio Terminal Version  v2.1.1         │
│   Audiobooks, tradução e conversão de e-books     │
│   e texto sincronizado, no terminal               │
╰───────────────────────────────────────────────────╯
› O que você quer fazer?
 » 🎧 Criar um audiobook  áudio e, se quiser, texto sincronizado
   🌍 Traduzir e criar um audiobook  traduz o livro e narra no novo idioma
   📝 Gerar texto sincronizado  para um audiobook que você já tem
   …
```

## 📦 Instalação

Você precisa do **Python 3.10+**. O **FFmpeg** é recomendado: sem ele, os audiobooks saem apenas em MP3 (sem nivelamento de volume entre capítulos).

### Download

Baixe a versão mais recente em **[Releases](https://github.com/thenauan/BookStudio-Terminal-Version/releases/latest)** (`.zip` para Windows, `.tar.gz` para macOS e Linux) e extraia em qualquer pasta. Na primeira vez que abrir, o BookStudio verifica as bibliotecas Python e oferece para instalar as que estiverem faltando.

| Sistema | Python e FFmpeg |
|---|---|
| **Windows** | [python.org](https://www.python.org/downloads/) (marque *Add Python to PATH*) e `winget install Gyan.FFmpeg` |
| **macOS** | `brew install python python-tk ffmpeg` |
| **Linux** (Debian/Ubuntu) | `sudo apt install python3 python3-pip python3-tk ffmpeg` |
| **Linux** (Fedora) | `sudo dnf install python3 python3-pip python3-tkinter ffmpeg` |
| **Linux** (Arch) | `sudo pacman -S python python-pip tk ffmpeg` |

### Ou com pipx (um comando)

```bash
pipx install git+https://github.com/thenauan/BookStudio-Terminal-Version.git
bookstudio
```

Atualize com `pipx upgrade audiobook-generator-terminal` (o pacote mantém o nome antigo para que instalações existentes continuem atualizando). O comando antigo `audiobook-generator` continua funcionando.

### Ou clone

```bash
git clone https://github.com/thenauan/BookStudio-Terminal-Version.git
cd BookStudio-Terminal-Version
python -m pip install -r requirements.txt
```

> Em distribuições Linux que bloqueiam o `pip` do sistema (*externally-managed-environment*), use um ambiente virtual:
> `python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt`.

Duas bibliotecas mais pesadas são opcionais e instaladas pelo aplicativo apenas quando você usa o recurso que precisa delas: **litellm** (tradução com IA, ~100 MB) e **faster-whisper** (texto sincronizado e e-books a partir de áudio, ~200 MB).

## 🚀 Uso

| Sistema | Como iniciar |
|---|---|
| **Windows** | dê um duplo clique em `BookStudio Terminal Version.bat` |
| **macOS** | dê um duplo clique em `BookStudio Terminal Version.command`, ou rode `./bookstudio.sh` no Terminal |
| **Linux** | `./bookstudio.sh` |
| **Instalado com pipx/pip** | `bookstudio` |
| **Qualquer sistema** | `python -m bookstudio` |

Os menus funcionam com as setas e Enter; listas longas (vozes, idiomas) filtram conforme você digita. **Esc**, **Ctrl+C**, **Enter** vazio nos campos de arquivo ou a opção **Voltar ao início** retornam ao menu principal.

### Pausar, cancelar e retomar

Em qualquer tarefa — audiobook, tradução, texto sincronizado — **Ctrl+C** pergunta o que fazer:

- **Continuar**;
- **Pausar e continuar depois**: o trabalho é salvo, e na próxima vez que você abrir o BookStudio ele oferece para continuar de onde parou. Partes narradas e trechos traduzidos são reaproveitados, nunca refeitos (nem pagos) duas vezes;
- **Cancelar**.

### Progresso

Cada tarefa mostra a porcentagem, a etapa atual, as partes concluídas, a velocidade de download, o tamanho até o momento e o tempo restante, atualizados a cada segundo. O tempo restante vem do ritmo real da tarefa (ritmo recente mais a média geral), para não ficar oscilando.

### Audiobooks

As etapas: livros → informações, tradução, texto sincronizado e voz → formato → pasta → resumo → conversão. Para ouvir uma voz, escolha "ouvir uma voz" na lista de vozes.

**Mais rápido na 2.0.** Em um livro de teste (41.000 caracteres, M4B), a conversão caiu de 114 s para 63 s:

- As conexões de voz começam em 16 e se ajustam pelo total narrado por segundo (antes caíam quando cada requisição ficava um pouco mais lenta, mesmo quando o total estava subindo). Faixa: 3 a 32.
- Os capítulos são narrados em ordem, para que o volume de cada capítulo seja ajustado enquanto os próximos ainda estão sendo narrados.
- O nivelamento de volume mede o volume percebido (loudness) e aplica um ganho fixo com limitador de pico: o mesmo resultado em −18 LUFS, cerca de 8× mais rápido que antes.
- O M4B é codificado capítulo por capítulo em paralelo.
- Com a janela em primeiro plano (Windows), a conversão roda em prioridade normal com até 32 conexões; minimizada, usa um pouco menos para você continuar usando o computador.

O **Modo leve** (um livro por vez, 4 conexões, menor prioridade) é ativado automaticamente em computadores mais fracos, e você pode ligar ou desligar em ⚙️ Ajustes ou com `--lite` / `--no-lite`.

#### O que vai dentro de cada formato

| Formato | Título, autor, gênero, ano, narrador | Capa | Capítulos | Texto sincronizado dentro do arquivo |
|---|---|---|---|---|
| **M4B** | ✔ | ✔ | ✔ | ✔ |
| **MP3** | ✔ | ✔ | ✔ | ✔ |
| **MP3 por capítulo** | ✔ | ✔ | cada arquivo é um capítulo | apenas arquivos separados |
| **Opus** | ✔ | ✔ | ✔ (tags `CHAPTERxxx`) | ✔ |
| **FLAC** | ✔ | ✔ | ✔ (tags `CHAPTERxxx`) | ✔ |
| **WAV** | só alguns programas exibem | só em alguns players | só em alguns players | apenas arquivos separados |

Livros de poesia são divididos por poema (título e poema), e livros com capítulos e subtítulos mantêm os subtítulos dentro do seu capítulo.

#### Pela linha de comando (como na 1.x)

Com arquivos na linha de comando, o BookStudio cria o audiobook diretamente:

```bash
bookstudio *.epub --voice pt-BR-AntonioNeural --format m4b --no-sync --yes -o ~/Audiobooks
```

| Opção | O que faz |
|---|---|
| `--voice NOME` | voz (ex.: `pt-BR-AntonioNeural`, `en-GB-SoniaNeural`) |
| `--format` | `m4b`, `mp3`, `mp3-chapters`, `opus`, `flac` ou `wav` |
| `--quality` | `voice` (padrão), `standard`, `high` ou `max` |
| `--translate IDIOMA` | traduz os livros antes de narrar |
| `--sync` / `--no-sync` | cria (ou não) texto sincronizado |
| `--sync-detail` | `both` (padrão: frases e palavras), `sentences` ou `words` |
| `--sync-save` | `both` (padrão), `metadata` (dentro do audiobook) ou `file` (arquivos separados) |
| `-y`, `--yes` | sem perguntas (usa suas últimas escolhas) |
| `--lite` / `--no-lite` | ativa ou desativa o modo leve |
| `-o`, `--output` | pasta de saída |
| `--lang` | idioma da interface para esta execução; sem valor, abre a lista e salva sua escolha |

### Texto sincronizado

O texto sincronizado destaca a frase — e a palavra — que está sendo lida nos reprodutores de audiobook que oferecem suporte. Ele é salvo dentro do audiobook (M4B, MP3, Opus, FLAC) e/ou como `.lrc`, `.srt` e `.sync.json` ao lado dele. As palavras mantêm a pontuação do livro, diálogos permanecem juntos e frases muito longas são divididas em pontos naturais.

Para um audiobook que você já tem:

| Modo | Como funciona | Precisão |
|---|---|---|
| **Áudio e e-book** | A IA ouve o áudio e alinha o próprio texto do livro a ele | a melhor: as palavras exatas do livro, com o tempo de cada palavra |
| **Apenas áudio** | A IA transcreve o que é falado | boa; **pode errar nomes, palavras parecidas e pontuação** |
| **Apenas texto** | as frases do livro são distribuídas ao longo de cada capítulo de áudio | aproximada, sem IA |

**Gerar um e-book a partir de um audiobook** usa a mesma transcrição, então o e-book **também pode conter erros**. O BookStudio avisa sobre isso antes de começar.

A transcrição usa o [faster-whisper](https://github.com/SYSTRAN/faster-whisper) no seu computador (nada é enviado para fora), com o modelo `small` (`base` no modo leve). Usa GPU NVIDIA quando disponível.

### Tradução

| Motor | Qualidade | Custo | Precisa de |
|---|---|---|---|
| 🤖 **IA (Gratuita)** (NVIDIA NIM: Nemotron 3.5 Super 120B, Nemotron 3.5 Lightning, Qwen 4 35B, Laguna XS 2.1) | Alta | gratuito | uma `NVIDIA_API_KEY` gratuita |
| 🤖 **IA** (Claude, GPT, Gemini, DeepSeek, Mistral, OpenRouter) | Alta | pago ao provedor, por uso | uma chave de API |
| 🤖 **IA Local** (Ollama) | Boa, depende do computador | gratuito | Ollama e um modelo baixado |
| 🌐 **Google Gratuito** | Média | gratuito | nada |

- O idioma do livro é detectado automaticamente; você pode alterá-lo.
- Antes de começar, você vê os trechos, as requisições, o **custo estimado** e o tempo. Um **limite de gasto** por livro (padrão US$ 5) pausa a tradução quando atingido.
- As chaves de API ficam guardadas no cofre do sistema (Gerenciador de Credenciais do Windows, Chaves do macOS…), nunca em arquivo de texto. Variáveis de ambiente também funcionam: `NVIDIA_API_KEY`, `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, `DEEPSEEK_API_KEY`, `MISTRAL_API_KEY`, `OPENROUTER_API_KEY`.
- Cada trecho traduzido fica em cache: pausar, retomar ou tentar novamente nunca paga duas vezes.
- Cada resposta é verificada (parágrafos faltando, texto vazio, formatação quebrada, texto ainda no idioma original) e refeita se necessário. Nomes são mantidos consistentes por meio de um glossário criado a partir do livro.

**Mais rápido na 2.0:** capítulos longos são traduzidos em faixas paralelas em vez de um lote por vez, e o Google gratuito envia 4.500 caracteres por requisição em vez de 1.800 (menos requisições e menos bloqueios).

### Formatos de e-book

| Formato | Leitura | Escrita | Precisa de Calibre |
|---|---|---|---|
| EPUB | ✔ | ✔ | não |
| TXT | ✔ | ✔ | não |
| PDF | ✔ | ✔ | apenas para PDF com imagens (sem ele: PDF de texto simples) |
| MOBI, AZW3 | ✔ | ✔ | sim |
| DOCX, FB2, RTF, ODT | ✔ | ✔ | sim |

PDFs são lidos como texto corrido (layout de página e imagens não são mantidos). PDFs digitalizados (apenas imagens) e arquivos com DRM não são suportados.

## 🔄 Atualizações

Ao abrir, o BookStudio verifica no GitHub se há uma versão nova em segundo plano. Se houver, mostra as novidades — traduzidas para o idioma da interface — e oferece para atualizar ali mesmo, da forma certa para como você instalou (pipx, pip, git ou pacote baixado).

## 🔒 Privacidade

- Com IA online ou Google, o texto do livro é enviado a esse serviço para ser traduzido. Com Ollama, tudo fica no seu computador.
- A narração usa o serviço de voz online da Microsoft. A transcrição (faster-whisper) roda no seu computador.
- Use apenas com livros que você possui, para uso pessoal.

## 👨‍👩‍👧 A família

| App | O que faz |
|---|---|
| 📚 [BookStudio](https://github.com/thenauan/book-studio) | Audiobooks, tradução de e-books e texto sincronizado, com interface |
| ⌨️ **BookStudio Terminal Version** | Este app |
| 🎬 [VideoStudio](https://github.com/thenauan/video-studio) | Baixe, converta, corte e legende vídeos, com interface |
| ⌨️ [VideoStudio Terminal Version](https://github.com/thenauan/VideoStudio-Terminal-Version) | As mesmas ferramentas de vídeo no terminal |
| 🎧 [Audiobook Player](https://github.com/thenauan/audiobook-player) | Ouça seus audiobooks com texto sincronizado, na web ou no computador |

## 🛠️ Para desenvolvedores

```
BookStudio Terminal Version.bat / .command, bookstudio.sh   inicializadores
bookstudio/app.py                           menu, argumentos, retomada de tarefas pausadas
bookstudio/ui.py                            visual: painéis Rich, menus questionary, painel de progresso, estimativa de tempo
bookstudio/audiobook/                       fluxo de audiobook (livros, escolhas, executor do motor)
bookstudio/ebook/                           e-books: formatos, tradução (IA/Google), cache, menus
bookstudio/sincronia.py                     texto sincronizado e e-book a partir de áudio (UI)
bookstudio/sincronia_motor.py               transcrição e alinhamento, em processo separado
bookstudio/motor/                           motor de conversão, compartilhado com o BookStudio desktop
bookstudio/dados/                           vozes, nomes de idiomas, traduções da interface
ferramentas/                                scripts de manutenção e testes
```

```bash
python -m pip install pytest
python -m pytest ferramentas/testes
```

`python ferramentas/atualizar_motor.py` copia o motor do aplicativo desktop. Com `BOOKSTUDIO_MOTOR_TESTE=1`, um motor de tradução de teste (sem rede) aparece no menu.
