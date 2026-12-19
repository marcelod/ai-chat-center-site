#!/usr/bin/env python3
"""Copies the app screenshots and clips into the site, converted for the web.

The media come from the plugin repository's scripts/demo/ (a sandboxed demo with invented data), for example:

    node scripts/demo/sandbox.mjs --out <dir> -- shots --lang en
    node scripts/demo/sandbox.mjs --out <dir> -- shots --lang pt-BR
    node scripts/demo/sandbox.mjs --out <dir> -- clips --lang en
    node scripts/demo/sandbox.mjs --out <dir> -- clips --lang pt-BR

which gives <dir>/screenshots/{,pt-BR/}NN-name-{light,dark}.png (2880x1800) and
<dir>/video/{,pt-BR/}clip-*.{mp4,webm} with clip-*-poster.png (1920x1080).

Run from anywhere (needs Pillow):

    python3 tools/import-media.py <dir>

- Screenshots become assets/shots/<lang>/<name>-<theme>.webp at 1440x900 (shown at most ~640 px wide, so this
  also covers 2x screens), metadata stripped.
- Clips are copied as they are (H.264 with faststart and VP9, no audio) to assets/video/<lang>/; posters become
  WebP at 1280x720.
"""
import shutil
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent

# Screenshots the pages use. Keep in step with the <picture> tags of both pages.
SHOTS = ["01-hero", "02-code-and-table", "03-question-answered", "04-background-working", "04-background-waiting",
         "05-overview", "06-schedules", "07-scene", "08-side-by-side", "09-settings"]
CLIPS = ["clip-reply", "clip-question", "clip-new-session", "clip-overview"]
LANGS = {"en": "", "pt-BR": "pt-BR"}


def webp(src: Path, dst: Path, size: tuple[int, int], quality: int) -> None:
    im = Image.open(src).convert("RGB").resize(size, Image.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "WEBP", quality=quality, method=6)  # a fresh image: no EXIF, XMP or text chunks carried over


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    media = Path(sys.argv[1]).resolve()
    for lang, sub in LANGS.items():
        for name in SHOTS:
            for theme in ("light", "dark"):
                src = media / "screenshots" / sub / f"{name}-{theme}.png"
                dst = ROOT / "assets" / "shots" / lang / f"{name}-{theme}.webp"
                webp(src, dst, (1440, 900), 82)
                print(f"{dst.relative_to(ROOT)}  {dst.stat().st_size // 1024} KB")
        for clip in CLIPS:
            out = ROOT / "assets" / "video" / lang
            out.mkdir(parents=True, exist_ok=True)
            for ext in ("mp4", "webm"):
                shutil.copyfile(media / "video" / sub / f"{clip}.{ext}", out / f"{clip}.{ext}")
            webp(media / "video" / sub / f"{clip}-poster.png", out / f"{clip}-poster.webp", (1280, 720), 80)
            print(f"{(out / clip).relative_to(ROOT)}.*  poster {(out / f'{clip}-poster.webp').stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
