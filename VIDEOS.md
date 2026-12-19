# Vídeos do site

O site tem **5 vídeos curtos**, sem som, hospedados no próprio repositório (nada de YouTube ou outro serviço). Cada vídeo tem dois arquivos (WebM e MP4) e uma imagem de pôster. Hoje todos são **provisórios**: um quadro parado de 2 segundos com o nome do vídeo, gerado por `tools/make-placeholders.py`, para o site nunca pedir um arquivo que não existe.

Para trocar: **sobrescreva os três arquivos** de cada vídeo com o mesmo nome. Não é preciso mexer no HTML.

## Como o site mostra os vídeos

- `<video muted loop playsinline preload="none" poster="…">` com `<source>` WebM e depois MP4.
- Com JavaScript e sem "reduzir movimento" no sistema: o vídeo começa a tocar quando aparece na tela e pausa quando sai; os controles continuam lá para pausar.
- Com "reduzir movimento" ligado, ou sem JavaScript: o vídeo não toca sozinho e mostra os controles (play/pause).
- `preload="none"`: nada é baixado antes de o vídeo aparecer na tela.

## Regras comuns

- **Gravar só num ambiente de demonstração com dados inventados**, nunca das suas sessões reais: uma **conta de usuário separada no sistema**, como explicado em [IMAGES.md](IMAGES.md#capturas-de-tela-do-app-reais) (só `AI_CHAT_CENTER_HOME` não isola: o app ainda veria as sessões e as pastas da sua conta), pastas `~/demo/...`, pedidos neutros, `claude --model haiku`. Nunca mostrar o link do app com o token, caminhos da sua máquina, nomes de projetos reais ou de empresas.
- **Idioma do app:** inglês (o mesmo vídeo serve às duas páginas). **Tema:** o mesmo das capturas.
- **Resolução:** 1280 × 720 (16:9), **30 fps**. Gravar a janela do app em 1280 × 720 (ou 1920 × 1080 e reduzir na exportação).
- **Duração:** 10 a 30 s. Cortes secos, sem música, **sem faixa de áudio**.
- **Tamanho alvo:** menos de 5 MB por arquivo (os dois formatos somados, idealmente menos de 8 MB por vídeo). O GitHub Pages recusa arquivos de 100 MB ou mais e o site todo deve ficar bem abaixo de 1 GB.
- Mostrar o cursor só quando ajuda; ações devagar o bastante para acompanhar. Sem celular: esse uso nunca foi testado.
- Gravação: OBS Studio, a gravação de tela do sistema, ou `ffmpeg -f x11grab` no Linux. Grave em boa qualidade e exporte com os comandos abaixo.

## Exportar (ffmpeg)

Troque `gravacao.mkv` pelo arquivo gravado e `demo` pelo nome do vídeo.

```sh
# WebM (VP9), sem áudio. Ajuste -crf (30–40): maior = arquivo menor.
ffmpeg -i gravacao.mkv -vf "scale=1280:720:flags=lanczos,fps=30" -an \
  -c:v libvpx-vp9 -b:v 0 -crf 36 -row-mt 1 -pix_fmt yuv420p \
  assets/video/demo.webm

# MP4 (H.264), sem áudio, com faststart para começar a tocar antes de baixar tudo.
ffmpeg -i gravacao.mkv -vf "scale=1280:720:flags=lanczos,fps=30" -an \
  -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -movflags +faststart \
  assets/video/demo.mp4

# Pôster: um quadro representativo (aqui, aos 3 s), 1280 × 720, em WebP.
ffmpeg -ss 3 -i assets/video/demo.mp4 -frames:v 1 -q:v 80 assets/video/demo-poster.webp

# Conferir duração, tamanho e que não há áudio:
ffprobe -v error -show_entries format=duration,size:stream=codec_type,codec_name,width,height assets/video/demo.mp4
```

Para cortar um trecho da gravação: acrescente `-ss 00:00:05 -to 00:00:27` logo depois de `-i gravacao.mkv`.

## Os vídeos

### 1. `demo`: demonstração principal (`assets/video/demo.webm`, `demo.mp4`, `demo-poster.webp`)

- **Onde:** seção "What it's for / Para que serve", logo abaixo do texto, em destaque.
- **Duração:** 20 a 30 s.
- **Roteiro:**
  1. (0–4 s) Um terminal numa pasta fictícia com uma sessão do Claude Code; digita `/cc` e Enter. **Cortar ou desfocar a linha com o link do app** (ela tem o token).
  2. (4–8 s) A janela do app abre: lista de conversas à esquerda, a sessão nova em destaque.
  3. (8–15 s) O Claude está trabalhando (estado "working"); digitar uma mensagem curta no app ("also add a test for it") e enviar: ela fica na fila.
  4. (15–22 s) O turno termina, a mensagem da fila é entregue e o Claude começa a responder.
  5. (22–28 s) Passar por outra conversa da lista que está "waiting for you" e abrir.
- **Pôster:** o quadro do passo 2 ou 3 (o app com a lista e uma conversa).

### 2. `reply`: responder enquanto o Claude trabalha (`reply.webm`, `reply.mp4`, `reply-poster.webp`)

- **Onde:** recurso "Reply while Claude works".
- **Duração:** 12 a 20 s.
- **Roteiro:**
  1. Uma conversa com o Claude trabalhando (ações aparecendo).
  2. Digitar uma mensagem e enviar: ela aparece como bolha na fila.
  3. Clicar em "Send now" numa segunda mensagem (opcional) ou esperar o fim do turno.
  4. A mensagem é entregue e o Claude responde a ela.
- **Pôster:** a bolha na fila visível.

### 3. `background`: sessão em segundo plano (`background.webm`, `background.mp4`, `background-poster.webp`)

- **Onde:** recurso "Background sessions".
- **Duração:** 15 a 25 s.
- **Roteiro:**
  1. Clicar no **+** da lista.
  2. Escolher uma pasta fictícia, o modelo e o modo inicial; confirmar.
  3. A sessão nova aparece na lista e conecta.
  4. Mandar a primeira tarefa; o estado vira "working".
  5. (Opcional) Pelo chip de modelo, trocar o modelo ou o esforço.
- **Pôster:** o diálogo do **+** preenchido.

### 4. `terminal`: modo terminal (`terminal.webm`, `terminal.mp4`, `terminal-poster.webp`)

- **Onde:** recurso "Terminal mode" (no Linux; o recurso não existe no Windows).
- **Duração:** 10 a 20 s.
- **Roteiro:**
  1. Numa conversa de sessão em segundo plano, clicar no ícone de terminal do cabeçalho.
  2. Aparece a tela de verdade do Claude Code; um pedido de permissão está esperando.
  3. Aprovar com o teclado.
  4. Voltar para o chat pelo ícone de chat.
- **Cuidado:** a tela mostra o que a sessão mostra. Conferir que nenhum caminho real, link do app ou token aparece (o app mascara o token e as chaves, mas não caminhos e comandos).
- **Pôster:** a tela do terminal dentro do app.

### 5. `schedules`: um agendamento (`schedules.webm`, `schedules.mp4`, `schedules-poster.webp`)

- **Onde:** recurso "Schedules".
- **Duração:** 15 a 25 s.
- **Roteiro:**
  1. Clicar no botão do despertador; a página de agendamentos abre.
  2. "+ New schedule": nome fictício ("Daily summary"), pasta fictícia, todo dia às 09:00, modo Automatic.
  3. Salvar e ativar: a confirmação aparece; confirmar.
  4. "Run now"; o cartão fica "Running"; abrir a conversa da execução.
- **Cuidado:** criar um agendamento grava um registro real no agendador do sistema; apague os agendamentos de teste no fim.
- **Pôster:** a página de agendamentos com um agendamento e o histórico.
