#!/usr/bin/env python3
"""Checks the site's local links, images, fonts and anchors, and that both languages have the same sections.

Run from anywhere: python3 tools/check-links.py
- Every relative href/src/srcset/poster in the HTML pages and every url() in the CSS must point to a file in the repo.
- Absolute links to the published site (BASE) must also point to a file here.
- #anchors must exist in the page they point to.
- Missing video clips (.webm/.mp4) are only reported: they are slots the author fills later (VIDEOS.md).
- index.html and pt-BR/index.html must have the same element ids, in the same order.
External links (GitHub and others) are not fetched.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://marcelod.github.io/ai-chat-center-site/"
PAGES = ["index.html", "pt-BR/index.html", "404.html"]
VIDEO_EXT = {".webm", ".mp4"}


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []  # (attribute, value)
        self.ids = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value is None:
                continue
            if name == "id":
                self.ids.append(value)
            if name in ("href", "src", "poster"):
                self.refs.append((tag, name, value))
            if name == "srcset":
                for part in value.split(","):
                    if part.strip():
                        self.refs.append((tag, name, part.strip().split()[0]))
            if name == "content" and value.startswith(BASE):
                self.refs.append((tag, name, value))


def parse(path: Path) -> Collector:
    c = Collector()
    c.feed(path.read_text(encoding="utf-8"))
    return c


def resolve(page: Path, url: str):
    """Returns (file, fragment) for a local URL, or None for an external one."""
    if url.startswith(BASE):
        rest = url[len(BASE):]
        base_dir = ROOT
        url = rest or "./"
    elif re.match(r"^[a-z][a-z0-9+.-]*:", url, re.I) or url.startswith("//"):
        return None
    else:
        base_dir = page.parent
    parts = urlsplit(url)
    target = page if parts.path == "" else (base_dir / unquote(parts.path))
    if parts.path.startswith("/"):
        return ("ROOT-RELATIVE", parts.fragment)
    if target.is_dir() or parts.path.endswith("/"):
        target = target / "index.html"
    return (target.resolve(), parts.fragment)


def main() -> int:
    errors, warnings = [], []
    parsed = {p: parse(ROOT / p) for p in PAGES}
    ids_of = {(ROOT / p).resolve(): set(c.ids) for p, c in parsed.items()}

    for p, c in parsed.items():
        page = ROOT / p
        for tag, attr, url in c.refs:
            if p == "404.html" and not (url.startswith(BASE) or url.startswith("http")):
                errors.append(f"{p}: {tag}[{attr}]={url} must be absolute (the 404 page is served at any depth)")
                continue
            r = resolve(page, url)
            if r is None:
                continue
            target, frag = r
            if target == "ROOT-RELATIVE":
                errors.append(f"{p}: {tag}[{attr}]={url} is root-relative; the site lives under a subpath")
                continue
            if not target.exists():
                if target.suffix in VIDEO_EXT:
                    warnings.append(f"{p}: clip not there yet: {target.relative_to(ROOT)}")
                else:
                    errors.append(f"{p}: {tag}[{attr}]={url} -> missing {target}")
                continue
            if frag and target.suffix == ".html":
                known = ids_of.get(target) or set(parse(target).ids)
                if frag not in known:
                    errors.append(f"{p}: {url} -> no id '{frag}' in {target.relative_to(ROOT)}")

    for css in (ROOT / "assets" / "css").glob("*.css"):
        for url in re.findall(r"url\(['\"]?([^'\")]+)['\"]?\)", css.read_text(encoding="utf-8")):
            if url.startswith("data:"):
                continue
            if not (css.parent / url).resolve().exists():
                errors.append(f"{css.relative_to(ROOT)}: url({url}) is missing")

    en, pt = parsed["index.html"].ids, parsed["pt-BR/index.html"].ids
    if en != pt:
        errors.append(f"the two languages have different ids:\n  en: {en}\n  pt: {pt}")

    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
