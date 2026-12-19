# Vídeos do site

O site tem **4 vídeos curtos e reais** do app, sem som, hospedados no próprio repositório (nada de YouTube ou outro serviço). Eles **já estão prontos**: não são tarefa do autor.

Como as capturas de tela, os vídeos são gerados pelos scripts de demonstração do repositório do plugin (`scripts/demo/`), que sobem o app de verdade numa caixa de areia (bubblewrap) com dados inventados. O ponteiro do mouse é desenhado pelo script. Para refazer:

```sh
# no repositório do plugin
node scripts/demo/sandbox.mjs --out /tmp/acc-media -- clips --lang en
node scripts/demo/sandbox.mjs --out /tmp/acc-media -- clips --lang pt-BR

# neste repositório (também converte as capturas, se estiverem na mesma pasta)
python3 tools/import-media.py /tmp/acc-media
```

`tools/import-media.py` copia os vídeos como vêm (MP4 H.264 com faststart e WebM VP9, ambos sem áudio) para `assets/video/<idioma>/` e converte o pôster para WebP 1280 × 720.

## Os vídeos

1920 × 1080, 30 fps, sem faixa de áudio, de 0,6 a 0,95 MB por arquivo. A página em inglês usa `assets/video/en/`, a em português `assets/video/pt-BR/`.

| Vídeo | Duração | Onde aparece | O que mostra |
| --- | --- | --- | --- |
| `clip-reply` | ~23 s | Seção "What it's for / Para que serve", em destaque | Abre uma conversa, manda "Can you also add a test for the cache expiry?", o Claude trabalha (ações Read, Edit, Bash) e responde com um bloco de código. |
| `clip-question` | ~21 s | Recurso "Answer Claude's questions from the app" | Manda um pedido, o Claude faz uma pergunta de múltipla escolha, ela é respondida no app e o Claude segue. |
| `clip-new-session` | ~28 s | Recurso "Background sessions" | "+" → nova sessão numa pasta; a sessão em segundo plano conecta, recebe uma tarefa, trabalha e termina. |
| `clip-overview` | ~20 s | Recurso "Session state and overview" | O painel geral enquanto os estados mudam. |

Cada vídeo tem `<nome>.webm`, `<nome>.mp4` e `<nome>-poster.webp`.

## Como o site mostra os vídeos

- `<video muted loop playsinline preload="none" poster="…" controls>` com `<source>` WebM e depois MP4.
- Com JavaScript e sem "reduzir movimento" no sistema: o vídeo começa a tocar quando aparece na tela e pausa quando sai; os controles continuam lá para pausar.
- Com "reduzir movimento" ligado, ou sem JavaScript: o vídeo não toca sozinho e mostra os controles (play/pause).
- `preload="none"`: nada é baixado antes de o vídeo aparecer na tela.

## Limites

- Manter cada arquivo bem abaixo de 5 MB; o GitHub Pages recusa arquivos de 100 MB ou mais e o site todo deve ficar bem abaixo de 1 GB.
- Os recursos sem vídeo (lado a lado, modo terminal, agendamentos, cenas) mostram uma captura de tela. Um vídeo novo para eles precisa de um roteiro novo em `scripts/demo/` e de uma linha a mais em `tools/import-media.py` e nas duas páginas.
