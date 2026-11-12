#!/usr/bin/env python3
"""Generate the static site from content.py. Standard library only.

    python3 build.py                  # regenerate the pages in place
    python3 build.py --export _site   # also copy the public files to _site/

Every project page uses the same blocks in the same order. A block whose
content does not exist yet (demo, evidence ledger, repository links) is left
out rather than mocked.
"""
from __future__ import annotations

import datetime as dt
import html
import shutil
import sys
from pathlib import Path

from content import CHANGELOG, LOOP, OPENED, PROJECTS, REFS, SITE, STATUS

ROOT = Path(__file__).resolve().parent
BY_SLUG = {p["slug"]: p for p in PROJECTS}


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


def page(*, title: str, description: str, body: str, depth: int, path: str) -> str:
    up = "../" * depth
    home = f"{up}index.html"
    canonical = ""
    if SITE["base_url"]:
        url = SITE["base_url"].rstrip("/") + "/" + path
        canonical = f'\n<link rel="canonical" href="{esc(url)}">\n<meta property="og:url" content="{esc(url)}">'
    github = REFS["github-profile"][1]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">{canonical}
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
<div class="wrap">
<a class="brand" href="{home}">{esc(brand())}</a>
<nav class="site-nav" aria-label="Site">
<ul>
<li><a href="{home}#projects">Projects</a></li>
<li><a href="{up}changelog/index.html">Changelog</a></li>
<li><a href="{esc(github)}">GitHub</a></li>
</ul>
</nav>
</div>
</header>
<main id="main" class="wrap">
{body}
</main>
<footer class="site-foot">
<div class="wrap">
<p>{esc(SITE["ai_note"])}</p>
<p>Last updated <time datetime="{SITE["updated"]}">{long_date(SITE["updated"])}</time>. Corrections are logged in the <a href="{up}changelog/index.html">changelog</a>.</p>
</div>
</footer>
</body>
</html>
"""


# ---------------------------------------------------------------- home page

def render_home() -> str:
    statuses = {p["status"] for p in PROJECTS}
    if statuses == {"design"}:
        standing = (
            f"<p><strong>Where this stands on {long_date(SITE['updated'])}.</strong> "
            "All five projects are designs. Nothing is built and nothing is measured, so no page here "
            "shows a result. Each project page says what will be measured and what already exists elsewhere.</p>"
        )
    else:
        counts = ", ".join(
            f"{sum(p['status'] == k for p in PROJECTS)} {STATUS[k][0].lower()}" for k in ("runnable", "demo", "design")
        )
        standing = f"<p><strong>Where this stands on {long_date(SITE['updated'])}.</strong> {esc(counts)}.</p>"

    key_rows = "\n".join(
        f"<dt>{status_label(k)}</dt><dd>{esc(STATUS[k][1])}</dd>" for k in ("design", "demo", "runnable")
    )

    loop_items = "\n".join(
        f'<li><a href="projects/{slug}/index.html">{esc(verb)}</a><span>{esc(BY_SLUG[slug]["name"])}</span></li>'
        for verb, slug in LOOP
    )

    cards = []
    for p in PROJECTS:
        built = "" if p["status"] == "design" else ' class="is-built"'
        claim = p.get("claim") or f"No measured result yet. {p['card']}"
        links = [f'<a href="projects/{p["slug"]}/index.html">Read the design</a>']
        if p.get("demo_url"):
            links.insert(0, f'<a href="{esc(p["demo_url"])}">Watch the demo</a>')
        if p.get("run_url"):
            links.insert(1 if p.get("demo_url") else 0, f'<a href="{esc(p["run_url"])}">Run it</a>')
        if p.get("repo_url"):
            links.append(f'<a href="{esc(p["repo_url"])}">Source code</a>')
        cards.append(
            f"""<li{built}>
<div class="project-head">
<h3><a href="projects/{p["slug"]}/index.html">{esc(p["name"])}</a></h3>
{status_label(p["status"])}
</div>
<p>{esc(claim)}</p>
<p class="links">{", ".join(links)}</p>
</li>"""
        )

    contact = [f'<a href="{esc(REFS["github-profile"][1])}">GitHub</a>']
    if SITE["email"]:
        contact.insert(0, f'<a href="mailto:{esc(SITE["email"])}">{esc(SITE["email"])}</a>')
    if SITE["linkedin_url"]:
        contact.append(f'<a href="{esc(SITE["linkedin_url"])}">LinkedIn</a>')
    if SITE["resume_path"]:
        contact.append(f'<a href="{esc(SITE["resume_path"])}">Résumé (PDF)</a>')

    body = f"""<div class="page-top">
<h1>{esc(SITE["headline"])}</h1>
<p class="lede">{esc(SITE["positioning"])}</p>
<p class="meta">{esc(SITE["availability"])}</p>
</div>

<div class="standing">
{standing}
<dl class="key">
{key_rows}
</dl>
<p class="note">A dashed outline marks something planned. It turns solid when the thing exists.</p>
</div>

<h2 id="loop">The loop</h2>
<p class="prose">{esc(SITE["tagline"])} The five projects share one synthetic enterprise sandbox and read as a single loop.</p>
<ol class="loop">
{loop_items}
</ol>
<p class="loop-note">Training signal from step 5 feeds the next deployment in step 1.</p>

<h2 id="projects">Projects, in build order</h2>
<ol class="projects">
{chr(10).join(cards)}
</ol>

<h2 id="contact">Contact</h2>
<p>{", ".join(contact)}</p>
"""
    return page(
        title=f"{SITE['headline']} | {brand()}",
        description=SITE["positioning"],
        body=body,
        depth=0,
        path="",
    )


# ------------------------------------------------------------- project page

def render_flow(p: dict) -> str:
    nodes = []
    for node in p["flow"]:
        title, text = node[0], node[1]
        extra = ""
        if len(node) > 2:
            extra = '\n<ul class="systems">\n' + "\n".join(f"<li>{esc(s)}</li>" for s in node[2]) + "\n</ul>"
        nodes.append(f"<li><strong>{esc(title)}</strong><p>{text}</p>{extra}</li>")
    built = " is-built" if p["status"] != "design" else ""
    caption = (
        "Design diagram. Nothing in it is built yet. The walkthrough steps through the plan; "
        "it is not a recording of a run."
        if p["status"] == "design"
        else "How a run moves through the tool."
    )
    toggle = f"walk-{p['slug']}"
    return f"""<figure class="walk">
<input class="walk-toggle" type="checkbox" id="{toggle}">
<label class="walk-label" for="{toggle}"><span class="when-off">Play the walkthrough</span><span class="when-on">Stop the walkthrough</span></label>
<ol class="flow flow--n{len(nodes)}{built}">
{chr(10).join(nodes)}
</ol>
<figcaption>{caption}</figcaption>
</figure>"""


def render_refs(items: list) -> str:
    return '<ul class="refs">\n' + "\n".join(
        f"<li>{ref_link(key)}. {text}</li>" for key, text in items
    ) + "\n</ul>"


def render_project(p: dict) -> str:
    label, _ = STATUS[p["status"]]
    is_design = p["status"] == "design"

    claim = p.get("claim")
    if claim:
        claim_html = f"<p>{esc(claim)}</p>"
    else:
        claim_html = f"<p>No measured result yet.</p>\n<p><strong>What will be measured.</strong> {esc(p['measure'])}</p>"

    run_html = p.get("run_html") or "<p>Not runnable yet.</p>"

    demo_block = ""
    if p.get("demo_html"):
        demo_block = f'\n<h2 id="demo">Demo</h2>\n{p["demo_html"]}\n'

    ledger_block = ""
    if p.get("evidence_html"):
        ledger_block = f'\n<h2 id="evidence">Evidence ledger</h2>\n{p["evidence_html"]}\n'

    tools_block = ""
    if p["tools"]:
        tools_block = f"\n<h3>Closest existing tools</h3>\n{render_refs(p['tools'])}"

    risk_title = "Main risk" if is_design else "What went wrong"
    skills_title = "Skills this project is designed to show" if is_design else "Skills shown"

    links = list(p.get("links") or [])
    if p.get("repo_url"):
        links.insert(0, (f"Source repository ({SITE['projects_licence']})", p["repo_url"]))
    if links:
        links_html = '<ul class="refs">\n' + "\n".join(
            f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in links
        ) + "\n</ul>"
    else:
        links_html = "<p>No public repository yet. It will be linked here when one exists.</p>"

    body = f"""<div class="page-top">
<p class="back"><a href="../../index.html#projects">All projects</a></p>
<h1>{esc(p["name"])}</h1>
<p class="lede">{esc(p["summary"])}</p>
</div>

<dl class="ledger">
<dt>Status</dt>
<dd>{status_label(p["status"])}<span class="when">as of <time datetime="{SITE["updated"]}">{long_date(SITE["updated"])}</time></span></dd>
<dt>Claim</dt>
<dd>{claim_html}</dd>
<dt>Run it</dt>
<dd>{run_html}</dd>
</dl>
{demo_block}
<h2 id="how">How it works</h2>
{render_flow(p)}
<div class="prose how">
{p["how"]}
</div>

<h2 id="built-on">Built on</h2>
<h3>Prior art</h3>
{render_refs(p["prior"])}{tools_block}
<h3>Overlap</h3>
<div class="prose">
{p["overlap"]}
</div>
<p class="note">Every link in this section was opened on {long_date(OPENED)}.</p>
{ledger_block}
<h2 id="risk">{risk_title}</h2>
<div class="prose">
{p["risk"]}
</div>

<h2 id="skills">{skills_title}</h2>
<p class="prose">{esc(", ".join(p["skills"]))}.</p>

<h2 id="links">Links</h2>
<div class="prose">
{links_html}
</div>
"""
    return page(
        title=f"{p['name']}: {label} | {brand()}",
        description=p["summary"],
        body=body,
        depth=2,
        path=f"projects/{p['slug']}/",
    )


# ---------------------------------------------------------------- changelog

def render_changelog() -> str:
    entries = []
    for iso, lines in CHANGELOG:
        items = "\n".join(f"<li>{esc(line)}</li>" for line in lines)
        entries.append(f'<li><time datetime="{iso}">{long_date(iso)}</time><ul>\n{items}\n</ul></li>')
    body = f"""<div class="page-top">
<p class="back"><a href="../index.html">Home</a></p>
<h1>Changelog</h1>
<p class="lede">Dated releases and corrections. An error found after publishing is fixed the same day and logged here.</p>
</div>

<h2 id="entries">Entries</h2>
<ol class="log">
{chr(10).join(entries)}
</ol>
"""
    return page(
        title=f"Changelog | {brand()}",
        description="Dated releases and corrections for this site.",
        body=body,
        depth=1,
        path="changelog/",
    )


def write(rel: str, text: str) -> None:
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {rel}")


PUBLIC = ["index.html", "projects", "changelog", "assets", ".nojekyll"]


def export(dest: Path) -> None:
    """Copy only the files a visitor needs. The generator, the content source,
    the checks and the git history stay behind."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for name in PUBLIC:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, dest / name)
        else:
            shutil.copy2(src, dest / name)
    count = sum(1 for f in dest.rglob("*") if f.is_file())
    print(f"exported {count} public files to {dest}")


def main() -> None:
    write("index.html", render_home())
    for p in PROJECTS:
        write(f"projects/{p['slug']}/index.html", render_project(p))
    write("changelog/index.html", render_changelog())
    (ROOT / ".nojekyll").touch()
    if len(sys.argv) == 3 and sys.argv[1] == "--export":
        export(Path(sys.argv[2]).resolve())


if __name__ == "__main__":
    main()
