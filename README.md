# AI Chat Center website

The landing page of [AI Chat Center](https://github.com/marcelod/ai-chat-center), a Claude Code plugin with a small local chat app. Plain HTML, CSS and a little JavaScript: no framework, no build step, no dependencies, no external requests, no analytics.

- `index.html`: English. `pt-BR/index.html`: Brazilian Portuguese. Both have the same sections and ids; keep them in step.
- `assets/css/site.css`: the styles, with the app's color tokens for the light and dark themes.
- `assets/js/site.js`: copy buttons and the clips that play while in view. The pages work without it.
- `assets/fonts/`: Inter and Space Grotesk (latin subset), under the SIL Open Font License (texts next to the files).
- `assets/brand/`: the logo and the icons, copied from the plugin repository.
- `assets/img/`, `assets/video/`: images and clips. Most are placeholders for now (see below).
- `404.html`: served by GitHub Pages for unknown paths; it uses absolute links because it can be served at any depth.
- `tools/`: helper scripts, not published.

## Preview locally

The site is published under a subpath (`/ai-chat-center-site/`), so preview it the same way to catch broken links:

```sh
mkdir -p /tmp/site-preview && ln -sfn "$PWD" /tmp/site-preview/ai-chat-center-site
cd /tmp/site-preview && python3 -m http.server 8000 --bind 127.0.0.1
# open http://127.0.0.1:8000/ai-chat-center-site/
```

A plain `python3 -m http.server 8000` in this folder also works (open http://127.0.0.1:8000/). The local server does not serve `404.html` for unknown paths; GitHub Pages does.

Check the links before committing:

```sh
python3 tools/check-links.py
```

It checks every local link, image, font and anchor, that both languages have the same ids, and that no link starts with `/`.

## Images and clips

Every image and clip has a placeholder file with its final name and exact size. To put the real one in, overwrite the file with the same name, format and size; the HTML does not change.

- [IMAGES.md](IMAGES.md) lists the image slots, their sizes and ready-to-paste prompts, and how to take the app screenshots from a demo hub with made-up data.
- [VIDEOS.md](VIDEOS.md) lists the clips, a short script for each, and the ffmpeg commands to export them.
- `python3 tools/make-placeholders.py` writes the placeholders that are missing (it needs Pillow, and ffmpeg for the clips). `--force` rewrites all of them, real images included.

## Publish with GitHub Pages

1. Create the repository `ai-chat-center-site` on GitHub and push `main`.
2. In the repository: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. `.github/workflows/pages.yml` runs on every push to `main`: it checks the links, copies only the site files (`index.html`, `404.html`, `robots.txt`, `.nojekyll`, `pt-BR/`, `assets/`) and deploys them.

The site then lives at https://marcelod.github.io/ai-chat-center-site/.

**If the address changes** (another repository name or a custom domain): search for `https://marcelod.github.io/ai-chat-center-site/` and replace it everywhere. It appears only where a relative URL is not possible: the canonical and language links and the share image in the `<head>` of both pages, the whole of `404.html`, and `BASE` in `tools/check-links.py`. Everything else is relative.

`robots.txt` only takes effect at the root of a domain; under a project subpath search engines ignore it, which is harmless here.

## Updating the content

The facts on the page come from the plugin's README, CHANGELOG and test notes. When a new version ships, update the version (search for `0.11.10`), the status table and the "being tested" and "known limits" lists in **both** pages.

## License

The site's code is under the MIT license (see [LICENSE](LICENSE)). The fonts are under the SIL Open Font License 1.1. AI Chat Center is an independent project, not affiliated with or endorsed by Anthropic.
