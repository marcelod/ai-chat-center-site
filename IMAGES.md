# Imagens do site

Cada imagem do site tem um **espaço reservado** (slot): um arquivo provisório já com o nome final e o tamanho exato. Para trocar, basta **sobrescrever o arquivo** com a imagem pronta, com o mesmo nome, o mesmo formato e o mesmo tamanho em pixels. Não é preciso mexer no HTML.

- Os provisórios são gerados por `tools/make-placeholders.py` (precisa de Python 3 com Pillow). Rodar de novo só recria os arquivos que **faltam**; `--force` recria todos (e apaga as imagens reais: cuidado).
- As duas páginas (`index.html` e `pt-BR/index.html`) usam os mesmos arquivos. As imagens não devem ter texto escrito, para servirem aos dois idiomas.
- Os vídeos e os pôsteres deles estão em [VIDEOS.md](VIDEOS.md).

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

## Capturas de tela do app (reais)

Estas **não** devem ser geradas por IA: são **capturas de tela de verdade** do app, para mostrar como ele é.

**Regra de privacidade:** tirar as capturas de um **hub de demonstração isolado, com dados inventados**, nunca das suas sessões reais. Nada de nomes de projetos reais, pastas da sua máquina, nomes de clientes ou empresas, ids de sessão, e-mails, o link do app (com o token) ou o conteúdo das suas conversas.

Como montar o ambiente de demonstração:

1. **Use uma conta de usuário separada no sistema** (por exemplo um usuário `demo` no Linux), com o Claude Code e o plugin instalados nela. Só `AI_CHAT_CENTER_HOME` e `AI_CHAT_CENTER_PORT` **não bastam**: o hub pergunta ao `claude agents` por todas as sessões da conta, o painel geral lista sessões que nunca rodaram `/cc`, e o diálogo do **+** navega pela sua pasta pessoal. Numa conta separada, nada disso mostra as suas sessões, pastas ou nomes reais (o nome da conta também aparece em caminhos: escolha um nome neutro).
2. Nessa conta, crie pastas de projeto fictícias (por exemplo `~/demo/recipes-app`, `~/demo/weather-api`, `~/demo/blog`) e sessões curtas e baratas nelas (`claude --model haiku`), com pedidos neutros ("add a dark mode toggle", "write tests for the parser").
3. Conecte com `/cc` e use o app normalmente para criar o estado de cada captura.
4. Antes de publicar, confira cada captura com zoom: nenhum caminho, nome ou texto da sua conta real.
5. Ao terminar, remova as sessões de teste (`claude rm`) e os agendamentos de teste no app.

Comuns a todas as capturas:

- **Tamanho:** 1440 × 900 px (16:10), PNG. Janela do app em 1440 × 900 com zoom 100% (ou 1152 × 720 com zoom 125%, depois redimensionar para 1440 × 900).
- **Idioma do app:** inglês (o mesmo arquivo aparece nas duas páginas).
- **Tema:** escolha um tema (claro ou escuro) e use o mesmo em todas, para o site ficar coerente. O escuro costuma ficar bem nos dois temas do site.
- Sem cursor do mouse e sem notificações do sistema na frente. Confira cada captura com zoom antes de publicar.
- **Celular:** não use capturas do app no celular: esse uso nunca foi testado e o site não o apresenta como recurso.

| Arquivo | Onde aparece | O que mostrar |
| --- | --- | --- |
| `assets/img/screenshot-conversations.png` | Recurso "Every connected session in one window" | A lista de conversas à esquerda com 5 a 7 sessões fictícias em estados diferentes (trabalhando, parada, esperando você), agrupadas por projeto, e uma conversa aberta à direita. |
| `assets/img/screenshot-conversation.png` | Recurso "Reply while Claude works" (abaixo do vídeo) | Uma conversa com respostas do Claude, um grupo de ações executadas (aberto), um agente citado e uma mensagem na fila com "Send now". |
| `assets/img/screenshot-side-by-side.png` | Recurso "Two conversations side by side" | Duas conversas lado a lado com o divisor no meio; a metade ativa com a moldura. |
| `assets/img/screenshot-background.png` | Recurso "Background sessions" (abaixo do vídeo) | O diálogo do **+** (nova sessão) preenchido: pasta fictícia, modelo, esforço, modo inicial e um modelo de início (agente). |
| `assets/img/screenshot-overview.png` | Recurso "Session state and overview" | O painel geral com várias sessões fictícias e os estados delas. |
| `assets/img/screenshot-schedules.png` | Recurso "Schedules" (abaixo do vídeo) | A página de agendamentos com 2 ou 3 agendamentos fictícios ("Daily summary", "Weekly dependency check") e o histórico de execuções de um deles. |
| `assets/img/screenshot-scenes.png` | Recurso "Backgrounds and scenes" | Uma conversa com uma cena de fundo (cidade, aquário ou escritório) num estágio intermediário, com subagentes trabalhando. |

Sobre claro/escuro: as capturas não mudam com o tema do site; por isso a recomendação de usar um só tema em todas.
