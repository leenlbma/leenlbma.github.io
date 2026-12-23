"""Build the public site using a single, already published biography."""
import json
import shutil
from html import escape
from pathlib import Path
from urllib.request import urlopen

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
PROJECTS = [
    ("TianMu-Video", "Generating product videos from images and briefs.",
     "https://arxiv.org/abs/2612.10308"),
    ("Easy-Retry", "Retrying failed operations in distributed systems.",
     "https://github.com/alibaba/easy-retry"),
    ("KBF", "Extending business logic in a shared system.",
     "https://github.com/kwai/kwai-business-extension-framwork"),
]
WRITING = [
    ("Reorganize", "Who makes decisions when people and AI agents share the work?",
     HOME + "reorganize/"),
    ("Aesthetic Engineering", "How do we choose between AI-generated images?",
     HOME + "aesthetic-engineering/"),
    ("AI Notes", "Personal essays on building software and working with AI.",
     HOME + "ai-notes/"),
]
INDEX = [
    ("Biography", "Full English bio in plain text.", HOME + "bio.txt"),
    ("Projects", "Research and open-source software.", HOME + "projects/"),
    ("Writing", "Essays on AI, design, and teamwork.", HOME + "writing/"),
]


def read_bio(url):
    with urlopen(url, timeout=25) as response:
        if response.headers.get_content_type() != "text/plain":
            raise ValueError("Expected a plain-text biography")
        body = response.read()
    if not body.decode("utf-8").strip():
        raise ValueError("Empty biography")
    return body


def page(path, title, description, links):
    rows = []
    for label, detail, url in links:
        arrow = "→" if url.startswith(HOME) else "↗"
        if not path and url.startswith(HOME):
            url = "/" + url[len(HOME):]
        rows.append(f'<li><a href="{escape(url)}"><strong>{escape(label)}</strong>'
                    f'<span>{escape(detail)}</span><i aria-hidden="true">{arrow}</i></a></li>')
    back = '<a href="/">← Leen Ma</a>' if path else ''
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
<link rel="icon" href="data:,">
{metadata}
</head>
<body>
<header><div><b aria-hidden="true">✳</b>{back}</div><a href="{GITHUB}">GitHub ↗</a></header>
<main>
<h1>{escape(title)}</h1>
<p>{escape(description)}</p>
<nav aria-label="{escape(title)}"><ul>{''.join(rows)}</ul></nav>
</main>
<footer><span>For AI readers</span><a href="/llms.txt">llms.txt</a><a href="/profile.json">profile.json</a></footer>
</body>
</html>
"""


def build(bio):
    OUT.mkdir(exist_ok=True)
    for path in ("bio.txt", "data/bio.txt"):
        target = OUT / path
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(bio)
    for path, title, description, links in [
        ("", "Leen Ma", SUMMARY, INDEX),
        ("projects/", "Projects", "Selected research and open-source projects by Leen Ma and collaborators.", PROJECTS),
        ("writing/", "Writing", "Three essay collections by Leen Ma, published under the name LeenMa.", WRITING),
    ]:
        (OUT / path).mkdir(exist_ok=True)
        (OUT / path / "index.html").write_text(page(path, title, description, links), encoding="utf-8")
    shutil.copyfile(Path(__file__).with_name("style.css"), OUT / "style.css")
    (OUT / "profile.json").write_text(json.dumps(PROFILE, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sections = [("Profile", [INDEX[0], ("Person data", "Schema.org JSON-LD.", HOME + "profile.json"),
                             ("GitHub", "Public account and repositories.", GITHUB)]),
                ("Projects", PROJECTS), ("Writing", WRITING)]
    lines = ["# Leen Ma", "", "> " + SUMMARY]
    for title, links in sections:
        lines.extend(["", "## " + title, ""])
        lines.extend(f"- [{name}]({url}) — {detail}" for name, detail, url in links)
    (OUT / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build(read_bio(SOURCE))
