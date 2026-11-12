#!/usr/bin/env python3
"""Publishing checks for the generated pages. Standard library only.

    python3 build.py && python3 check.py

Exits non-zero if any check fails. The checks come from the owner's build
brief: honest status labels, no number without a ledger, only verified
external links, readable without JavaScript, WCAG AA contrast.
"""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

from content import PROJECTS, REFS, SITE, STATUS

ROOT = Path(__file__).resolve().parent
PAGES = sorted(p for p in ROOT.rglob("*.html") if not {".git", "_site"} & set(p.parts))
VERIFIED_URLS = {url for _, url in REFS.values()} | {p["repo_url"] for p in PROJECTS if p.get("repo_url")}
failures: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []
        self.tags: list[str] = []
        self.imgs_without_alt = 0
        self.ids: set[str] = set()
        self.text: list[str] = []
        self.lang = None
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if tag == "html":
            self.lang = a.get("lang")
        if tag in ("a", "link") and a.get("href"):
            self.links.append(a["href"])
        if tag == "img" and not a.get("alt"):
            self.imgs_without_alt += 1
        if a.get("id"):
            self.ids.add(a["id"])
        if tag in ("script", "style"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip:
            self.text.append(data)


def parse(path: Path) -> Page:
    p = Page()
    p.feed(path.read_text(encoding="utf-8"))
    return p


# ---- 1. structure, links, honesty --------------------------------------
parsed = {path: parse(path) for path in PAGES}

for path, pg in parsed.items():
    rel = path.relative_to(ROOT).as_posix()
    raw = path.read_text(encoding="utf-8")
    text = " ".join(" ".join(pg.text).split())

    if pg.lang != "en":
        fail(f"{rel}: <html lang> missing")
    if "viewport" not in raw:
        fail(f"{rel}: viewport meta missing")
    if pg.tags.count("h1") != 1:
        fail(f"{rel}: expected exactly one h1")
    if "script" in pg.tags or "iframe" in pg.tags or "form" in pg.tags:
        fail(f"{rel}: script, iframe or form present (site must be static and tracker-free)")
    if pg.imgs_without_alt:
        fail(f"{rel}: image without alt text")
    if SITE["ai_note"] not in text:
        fail(f"{rel}: AI-authorship note missing")
    if "Last updated" not in text:
        fail(f"{rel}: last-updated date missing")

    for href in pg.links:
        if href.startswith(("http://", "https://")):
            if href not in VERIFIED_URLS:
                fail(f"{rel}: external link not in the verified list: {href}")
        elif href.startswith("mailto:"):
            continue
        else:
            target, _, frag = href.partition("#")
            dest = (path.parent / target).resolve() if target else path
            if not dest.is_file():
                fail(f"{rel}: broken internal link: {href}")
            elif frag and dest.suffix == ".html" and frag not in parsed[dest].ids:
                fail(f"{rel}: missing anchor: {href}")

    # Illustrative figures from the brief must never appear as results.
    for banned in ("0.31", "38%", "6.2 pp", "6.2pp", "60%", "30%", "$100", "$300", "trusted by", "Trusted by"):
        if banned in text:
            fail(f"{rel}: illustrative or unverified figure appears: {banned!r}")

# ---- 2. each project page matches its status ---------------------------
for p in PROJECTS:
    path = ROOT / "projects" / p["slug"] / "index.html"
    pg = parsed[path]
    text = " ".join(" ".join(pg.text).split())
    label = STATUS[p["status"]][0]
    if label not in text:
        fail(f"{p['slug']}: status label missing")
    if p["status"] == "design":
        for must in ("No measured result yet", "Not runnable yet", "Design diagram"):
            if must not in text:
                fail(f"{p['slug']}: design page must say {must!r}")
        for must_not in ("Evidence ledger", "Demo</h2>"):
            if must_not in path.read_text(encoding="utf-8"):
                fail(f"{p['slug']}: design page must not show {must_not!r}")
    words = len(re.sub(r"<[^>]+>", " ", p["how"]).split())
    if words > 150:
        fail(f"{p['slug']}: 'How it works' prose is {words} words (limit 150)")
    if not 3 <= len(p["skills"]) <= 5:
        fail(f"{p['slug']}: skills list must have three to five terms")

# ---- 3. house style: plain punctuation, no tool boilerplate -------------
# Long dashes, curly quotes, ellipsis characters, arrows and emoji are not
# used anywhere in the repository. Accented letters in real words are fine.
BANNED_CHARS = {
    "\u2014": "em dash", "\u2013": "en dash", "\u2012": "figure dash", "\u2015": "horizontal bar",
    "\u201c": "curly quote", "\u201d": "curly quote", "\u2018": "curly quote", "\u2019": "curly quote",
    "\u2026": "ellipsis character", "\u2192": "arrow", "\u2190": "arrow", "\u21d2": "arrow",
    "\u2022": "bullet character", "\u00a0": "non-breaking space",
}
TEXT_SUFFIXES = {".py", ".html", ".css", ".md", ".yml", ".yaml", ".txt", ".json", ".toml"}
SKIP_DIRS = {".git", "_site", "__pycache__", "fonts"}

for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or path.suffix not in TEXT_SUFFIXES or SKIP_DIRS & set(path.parts):
        continue
    rel = path.relative_to(ROOT).as_posix()
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        for ch, name in BANNED_CHARS.items():
            if ch in line:
                fail(f"{rel}:{lineno}: {name} (use plain ASCII punctuation)")
        if any(0x1F000 <= ord(c) <= 0x1FAFF or 0x2600 <= ord(c) <= 0x27BF for c in line):
            fail(f"{rel}:{lineno}: emoji or pictograph")

# Phrases that only a tool would add. They must not reach the public pages.
TOOL_PHRASES = ("Generated with", "Co-Authored-By", "Claude Code", "claude.ai", "noreply@anthropic.com")
public = list(PAGES) + [ROOT / "assets" / "site.css"]
for path in public:
    raw = path.read_text(encoding="utf-8")
    for phrase in TOOL_PHRASES:
        if phrase in raw:
            fail(f"{path.relative_to(ROOT).as_posix()}: tool boilerplate in public output: {phrase!r}")

# ---- 4. walkthrough animation exists for every diagram length -----------
css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
for p in PROJECTS:
    n = len(p["flow"])
    if f"@keyframes walk-{n} " not in css:
        fail(f"{p['slug']}: no walkthrough keyframes for a {n}-step diagram")

# ---- 5. colour contrast (WCAG 2.x) -------------------------------------


def palette(block: str) -> dict[str, str]:
    return dict(re.findall(r"--([a-z]+):\s*(#[0-9a-fA-F]{6})", block))


light = palette(css.split("@media (prefers-color-scheme: dark)")[0])
dark = palette(css.split("@media (prefers-color-scheme: dark)")[1].split("}")[0] + "}")


def lum(hexcode: str) -> float:
    rgb = [int(hexcode[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a: str, b: str) -> float:
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


TEXT_PAIRS = [("ink", "paper"), ("muted", "paper"), ("accent", "paper"), ("ink", "wash"),
              ("muted", "wash"), ("warn", "wash"), ("paper", "ok")]
EDGE_PAIRS = [("line", "paper")]          # borders that carry meaning need 3:1

for name, pal in (("light", light), ("dark", dark)):
    for fg, bg in TEXT_PAIRS:
        r = ratio(pal[fg], pal[bg])
        if r < 4.5:
            fail(f"contrast {name}: {fg} on {bg} is {r:.2f}:1 (needs 4.5)")
    for fg, bg in EDGE_PAIRS:
        r = ratio(pal[fg], pal[bg])
        if r < 3:
            fail(f"contrast {name}: {fg} on {bg} is {r:.2f}:1 (needs 3)")

# ---- report -------------------------------------------------------------
n_ext = len({h for pg in parsed.values() for h in pg.links if h.startswith("http")})
print(f"checked {len(PAGES)} pages, {n_ext} distinct external links, 2 colour schemes")
if failures:
    print("\n".join(f"FAIL  {f}" for f in failures))
    sys.exit(1)
print("all checks passed")
