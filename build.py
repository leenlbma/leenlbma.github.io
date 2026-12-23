"""Build the public site using a single, already published biography."""
import json
import shutil
from html import escape
from pathlib import Path
from typing import NamedTuple
from urllib.request import urlopen

from artwork import ARROW, MARK, cover_art, orbit

HOME = "https://leenlbma.github.io/"
SOURCE = HOME + "leenlbma/data/bio.txt"
GITHUB = "https://github.com/leenlbma"
OUT = Path(__file__).resolve().parent / "_site"
SUMMARY = "Software engineer and writer working on AI for e-commerce."
PROFILE = {
    "@context": "https://schema.org",
    "@type": "Person",
    "@id": HOME + "#person",
    "name": "Leen Ma",
    "alternateName": ["LeenMa", "leen", "leenlbma"],
    "url": HOME,
    "description": SUMMARY,
    "sameAs": [GITHUB],
    "subjectOf": {"@type": "TextDigitalDocument", "url": HOME + "bio.txt",
                  "name": "Leen Ma’s biography", "inLanguage": "en"},
}


def read_bio(url):
    with urlopen(url, timeout=25) as response:
        if response.headers.get_content_type() != "text/plain":
            raise ValueError("Expected a plain-text biography")
        body = response.read()
    if not body.decode("utf-8").strip():
        raise ValueError("Empty biography")
    return body


class Publication(NamedTuple):
    key: str
    name: str
    summary: str
    slug: str

    @property
    def url(self):
        return HOME + self.slug + "/"


GUIDES = [
    Publication("infer", "LLM Inference Handbook",
                "Use interactive simulations to explore latency, GPU memory, throughput, and serving costs.",
                "llm-infer"),
    Publication("panorama", "LLM Algorithms Panorama",
                "Twelve articles and 72 illustrated cards cover model architecture, training, inference, retrieval, and agents.",
                "llm-panorama"),
    Publication("shopping", "Shopping Agent",
                "Follow one search for running shoes through eight interactive lessons on training, engineering, evaluation, and memory.",
                "shopping-agent"),
]
ESSAYS = [
    Publication("reorganize", "Reorganize",
                "Who makes decisions when people and AI agents share the work?", "reorganize"),
    Publication("aesthetic", "Aesthetic Engineering",
                "How do we choose between AI-generated images and explain our choices?", "aesthetic-engineering"),
    Publication("notes", "AI Notes",
                "Personal essays on building software and working with AI.", "ai-notes"),
]
PROJECTS = [
    ("TianMu-Video", "Generating product videos from images and briefs.",
     "https://arxiv.org/abs/2612.10308"),
    ("Easy-Retry", "Retrying failed operations in distributed systems.",
     "https://github.com/alibaba/easy-retry"),
    ("KBF", "Extending business logic in a shared system.",
     "https://github.com/kwai/kwai-business-extension-framwork"),
]


def cover(book):
    return f"""<span class="cover {book.key}" aria-hidden="true">
<span class="author">Leen Ma</span><span class="title">{escape(book.name)}</span>
{cover_art(book.key)}</span>"""


PROJECT_NOTES = {
    "TianMu-Video": "How can a video show a product in motion without changing its appearance? The TianMu team studied this question across 500 production requests, measuring both usability and cost.",
    "Easy-Retry": "When a distributed operation fails, a service needs to remember which work to retry. This Java framework lets developers choose how to store pending tasks.",
    "KBF": "Different businesses often share a core workflow but need different rules at specific steps. The Kwai Business Extension Framework gives each business a place to implement those rules.",
}


def project_list(*, expanded=False):
    rows = []
    for i, (title, detail, url) in enumerate(PROJECTS, 1):
        kind = "Paper" if url.startswith("https://arxiv.org/") else "GitHub"
        if expanded:
            detail = PROJECT_NOTES[title]
        rows.append(f'<li><a href="{url}"><small>0{i}</small><strong>{title}</strong>'
                    f'<span>{escape(detail)}</span><span class="source">{kind} {ARROW}</span></a></li>')
    return f'<ul class="projects">{"".join(rows)}</ul>'


def homepage():
    shelf = "".join(f'<li><a href="{book.url}" aria-label="Read {book.name}">'
                    f'{cover(book)}</a></li>' for book in GUIDES + ESSAYS)
    return f"""<section class="hero">
<div><h1>Leen Ma<span aria-hidden="true">.</span></h1>
<p>Software engineer and writer. I lead the AI Foundation Center at Kuaishou E-commerce.</p>
<a class="bio" href="/bio.txt">Read biography {ARROW}</a></div>
<div class="orbit">{orbit()}</div>
</section>
<section class="collection">
<div class="section-head"><h2>Writing</h2><a href="/writing/">All writing {ARROW}</a></div>
<ul class="shelf">{shelf}</ul>
</section>
<section class="collection">
<div class="section-head"><h2>Projects</h2><a href="/projects/">All projects {ARROW}</a></div>
{project_list()}
</section>"""


def publication_list(books):
    entries = []
    for book in books:
        entries.append(f"""<li>
<a class="publication" href="{book.url}">
{cover(book)}<div><h3>{escape(book.name)} {ARROW}</h3><p>{escape(book.summary)}</p></div>
</a><a class="repo" href="{GITHUB}/{book.slug}" aria-label="{book.name} on GitHub">GitHub {ARROW}</a></li>""")
    return '<ul class="library">' + "".join(entries) + '</ul>'


def writing():
    return f"""<h1>Writing<span aria-hidden="true">.</span></h1>
<section><h2>Technical guides</h2><p class="note">Written in Chinese</p>
{publication_list(GUIDES)}</section>
<section><h2>Essays</h2>{publication_list(ESSAYS)}</section>"""


def projects():
    return f"""<h1>Projects<span aria-hidden="true">.</span></h1>
<p class="intro">Selected research and open-source projects by Leen Ma and collaborators.</p>
{project_list(expanded=True)}"""


def page(path, title, description, content):
    links = []
    for url, label in [("writing/", "Writing"), ("projects/", "Projects")]:
        current = ' aria-current="page"' if path == url else ''
        links.append(f'<a href="/{url}"{current}>{label}</a>')
    metadata = "" if path else (
        '<link rel="alternate" type="text/plain" href="/bio.txt" title="English biography">\n'
        '<script type="application/ld+json">' + json.dumps(PROFILE, ensure_ascii=False) + '</script>')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title + ' · Leen Ma' if path else title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{HOME + path}">
<link rel="stylesheet" href="/style.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 32'%3E%3Cpath fill='%232449ec' d='M0 3h6v20h7v6H0zM10 3h6l6 10 6-10h6v26h-6V13l-6 10-6-10v6h-6z'/%3E%3C/svg%3E">
{metadata}
</head>
<body>
<header><a class="mark" href="/" aria-label="Leen Ma home">{MARK}</a>
<nav aria-label="Main">{"".join(links)}<a href="{GITHUB}">GitHub {ARROW}</a></nav></header>
<main class="{'inner' if path else 'home'}">{content}</main>
<footer><a href="/">Leen Ma</a><a href="/bio.txt">bio.txt</a><a href="/llms.txt">llms.txt</a>
<a href="/profile.json">profile.json</a></footer>
</body>
</html>
"""


def build(bio):
    OUT.mkdir(exist_ok=True)
    for path in ("bio.txt", "data/bio.txt"):
        target = OUT / path
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(bio)
    for path, title, description, content in [
        ("", "Leen Ma", SUMMARY, homepage()),
        ("projects/", "Projects", "Research and open-source projects by Leen Ma and collaborators.", projects()),
        ("writing/", "Writing", "Technical guides and essays by Leen Ma on AI, design, and teamwork.", writing()),
    ]:
        (OUT / path).mkdir(exist_ok=True)
        (OUT / path / "index.html").write_text(page(path, title, description, content), encoding="utf-8")
    shutil.copyfile(Path(__file__).with_name("style.css"), OUT / "style.css")
    (OUT / "profile.json").write_text(json.dumps(PROFILE, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sections = [
        ("Profile", [("Biography", "Full English bio in plain text.", HOME + "bio.txt"),
                     ("Person data", "Schema.org JSON-LD.", HOME + "profile.json"),
                     ("GitHub", "Public account and repositories.", GITHUB)]),
        ("Projects", PROJECTS),
        ("Technical guides in Chinese", [(b.name, b.summary, b.url) for b in GUIDES]),
        ("Essays", [(b.name, b.summary, b.url) for b in ESSAYS]),
    ]
    lines = ["# Leen Ma", "", "> " + SUMMARY]
    for title, links in sections:
        lines.extend(["", "## " + title, ""])
        lines.extend(f"- [{name}]({url}) — {detail}" for name, detail, url in links)
    (OUT / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build(read_bio(SOURCE))
