# Imagens do site

O que ainda falta para o autor são só **as duas ilustrações** (`hero.webp` e `how-it-works.webp`) e os **textos pessoais** (a nota "Why I made this / Por que eu fiz isto" e a frase pessoal do topo, marcadas como rascunho nas duas páginas). As capturas de tela e os vídeos do app já são reais (veja o fim deste arquivo e [VIDEOS.md](VIDEOS.md)).

Cada ilustração tem um **espaço reservado** (slot): um arquivo provisório já com o nome final e o tamanho exato. Para trocar, basta **sobrescrever o arquivo** com a imagem pronta, com o mesmo nome, o mesmo formato e o mesmo tamanho em pixels. Não é preciso mexer no HTML.

- Os provisórios são gerados por `tools/make-placeholders.py` (precisa de Python 3 com Pillow). Rodar de novo só recria os arquivos que **faltam**; `--force` recria todos (e apaga as ilustrações reais: cuidado).
- As duas páginas (`index.html` e `pt-BR/index.html`) usam as mesmas ilustrações. Elas não devem ter texto escrito, para servirem aos dois idiomas.

## Formatos e conversão

- Ilustrações (`.webp`): a ferramenta de imagem costuma entregar PNG ou JPG. Para converter e ajustar o tamanho:
  ```sh
  # com ffmpeg (corta o excesso pelo centro para chegar à proporção exata)
  ffmpeg -i entrada.png -vf "scale=1600:1000:force_original_aspect_ratio=increase,crop=1600:1000" -quality 82 assets/img/hero.webp
  # ou com Pillow
  python3 -c "from PIL import Image, ImageOps; ImageOps.fit(Image.open('entrada.png'), (1600, 1000)).save('assets/img/hero.webp', quality=82)"
  ```
- Capturas de tela (`.png`): salvar em PNG, no tamanho exato. Para reduzir o peso sem perder nitidez, `oxipng` ou `pngquant` ajudam (opcional). Alvo: menos de 400 KB por imagem.
- Antes de publicar, tirar metadados (EXIF, nome do computador, caminho): `exiftool -all= arquivo` ou reexportar pelo Pillow como acima.

## Estilo comum das ilustrações

O site segue as cores do app e do logo:

- Logo: um "C" largo em degradê de **ciano (#00E6FD) → azul (#3A6BFE) → violeta (#7A18FE)**, com um balão de conversa escuro (#0A0E2E) com "AI" branco e três pontinhos azuis.
- App, tema claro: fundo #F4F5F7, superfícies brancas, texto #14161C, destaque azul #3B5BDB, balão do usuário #DCE4FF.
- App, tema escuro: fundo #0E1015, superfícies #171A21, texto #E8EAF0, destaque #7B93FF, balão do usuário #2A3566.
- Estilo: ilustração vetorial plana e limpa, cantos arredondados, um pouco de profundidade (sombras suaves), clima calmo e organizado, sem gente realista.

**Claro e escuro:** a mesma imagem aparece nos dois temas. Prefira um fundo **transparente** (WebP aceita) ou um fundo próprio de tom médio-escuro (#171A21 a #20263D) com bordas arredondadas, que fica bem nos dois. Evite fundo branco puro (ofusca no tema escuro) e preto puro (some no escuro).

**Negative prompt comum** (cole em todas as ilustrações):

```
text, letters, words, captions, watermark, signature, logos of real companies, Anthropic logo, Claude logo, WhatsApp logo, OpenAI logo, phone, smartphone, mobile device, realistic people, faces, photo, photorealistic, 3D render clutter, busy background, neon overload, dark horror mood, low resolution, blurry, distorted UI
```

(Celular fica de fora de propósito: o app só é acessível do próprio computador e o uso pelo celular nunca foi testado.)

---

## 1. `assets/img/hero.webp`: ilustração principal

- **Onde:** no topo das duas páginas, à direita do título (abaixo dele no celular).
- **Tamanho:** 1600 × 1000 px (16:10). Aparece com até ~560 px de largura; no celular, ~330 px.
- **Claro/escuro:** fundo transparente ou tom médio-escuro arredondado (ver acima).
- **Prompt:**
  ```
  Flat vector illustration, calm and tidy, for an open-source developer tool. A single desktop app window in the center, styled like a modern chat app: a left column with a list of conversations (rounded rows with small round avatars and colored status dots: amber for working, grey for idle, orange for waiting), and a right panel with a conversation made of rounded chat bubbles, one light-blue bubble from the user and several bubbles from an AI assistant with small collapsed "action" cards. Behind the window, two or three small terminal windows softly fade into the background, connected to the chat window by thin glowing lines, suggesting many sessions gathered in one place. Color palette: cyan #00E6FD to blue #3A6BFE to violet #7A18FE gradients as accents, deep navy #0A0E2E, soft blue-grey surfaces #E4EDF9 and #171A21. Rounded corners, soft shadows, generous spacing, no readable text (use abstract lines instead of words). Transparent or dark slate background. Wide 16:10 composition.
  ```

## 2. `assets/img/how-it-works.webp`: como funciona

- **Onde:** seção "How it works / Como funciona", abaixo dos três passos, na largura toda.
- **Tamanho:** 1600 × 700 px (16:7). Aparece com até ~1120 px de largura.
- **Claro/escuro:** fundo transparente de preferência.
- **Prompt:**
  ```
  Flat vector diagram-like illustration on one computer, left to right: a terminal window icon, a small rounded server block labelled only with a tiny house-shaped "local" symbol (no text), and a chat app window with rounded bubbles. Arrows form a loop: from the terminal to the server (reading), from the server to the chat window (updates), and from the chat window back through a small shield/seal icon (a signed message) into a little envelope "inbox" next to the terminal. Everything sits inside one large rounded rectangle representing the computer, to show nothing leaves the machine. Palette: cyan #00E6FD, blue #3A6BFE, violet #7A18FE accents, navy #0A0E2E lines, soft blue-grey #E4EDF9 shapes. Clean, minimal, generous whitespace, no words or letters. Transparent background. Wide 16:7 composition.
  ```

## 3. `assets/img/og-image.png`: imagem de compartilhamento

- **Onde:** não aparece na página; é a imagem que redes sociais e apps de mensagem mostram ao colar o link (Open Graph e Twitter).
- **Tamanho:** 1200 × 630 px, **PNG ou JPG** (não WebP: alguns serviços não aceitam). Até ~1 MB.
- **Hoje:** já existe uma versão simples, gerada pelo script (logo, nome e uma linha em inglês, fundo escuro). Pode ficar assim.
- **Claro/escuro:** fundo próprio e opaco (escuro #0E1015 a #171A21 funciona bem em todo lugar).
- **Observação:** é a única imagem que pode ter texto; o texto é o nome "AI Chat Center" e uma linha curta. Se gerar com IA, gere **sem texto** e escreva o texto depois num editor (geradores erram letras). Mantenha o logo original (`assets/brand/logo.png`), não um redesenho.
- **Prompt (fundo, sem texto):**
  ```
  Dark, calm background for a social media card, 1200x630. Deep slate #0E1015 fading to #171A21, with a soft abstract glow on the left in the colors cyan #00E6FD, blue #3A6BFE and violet #7A18FE, and a few faint rounded chat-bubble shapes drifting in the background. Large empty area on the right for a title. Minimal, elegant, no text, no logos.
  ```

---

## Capturas de tela do app (reais, já prontas)

As capturas **não** são feitas à mão nem por IA: são geradas pelos scripts de demonstração do repositório do plugin, em `scripts/demo/`. Eles sobem o app de verdade (versão atual) numa **caixa de areia** (bubblewrap) com dados inventados: projetos fictícios em `/home/dev/projects`, sessões e conversas inventadas, nenhuma conta, token ou caminho real. Ver o README de `scripts/demo/`.

Para refazer (por exemplo depois de mudar o visual do app):

```sh
# no repositório do plugin
node scripts/demo/sandbox.mjs --out /tmp/acc-media -- shots --lang en
node scripts/demo/sandbox.mjs --out /tmp/acc-media -- shots --lang pt-BR
node scripts/demo/sandbox.mjs --out /tmp/acc-media -- clips --lang en
node scripts/demo/sandbox.mjs --out /tmp/acc-media -- clips --lang pt-BR

# neste repositório: converte e copia para assets/shots/ e assets/video/
python3 tools/import-media.py /tmp/acc-media
```

Confira algumas capturas com zoom antes de publicar.

- **Origem:** PNG de 2880 × 1800 (1440 × 900 a 2x), uma versão clara e uma escura, em inglês e em português.
- **No site:** `assets/shots/<idioma>/<nome>-<tema>.webp`, 1440 × 900, WebP sem metadados (60–105 KB cada). Aparecem com no máximo ~640 px de largura (900 px a de Configurações), então 1440 já cobre telas 2x.
- A página em inglês usa `en/`, a em português usa `pt-BR/`. Um `<picture>` mostra a versão escura quando o sistema do visitante está no tema escuro.
- Não há capturas de celular: o uso do app pelo celular nunca foi testado e o site não o apresenta como recurso.

| Arquivo (`assets/shots/<idioma>/`) | Onde aparece |
| --- | --- |
| `01-hero-{light,dark}.webp` | Recurso "Every connected session in one window" |
| `02-code-and-table-{light,dark}.webp` | Recurso "Reply while Claude works" |
| `03-question-answered-{light,dark}.webp` | Recurso "Answer Claude's questions from the app" (abaixo do vídeo) |
| `08-side-by-side-{light,dark}.webp` | Recurso "Two conversations side by side" |
| `04-background-working-{light,dark}.webp` | Recurso "Background sessions" (abaixo do vídeo) |
| `04-background-waiting-{light,dark}.webp` | Recurso "Terminal mode" (a sessão esperando permissão, com "Open in terminal mode") |
| `05-overview-{light,dark}.webp` | Recurso "Session state and overview" (abaixo do vídeo) |
| `06-schedules-{light,dark}.webp` | Recurso "Schedules" |
| `07-scene-{light,dark}.webp` | Recurso "Backgrounds and scenes" |
| `09-settings-{light,dark}.webp` | Seção "How to use", abaixo dos passos |

Não usadas (existem na pasta de origem): `03-question` (a pergunta antes da resposta) e `04-background-done`.
