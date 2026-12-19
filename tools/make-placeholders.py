#!/usr/bin/env python3
"""Writes the placeholder images of every image slot (see IMAGES.md).

Each placeholder has the final file name and the exact pixel size of its slot, so a real image only has to
overwrite the file. Existing files are left alone unless --force is given, so running this again never
removes an image you already put in place.

Needs Python 3 with Pillow (python3 -m pip install pillow). Run from the repository root:

    python3 tools/make-placeholders.py            # only the missing files
    python3 tools/make-placeholders.py --force    # rewrite every placeholder
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
IMG = ASSETS / "img"
FONTS = ROOT / "assets" / "fonts"

# (file name, width, height, label). Keep in step with IMAGES.md and the <img> tags of both pages.
SLOTS = [
    ("img/hero.webp", 1600, 1000, "Hero illustration"),
    ("img/how-it-works.webp", 1600, 700, "How it works illustration"),
    ("img/screenshot-conversations.png", 1440, 900, "Screenshot: conversation list"),
    ("img/screenshot-conversation.png", 1440, 900, "Screenshot: a conversation"),
    ("img/screenshot-side-by-side.png", 1440, 900, "Screenshot: two conversations side by side"),
    ("img/screenshot-background.png", 1440, 900, "Screenshot: background sessions"),
    ("img/screenshot-overview.png", 1440, 900, "Screenshot: overview panel"),
    ("img/screenshot-schedules.png", 1440, 900, "Screenshot: schedules"),
    ("img/screenshot-scenes.png", 1440, 900, "Screenshot: scene backgrounds"),
    # Poster frames of the clips (VIDEOS.md). The clips themselves are not generated.
    ("video/demo-poster.webp", 1280, 720, "Video: main demo (poster)"),
    ("video/reply-poster.webp", 1280, 720, "Video: reply while Claude works (poster)"),
    ("video/background-poster.webp", 1280, 720, "Video: background session (poster)"),
    ("video/terminal-poster.webp", 1280, 720, "Video: terminal mode (poster)"),
    ("video/schedules-poster.webp", 1280, 720, "Video: a schedule (poster)"),
]

# A mid blue that reads on both the light (#f4f5f7) and the dark (#0e1015) page; the fill is translucent.
INK = (91, 110, 214, 255)
FILL = (91, 110, 214, 26)


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), size)


def placeholder(path: Path, w: int, h: int, label: str) -> None:
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = max(16, w // 60)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=FILL)
    # Dashed border.
    step, dash, inset, lw = 28, 16, 6, 4
    for x in range(inset + r, w - inset - r, step):
        d.line([(x, inset), (min(x + dash, w - inset - r), inset)], fill=INK, width=lw)
        d.line([(x, h - inset - 1), (min(x + dash, w - inset - r), h - inset - 1)], fill=INK, width=lw)
    for y in range(inset + r, h - inset - r, step):
        d.line([(inset, y), (inset, min(y + dash, h - inset - r))], fill=INK, width=lw)
        d.line([(w - inset - 1, y), (w - inset - 1, min(y + dash, h - inset - r))], fill=INK, width=lw)
    big = font("space-grotesk-latin-600-normal.woff2", max(30, w // 22))
    small = font("inter-latin-400-normal.woff2", max(22, w // 38))
    lines = [(label, big), (f"assets/{path.parent.name}/{path.name}", small), (f"{w} × {h} px · slot, see {'VIDEOS.md' if path.parent.name == 'video' else 'IMAGES.md'}", small)]
    heights = [d.textbbox((0, 0), t, font=f)[3] for t, f in lines]
    gap = max(12, h // 40)
    y = (h - sum(heights) - gap * (len(lines) - 1)) // 2
    for (t, f), lh in zip(lines, heights):
        tw = d.textlength(t, font=f)
        d.text(((w - tw) / 2, y), t, font=f, fill=INK)
        y += lh + gap
    if path.suffix == ".webp":
        im.save(path, "WEBP", quality=80, method=6)
    else:
        im.save(path, "PNG", optimize=True)


def og_image(path: Path) -> None:
    """A plain branded card (logo, name, one line) used until a designed one replaces it."""
    w, h = 1200, 630
    im = Image.new("RGB", (w, h), (14, 16, 21))
    d = ImageDraw.Draw(im)
    for i in range(h):  # soft vertical gradient towards the app's dark surface
        t = i / h
        d.line([(0, i), (w, i)], fill=(int(14 + 9 * t), int(16 + 10 * t), int(21 + 16 * t)))
    logo = Image.open(ROOT / "assets" / "brand" / "logo.png").convert("RGBA").resize((300, 300), Image.LANCZOS)
    im.paste(logo, (90, (h - 300) // 2), logo)
    title = font("space-grotesk-latin-600-normal.woff2", 76)
    sub = font("inter-latin-400-normal.woff2", 34)
    d.text((440, 200), "AI Chat Center", font=title, fill=(232, 234, 240))
    d.text((442, 310), "Follow and reply to your Claude Code", font=sub, fill=(180, 187, 208))
    d.text((442, 356), "sessions from one chat window.", font=sub, fill=(180, 187, 208))
    d.text((442, 430), "Open source · runs on your computer", font=sub, fill=(123, 147, 255))
    im.save(path, "PNG", optimize=True)


# Clips (VIDEOS.md): a 2-second still placeholder, so the page never asks for a file that is not there.
CLIPS = [
    ("demo", "Main demo"),
    ("reply", "Reply while Claude works"),
    ("background", "Background session"),
    ("terminal", "Terminal mode"),
    ("schedules", "A schedule"),
]


def placeholder_clip(name: str, label: str, force: bool) -> None:
    webm, mp4 = ASSETS / "video" / f"{name}.webm", ASSETS / "video" / f"{name}.mp4"
    if webm.exists() and mp4.exists() and not force:
        print(f"kept     assets/video/{name}.webm, .mp4")
        return
    if not shutil.which("ffmpeg"):
        print(f"skipped  assets/video/{name}.* (ffmpeg not found)")
        return
    w, h = 1280, 720
    im = Image.new("RGB", (w, h), (29, 34, 52))
    d = ImageDraw.Draw(im)
    big = font("space-grotesk-latin-600-normal.woff2", 52)
    small = font("inter-latin-400-normal.woff2", 30)
    for text, f, y in ((f"Clip: {label}", big, 300), (f"assets/video/{name}.webm / .mp4 · see VIDEOS.md", small, 390)):
        d.text(((w - d.textlength(text, font=f)) / 2, y), text, font=f, fill=(183, 195, 255))
    with tempfile.TemporaryDirectory() as tmp:
        frame = Path(tmp) / "frame.png"
        im.save(frame)
        base = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "1", "-i", str(frame), "-t", "2", "-an"]
        subprocess.run(base + ["-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "45", "-pix_fmt", "yuv420p", str(webm)], check=True)
        subprocess.run(base + ["-c:v", "libx264", "-crf", "35", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)], check=True)
    print(f"written  assets/video/{name}.webm, .mp4")


def main() -> None:
    force = "--force" in sys.argv[1:]
    for name, w, h, label in SLOTS:
        p = ASSETS / name
        p.parent.mkdir(parents=True, exist_ok=True)
        if p.exists() and not force:
            print(f"kept     {p.relative_to(ROOT)}")
            continue
        placeholder(p, w, h, label)
        print(f"written  {p.relative_to(ROOT)}")
    for name, label in CLIPS:
        placeholder_clip(name, label, force)
    og = IMG / "og-image.png"
    if not og.exists() or force:
        og_image(og)
        print(f"written  {og.relative_to(ROOT)}")
    else:
        print(f"kept     {og.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
