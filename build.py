#!/usr/bin/env python3
"""Generate the static site from content.py. Standard library only.

    python3 build.py

Every project page uses the same blocks in the same order. A block whose
content does not exist yet (demo, evidence ledger, repository links) is left
out rather than mocked.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
from pathlib import Path

from content import CV, REFS, SITE, STATUS, V2E

ROOT = Path(__file__).resolve().parent


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def long_date(iso: str) -> str:
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


def brand() -> str:
    return SITE["display_name"] or SITE["github_username"]


def status_label(key: str) -> str:
    return f'<span class="status status--{key}">{esc(STATUS[key][0])}</span>'


def ref_link(key: str) -> str:
    title, url = REFS[key]
    return f'<a href="{esc(url)}">{esc(title)}</a>'


ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "out": '<path d="M7 17 17 7M8 7h9v9"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
}


def icon(name: str) -> str:
    return (
        '<svg class="icon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


def initials(name: str) -> str:
    words = [w for w in name.replace(",", " ").split() if w[:1].isalpha() and w.lower() not in {"of", "the", "ltd"}]
    return "".join(w[0].upper() for w in words[:2]) or "•"


def elsewhere_links(up: str) -> list[tuple[str, str]]:
    links = []
    if SITE["linkedin_url"]:
        links.append(("LinkedIn", SITE["linkedin_url"]))
    links.append(("GitHub", REFS["github-profile"][1]))
    if SITE["resume_path"]:
        links.append(("Résumé (PDF)", up + SITE["resume_path"]))
    return links


def page(*, title: str, description: str, body: str, depth: int, path: str, home: bool = False) -> str:
    up = "../" * depth
    index = f"{up}index.html"
    canonical = ""
    if SITE["base_url"]:
        url = SITE["base_url"].rstrip("/") + "/" + path
        canonical = f'\n<link rel="canonical" href="{esc(url)}">\n<meta property="og:url" content="{esc(url)}">'
    nav = "\n".join(
        f'<li><a href="{index}#{anchor}">{label}</a></li>'
        for label, anchor in (("About", "about"), ("Skills", "skills"), ("Projects", "projects"), ("Experience", "experience"))
    )
    social = "\n".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in elsewhere_links(up))
    site_links = "\n".join(
        f'<li><a href="{index}#{anchor}">{label}</a></li>'
        for label, anchor in (("About", "about"), ("Skills", "skills"), ("Projects", "projects"),
                              ("Experience", "experience"), ("Contact", "contact"))
    )
    main_class = "home" if home else "article container"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="author" content="{esc(brand())}">
<meta name="theme-color" content="#faf6f3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1c1c18" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">{canonical}
<link rel="icon" type="image/svg+xml" href="{up}assets/favicon.svg">
<link rel="preload" href="{up}assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
<div class="container nav-bar">
<a class="brand" href="{index}"><span class="brand-mark" aria-hidden="true">SS</span><span class="brand-name">{esc(brand())}</span></a>
<nav class="site-nav" aria-label="Site">
<ul>
{nav}
</ul>
</nav>
<a class="btn btn-accent nav-cta" href="{index}#contact">Get in touch</a>
</div>
</header>
<main id="main" class="{main_class}">
{body}
</main>
<footer class="site-foot">
<div class="container foot-grid">
<div class="foot-brand">
<p class="foot-name">{esc(brand())}</p>
<p>{esc(SITE["cv_headline"])}</p>
<p>{esc(SITE["location"])}</p>
</div>
<div>
<p class="foot-head">Elsewhere</p>
<ul>
{social}
</ul>
</div>
<div>
<p class="foot-head">Site</p>
<ul>
{site_links}
</ul>
</div>
</div>
<div class="container foot-base">
<p>{esc(SITE["ai_note"])}</p>
<p>Last updated <time datetime="{SITE["updated"]}">{long_date(SITE["updated"])}</time>.</p>
</div>
</footer>
</body>
</html>
"""


# ---------------------------------------------------------------- home page

def keep_compounds(text: str) -> str:
    """Keep hyphenated words such as open-source on one line in short labels."""
    return re.sub(r"\b(\w+(?:-\w+)+)\b", r'<span class="nowrap">\1</span>', text)


def chips(items: list[str], cls: str = "chips") -> str:
    return f'<ul class="{cls}">' + "".join(f"<li>{esc(t)}</li>" for t in items) + "</ul>"


# ------------------------------------------------------------ Voice-to-eMDR

V2E_DIR = ROOT / "imports" / "voice-to-emdr"
LABEL_KEY = {label: key for key, (label, _) in STATUS.items()}
VERIFIED = {url for _, url in REFS.values()}
URL_RE = re.compile(r"https?://[^\s<>()]+[^\s<>().,;:]")


def v2e_entries() -> list[dict]:
    """The product and its modules, from the repository's site export, in README order."""
    order = ["product"] + [m for m, _ in V2E["modules"]]
    summaries = dict(V2E["modules"])
    summaries["product"] = f"{V2E['summary']} {V2E['tagline']}"
    entries = []
    for slug in order:
        meta = json.loads((V2E_DIR / slug / "project.json").read_text(encoding="utf-8"))
        title, blocks = parse_page((V2E_DIR / slug / "page.md").read_text(encoding="utf-8"))
        meta.update(slug=slug, title=title, blocks=blocks, summary=summaries[slug],
                    key=LABEL_KEY[meta["status"]],
                    path="projects/voice-to-emdr/" + ("" if slug == "product" else f"{slug}/"))
        entries.append(meta)
    return entries


def parse_page(md: str) -> tuple[str, dict[str, str]]:
    title, current, blocks = "", None, {}
    for line in md.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            current = line[3:].strip()
            blocks[current] = []
        elif current is not None:
            blocks[current].append(line)
    return title, {k: "\n".join(v).strip() for k, v in blocks.items()}


def md_inline(text: str) -> str:
    out = []
    for part in re.split(r"(`[^`]+`)", text):
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append(f"<code>{esc(part[1:-1])}</code>")
        else:
            out.append(esc(part))
    return "".join(out)


def md_blocks(text: str) -> str:
    """Paragraphs, bullet lists and fenced code: all the page.md files use."""
    out, para, items, code = [], [], [], None

    def flush() -> None:
        if para:
            out.append(f"<p>{md_inline(' '.join(para))}</p>")
            para.clear()
        if items:
            out.append("<ul>" + "".join(f"<li>{md_inline(i)}</li>" for i in items) + "</ul>")
            items.clear()

    for line in text.splitlines():
        if code is not None:
            if line.startswith("```"):
                out.append('<pre class="code"><code>' + esc("\n".join(code)) + "</code></pre>")
                code = None
            else:
                code.append(line)
        elif line.startswith("```"):
            flush()
            code = []
        elif line.startswith("- "):
            if para:
                flush()
            items.append(line[2:].strip())
        elif not line.strip():
            flush()
        else:
            para.append(line.strip())
    flush()
    return "\n".join(out)


def v2e_links(e: dict, up: str) -> str:
    """The page's Links block as links. A line whose address is not on the verified list
    (a repository that does not exist yet) is left out, not mocked."""
    links = []
    for line in e["blocks"].get("Links", "").splitlines():
        if not line.startswith("- "):
            continue
        label, _, url = line[2:].partition(": ")
        url = url.strip()
        if url in VERIFIED:
            links.append((label.strip(), url))
    links.insert(0, ("Voice-to-eMDR repository", REFS[V2E["repo"]][1]))
    if e["slug"] == "product":
        links.append(("Workbench walk-through video", REFS["v2e-workbench-video"][1]))
    items = "\n".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in links)
    return f'<ul class="refs">\n{items}\n</ul>'


def v2e_highlights_for(module: str) -> list[dict]:
    return [h for h in V2E["highlights"] if h["module"] == module]


def render_highlight(h: dict, *, home: bool, entries_by_slug: dict) -> str:
    code_label, code_url = REFS[h["code"]]
    where = ""
    if home:
        m = entries_by_slug[h["module"]]
        where = f'<p class="highlight-module">In <a href="{m["path"]}index.html#highlights">{esc(m["title"])}</a></p>\n'
    tag = "h4" if home else "h3"
    hid = f'hl-{h["slug"]}' if home else h["slug"]
    return f"""<li id="{hid}" class="highlight">
<p class="highlight-stage">{esc(h["stage"])}</p>
<{tag}>{esc(h["name"])}</{tag}>
{where}<p class="highlight-text">{esc(h["text"])}</p>
<p class="highlight-evidence"><span>Evidence</span>{md_inline(h["evidence"].replace("ledger/raw/triage.jsonl", "`ledger/raw/triage.jsonl`"))}</p>
<p class="links"><a class="text-link" href="{esc(code_url)}">Code: {esc(code_label)} {icon("out")}</a></p>
</li>"""


def render_v2e_page(e: dict) -> str:
    depth = e["path"].count("/")
    up = "../" * depth
    b = e["blocks"]
    m = re.match(r"(Runnable|Demo on bundled data|Design \(not built\)), (\d{4}-\d{2}-\d{2})\.\s*(.*)", b["Status"], re.S)
    label, as_of, status_note = m.group(1), m.group(2), " ".join(m.group(3).split())
    assert label == e["status"], (e["slug"], label, e["status"])

    back = [f'<a href="{up}index.html#projects">All projects</a>']
    if e["slug"] != "product":
        back.append('<a href="../index.html">Voice-to-eMDR</a>')
    video = ""
    if e["slug"] == "product":
        src = f"{up}imports/voice-to-emdr/product/workbench.webm"
        video = f"""
<figure class="video">
<video controls muted playsinline preload="metadata" width="800" height="562" src="{src}">
<a href="{esc(REFS['v2e-workbench-video'][1])}">Workbench walk-through video</a>
</video>
<figcaption>The Workbench walk-through recorded by the repository's demo script: a synthetic case, a scripted fixture signer and the local eMDR mock.</figcaption>
</figure>"""

    sections = []
    mine = v2e_highlights_for(e["slug"])
    if mine:
        items = "\n".join(render_highlight(h, home=False, entries_by_slug={}) for h in mine)
        sections.append(f"""<h2 id="highlights">Highlights</h2>
<p class="note">Written for this portfolio from the module's code and ledger at commit <code>{esc(V2E["commit"])}</code>. The sections after it are imported unchanged.</p>
<ol class="highlights highlights--page">
{items}
</ol>""")
    for heading, anchor in (("Demo", "demo"), ("How it works", "how"), ("Evals, serving and agents", "evals"),
                            ("Built on", "built-on"), ("Evidence ledger", "evidence"),
                            ("What went wrong", "what-went-wrong"), ("Skills shown", "skills")):
        if b.get(heading):
            extra = video if heading == "Demo" else ""
            sections.append(f'<h2 id="{anchor}">{heading}</h2>\n<div class="prose">\n{md_blocks(b[heading])}\n</div>{extra}')

    body = f"""<div class="page-top">
<p class="back">{" · ".join(back)}</p>
<h1>{esc(e["title"])}</h1>
<p class="lede">{esc(e["summary"])}</p>
</div>

<dl class="ledger">
<dt>Status</dt>
<dd>{status_label(e["key"])}<span class="when">as of <time datetime="{as_of}">{long_date(as_of)}</time></span><p class="status-note">{md_inline(status_note)}</p></dd>
<dt>Claim</dt>
<dd><p>{md_inline(" ".join(b["Claim"].split()))}</p></dd>
<dt>Run it</dt>
<dd>{md_blocks(b["Run it"])}</dd>
</dl>

{chr(10).join(sections)}

<h2 id="links">Links</h2>
{v2e_links(e, up)}
<p class="note">Imported unchanged from the repository's site export at commit <code>{esc(V2E["commit"])}</code> on {long_date(V2E["imported"])}. Every number cites a row in the module's evidence ledger, with its raw result file, run date, pinned model snapshot and interval.</p>
"""
    return page(
        title=f"{e['title']}: {e['status']} | {brand()}",
        description=e["summary"],
        body=body,
        depth=depth,
        path=e["path"],
    )


def render_v2e_home(entries: list[dict]) -> str:
    product, modules = entries[0], entries[1:]
    tag_class = {"AI": "flow-tag flow-tag--ai", "human": "flow-tag flow-tag--human"}
    flow = "".join(
        f'<li>{esc(step)}<span class="{tag_class.get(who, "flow-tag")}">{esc(who)}</span></li>' for step, who in V2E["flow"]
    )
    by_slug = {e["slug"]: e for e in entries}

    def includes(slug: str) -> str:
        hs = v2e_highlights_for(slug)
        if not hs:
            return ""
        links = "".join(f'<li><a href="#hl-{h["slug"]}">{esc(h["name"])}</a></li>' for h in hs)
        return f'\n<div class="module-includes"><span>Includes</span><ul>{links}</ul></div>'

    used = [k for k in ("runnable", "demo", "design") if any(e["key"] == k for e in entries)]
    legend = "\n".join(f"<dt>{status_label(k)}</dt><dd>{esc(STATUS[k][1])}</dd>" for k in used)
    highlights = "\n".join(render_highlight(h, home=True, entries_by_slug=by_slug) for h in V2E["highlights"])

    cards = []
    for n, e in enumerate(modules, 1):
        cards.append(f"""<li class="module-card">
<p class="project-num">{n:02d}</p>
<h4><a href="{e["path"]}index.html">{esc(e["title"])}</a></h4>
{status_label(e["key"])}
<p class="module-summary">{esc(e["summary"])}</p>
<p class="module-claim"><span>Claim</span>{esc(e["claim"])}</p>{includes(e["slug"])}
<p class="links"><a class="text-link" href="{e["path"]}index.html">Read more {icon("arrow")}</a></p>
</li>""")
    repo = REFS[V2E["repo"]][1]
    return f"""<article class="feature">
<div class="feature-copy">
<p class="project-num">The product</p>
<h3 class="project-title"><a href="{product["path"]}index.html">{esc(product["title"])}</a></h3>
{status_label(product["key"])}
<p class="project-claim">{esc(product["claim"])} {esc(V2E["context"])}</p>
<p class="feature-note">{esc(V2E["disclaimer"])}</p>
<p class="feature-note">{esc(V2E["authorship"])}</p>
<p class="links"><a class="text-link" href="{product["path"]}index.html">Read the project page {icon("arrow")}</a> <a class="text-link" href="{esc(repo)}">Repository {icon("out")}</a></p>
</div>
<div class="project-visual is-built" aria-hidden="true">
<p class="window-bar"><span></span><span></span><span></span><em>voice-to-emdr</em></p>
<ol class="mini-flow">{flow}</ol>
<p class="window-caption">The README's business view: only a person can sign.</p>
</div>
</article>

<h3 class="sub-title">The six modules</h3>
<ol class="module-grid">
{chr(10).join(cards)}
</ol>
<p class="note">Each claim cites a row in that module's evidence ledger, with its raw result file, run date, pinned model snapshot and interval. Imported from the repository's site export at commit <code>{esc(V2E["commit"])}</code>.</p>
<dl class="key key--legend">
{legend}
</dl>

<h3 id="inside" class="sub-title">Inside the modules</h3>
<p class="prose"><strong>{esc(SITE["headline"])}.</strong> {esc(SITE["positioning"])} Five pieces of that work, from deployment to training data, and the module each one lives in:</p>
<ol class="highlights">
{highlights}
</ol>"""


def render_home() -> str:
    stack = []
    for _, items in CV["skill_groups"]:
        stack.extend(items)
    strip = "".join(f"<li>{esc(t)}</li>" for t in stack)

    stats = "\n".join(
        f'<li><strong>{esc(big)}</strong><span>{keep_compounds(esc(small))}</span></li>' for big, small in CV["stats"]
    )

    roles = []
    for r in CV["experience"]:
        org = r["company"] + (f" · Client: {r['client']}" if r.get("client") else "")
        when = r["dates"] + (f" · {r['place']}" if r.get("place") else "")
        points = "".join(f"<li>{esc(x)}</li>" for x in r["points"])
        code_link = ""
        if r["company"] == "Independent Research":
            code_link = (f'\n<p class="role-link"><a class="text-link" href="projects/voice-to-emdr/index.html">'
                         f'The code: {esc(V2E["name"])} {icon("arrow")}</a></p>')
        roles.append(
            f"""<li class="role">
<span class="role-mark" aria-hidden="true">{esc(initials(r.get("client") or r["company"]))}</span>
<article class="role-card">
<p class="role-when">{esc(when)}</p>
<h3 class="role-title">{esc(r["role"])}</h3>
<p class="role-org">{esc(org)}</p>
<ul class="role-points">{points}</ul>
{chips(r["tags"], "chips chips--quiet")}{code_link}
</article>
</li>"""
        )

    education = "\n".join(
        f'<li class="edu-card"><span class="edu-year">{esc(e["year"])}</span>'
        f'<h4>{esc(e["degree"])}</h4><p>{esc(e["school"])}</p></li>'
        for e in CV["education"]
    )

    groups = "\n".join(
        f'<li class="skill-card"><h3>{esc(name)}</h3>{chips(items)}</li>' for name, items in CV["skill_groups"]
    )

    about = "\n".join(f"<p>{esc(par)}</p>" for par in CV["summary"])

    contact = "\n".join(
        f'<li><a class="contact-link" href="{esc(u)}"><span>{esc(t)}</span>{icon("out")}</a></li>'
        for t, u in elsewhere_links("")
    )

    current = CV["experience"][0]
    edu0 = CV["education"][0]
    v2e = v2e_entries()

    body = f"""<section class="hero" aria-labelledby="hero-title">
<div class="container hero-inner">
<div class="hero-copy">
<p class="eyebrow">{esc(SITE["eyebrow"])}</p>
<h1 id="hero-title" class="hero-title">Hey, I'm <mark>Shamik</mark>.</h1>
<p class="hero-lede">I build LLM, RAG, LLM-evaluation and RLHF systems, on top of 12+ years of Java and cloud-native microservices for Fortune 100 and Fortune 500 clients.</p>
<div class="cta-row">
<a class="btn btn-dark" href="#projects">View projects {icon("arrow")}</a>
<a class="btn btn-ghost" href="{esc(SITE["resume_path"])}">Download résumé {icon("download")}</a>
</div>
<p class="hero-meta">{icon("pin")} {esc(SITE["location"])}</p>
</div>
<aside class="hero-card" aria-label="Profile summary">
<div class="hero-card-top">
<p class="pill"><span class="dot" aria-hidden="true"></span>{esc(SITE["availability"].split(". ")[-1].rstrip("."))}</p>
<p class="monogram" aria-hidden="true">SS</p>
</div>
<dl class="hero-card-rows">
<div><dt>Currently</dt><dd>{esc(current["role"])}</dd></div>
<div><dt>Clients</dt><dd>{esc(CV["clients"])}</dd></div>
<div><dt>Education</dt><dd>{esc(edu0["school"].split(" (")[0])}, {esc(edu0["degree"].replace("Post Graduate Program", "PG Program"))}</dd></div>
<div><dt>Focus</dt><dd>{esc(SITE["headline"])}</dd></div>
</dl>
</aside>
</div>
<div class="strip" aria-hidden="true">
<div class="strip-track"><ul>{strip}</ul><ul>{strip}</ul></div>
</div>
</section>

<section id="about" class="section" aria-labelledby="about-title">
<div class="container split">
<div>
<p class="eyebrow">About</p>
<h2 id="about-title" class="section-title">From enterprise back ends to <mark>GenAI systems</mark>.</h2>
</div>
<div class="prose-lg">
{about}
</div>
</div>
<div class="container">
<ul class="stats">
{stats}
</ul>
</div>
</section>

<section id="skills" class="section section-alt" aria-labelledby="skills-title">
<div class="container">
<p class="eyebrow">Skills</p>
<h2 id="skills-title" class="section-title one-line">GenAI on top of solid <mark>distributed systems</mark>.</h2>
<ul class="skill-grid">
{groups}
</ul>
</div>
</section>

<section id="projects" class="section section-dark" aria-labelledby="projects-title">
<div class="container">
<p class="eyebrow">Projects · Built and published</p>
<h2 id="projects-title" class="section-title">Six modules, <mark>one product</mark>.</h2>
<p class="section-lede">{esc(V2E["name"])}: {esc(V2E["summary"][0].lower() + V2E["summary"][1:])} {esc(V2E["tagline"])}</p>
{render_v2e_home(v2e)}
</div>
</section>

<section id="experience" class="section" aria-labelledby="experience-title">
<div class="container">
<p class="eyebrow">Experience</p>
<h2 id="experience-title" class="section-title one-line">12+ years of shipping systems at <mark>enterprise scale</mark>.</h2>
<ol class="timeline">
{chr(10).join(roles)}
</ol>
<h3 id="education" class="sub-title">Education</h3>
<ul class="edu-grid">
{education}
</ul>
</div>
</section>

<section id="contact" class="section section-alt" aria-labelledby="contact-title">
<div class="container contact">
<p class="eyebrow">Contact</p>
<h2 id="contact-title" class="section-title">Let's <mark>talk</mark>.</h2>
<p class="section-lede">{esc(SITE["availability"])} LinkedIn is the best way to reach me.</p>
<ul class="contact-list">
{contact}
</ul>
</div>
</section>
"""
    return page(
        title=f"{brand()} | {SITE['eyebrow']}",
        description=f"{brand()}: {SITE['cv_headline']}. {SITE['positioning']}",
        body=body,
        depth=0,
        path="",
        home=True,
    )


def write(rel: str, text: str) -> None:
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {rel}")


def main() -> None:
    write("index.html", render_home())
    for e in v2e_entries():
        write(f"{e['path']}index.html", render_v2e_page(e))
    (ROOT / ".nojekyll").touch()


if __name__ == "__main__":
    main()
