#!/usr/bin/env python3
"""Writes the web site into docs/ from the library and the guides. Run it after changing either; tests check it is fresh."""
import json
import re
import shutil
import sys
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills/ascii-art/scripts"))
import ascii as art  # noqa: E402

URL = "https://labs.copperbaytech.com/ascii-art-toolbox/"  # where github.io forwards to; search engines need the final address
RAW = "https://raw.githubusercontent.com/Dukotah/ascii-art-toolbox/main/skills/ascii-art/"
REPO = "https://github.com/Dukotah/ascii-art-toolbox"
CSS = """
:root{color-scheme:dark;--bg:#0b0f14;--card:#111820;--line:#1f2a35;--text:#d7e0e8;--soft:#93a3b1;--a:#8fd3f4;--b:#ffb86b}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.6 system-ui,sans-serif}
main,header,footer{max-width:1120px;margin:auto;padding:0 20px}header{padding-top:20px;display:flex;gap:22px;flex-wrap:wrap;align-items:center}
header a{color:var(--soft);text-decoration:none}header a:first-child{color:var(--text);font-weight:650;margin-right:auto}a{color:var(--a)}
h1{font-size:clamp(28px,5vw,42px);line-height:1.15;margin:36px 0 10px;letter-spacing:-.02em}h2{margin:44px 0 12px;font-size:23px}
p{max-width:70ch}.soft{color:var(--soft)}pre,code{font-family:ui-monospace,'Cascadia Mono',SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace}
code{background:#16202a;padding:.1em .35em;border-radius:5px;font-size:.92em}pre code{background:none;padding:0}
pre{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;overflow:auto;font-size:13.5px;line-height:1.45;margin:0}
pre.art{line-height:1.12;font-size:12px;color:#eaf2f8;width:max-content;max-width:100%}
.piece{margin:0 0 30px}.bar{display:flex;gap:14px;align-items:center;margin:0 0 8px;color:var(--soft);font-size:14px}
button{font:inherit;font-size:14px;color:#0b0f14;background:var(--a);border:0;border-radius:8px;padding:5px 14px;cursor:pointer}
button:focus-visible,a:focus-visible,input:focus-visible{outline:2px solid var(--b);outline-offset:2px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(215px,1fr));gap:14px}
.grid a{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px;text-decoration:none;color:var(--text);display:flex;flex-direction:column;justify-content:space-between;gap:8px;overflow:hidden}
.grid a:hover{border-color:var(--a)}.grid pre{border:0;padding:0;background:none;font-size:8.6px;line-height:1.12;overflow:hidden;margin:auto}
input{font:inherit;width:100%;max-width:440px;background:var(--card);color:var(--text);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:0 0 18px}
img{max-width:100%;height:auto;border-radius:12px}table{border-collapse:collapse;display:block;overflow:auto}td,th{border:1px solid var(--line);padding:7px 11px;text-align:left;vertical-align:top}
footer{color:var(--soft);font-size:14px;padding:40px 20px 50px}
"""
JS = """document.addEventListener('click',async ev=>{const b=ev.target.closest('button[data-copy]');if(!b)return;
const t=document.getElementById(b.dataset.copy).textContent;try{await navigator.clipboard.writeText(t);b.textContent='Copied'}
catch{const r=document.createRange();r.selectNodeContents(document.getElementById(b.dataset.copy));const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected, press Ctrl+C'}
setTimeout(()=>b.textContent='Copy',1800)});
const q=document.querySelector('#q');q&&q.addEventListener('input',()=>{const v=q.value.trim().toLowerCase();document.querySelectorAll('.grid a').forEach(a=>a.hidden=!a.dataset.w.includes(v))});
document.head.append(Object.assign(document.createElement('style'),{textContent:'[hidden]{display:none!important}'}))"""


# page, title, words for the heading, one line, tags to collect
SETS = [
    ("space", "Space ASCII art: rocket, moon, Earth, Saturn, astronaut", "Space ASCII art", "Rockets, planets and astronauts in text, from NASA pictures. Good for launch and deploy messages.", {"space"}),
    ("animals", "Animal ASCII art to copy and paste", "Animal ASCII art", "Cats, dogs, wolves, owls, elephants and more, from old engravings and paintings.", {"animal"}),
    ("sea", "Sea ASCII art: ship, whale, crab, turtle, fish", "Sea ASCII art", "Ships and sea animals in text.", {"sea"}),
    ("fantasy", "Dragon, unicorn and fantasy ASCII art", "Fantasy and myth ASCII art", "Dragon, phoenix, unicorn, griffin and other creatures of myth.", {"myth"}),
    ("halloween", "Halloween ASCII art: skull, skeleton, bat", "Halloween ASCII art", "Skulls, bones and night animals. Also good for error and failure messages.", {"halloween"}),
    ("plants", "Flower and plant ASCII art", "Flower and plant ASCII art", "Rose, tulip, tree, cactus and mushrooms in text.", {"plant"}),
]
# what developers ask for by the name of a tool. These are pictures of the animal, not the logos.
TOOLS = [("Python", "snake"), ("Rust", "crab"), ("Linux", "penguin"), ("Docker", "whale"), ("PostgreSQL", "elephant"), ("Ollama and Llama", "llama"), ("Firefox", "fox"), ("GNU", "bison"), ("Perl and OCaml", "camel"), ("Rubber duck debugging", "duck")]


def page(path, title, about, body, up):
    canon = URL + path
    ld = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": about, "url": canon, "license": "https://creativecommons.org/publicdomain/zero/1.0/",
                     "isPartOf": {"@type": "WebSite", "name": "ASCII Art Toolbox", "url": URL}}).replace("<", "\\u003c")
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(title)}</title><meta name="description" content="{e(about, quote=True)}"><link rel="canonical" href="{canon}">'
            f'<meta property="og:title" content="{e(title, quote=True)}"><meta property="og:description" content="{e(about, quote=True)}">'
            f'<meta property="og:image" content="{URL}social.png"><meta name="twitter:card" content="summary_large_image">'
            f'<script type="application/ld+json">{ld}</script><link rel="stylesheet" href="{up}site.css"></head><body><header><a href="{up}">ASCII Art Toolbox</a><a href="{up}readme/">README banners</a>'
            f'<a href="{up}terminal/">Terminal apps</a><a href="{up}text-tools/">Text tools</a><a href="{up}broken/">Fix broken art</a><a href="{up}ai-agents/">For AI agents</a><a href="{REPO}">GitHub</a></header>'
            f'<main>{body}</main><footer>Art: CC0, drawn from public-domain pictures. Code: MIT. No tracking. <a href="{up}llms.txt">llms.txt</a></footer>'
            f'<script src="{up}site.js"></script></body></html>\n')


def md(text, up):
    """Just enough Markdown for our own guides."""
    def inline(s):
        s = re.sub(r"`([^`]+)`", lambda m: "\0" + e(m[1]) + "\1", s)
        parts = re.split(r"(\x00[^\x01]*\x01)", s)
        out = ""
        for p in parts:
            if p.startswith("\0"):
                out += "<code>" + p[1:-1] + "</code>"
            else:
                p = e(p, quote=False)
                p = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", p)
                out += re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', p)
        return out
    out, lines, i = [], text.strip().split("\n"), 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            j = next(k for k in range(i + 1, len(lines)) if lines[k].startswith("```"))
            out.append("<pre><code>" + e("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j
        elif ln.startswith("#"):
            n = len(ln) - len(ln.lstrip("#"))
            out.append(f"<h{n}>{inline(ln[n + 1:])}</h{n}>")
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", lines[i].strip()[1:-1])])
                i += 1
            i -= 1
            out.append("<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:]) + "</table>")
        elif re.match(r"\s*(-|\d+\.) ", ln):
            tag = "ul" if ln.lstrip().startswith("-") else "ol"
            items = []
            while i < len(lines) and re.match(r"\s*(-|\d+\.) ", lines[i]):
                items.append("<li>" + inline(re.sub(r"^\s*(-|\d+\.) ", "", lines[i])) + "</li>")
                i += 1
            i -= 1
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
        elif ln.strip():
            out.append("<p>" + inline(ln) + "</p>")
        i += 1
    return "\n".join(out)


def block(id, lines, note=""):
    return (f'<div class="piece"><div class="bar"><button data-copy="{id}">Copy</button><span>{note}</span></div>'
            f'<pre class="art" id="{id}">{e(chr(10).join(lines))}</pre></div>')


def readme_subjects(text):
    """The list of subjects in the README, kept in step with the library."""
    links = ", ".join(f"[{s}]({URL}art/{s.replace(' ', '-')}/)" for s in sorted({p["subject"] for p in art.library()}))
    return re.sub(r"(<!-- subjects -->\n).*?(\n<!-- end -->)", lambda m: m[1] + links + m[2], text, flags=re.S)


def build(out):
    pieces, subjects = art.library(), {}
    for p in pieces:
        subjects.setdefault(p["subject"], []).append(p)
    W = lambda path, text: ((out / path).parent.mkdir(parents=True, exist_ok=True), (out / path).write_bytes(text.encode("utf-8")))
    urls = [""]
    cards = []
    for s in sorted(subjects):
        ps, slug = subjects[s], s.replace(" ", "-")
        dots = sorted((p for p in ps if p["style"] == "dots"), key=lambda p: p["width"])
        first = dots[0]
        words = " ".join([s, *ps[0]["also"], *ps[0]["tags"]])
        cards.append(f'<a href="art/{slug}/" data-w="{e(words.lower(), quote=True)}"><pre aria-hidden="true">{e(chr(10).join(art.load(first)))}</pre><span>{e(s.capitalize())}</span></a>')
        name = s.capitalize()
        also = f" Also found as: {', '.join(ps[0]['also'])}." if ps[0]["also"] else ""
        body = [f"<h1>{e(name)} ASCII art</h1><p>{e(name)} drawn in text, in {len(ps)} sizes, ready to copy and paste. Free for any use, no credit needed (CC0).{e(also)}</p>"]
        order = sorted(ps, key=lambda p: (p["style"] != "dots", abs(p["width"] - 48)))
        for p in order:
            kind = "braille dots" if p["style"] == "dots" else "plain ASCII characters"
            body.append(block(p["id"], art.load(p), f'{p["width"]} × {p["height"]}, {kind} · <a href="{RAW}art/{p["file"]}">raw text</a>'))
        best = min(dots, key=lambda p: abs(p["width"] - 48))
        body.append(f'<h2>Get it from a script or an AI agent</h2><pre><code>curl -s {RAW}art/{best["file"]}</code></pre><p>Plain UTF-8 text, {best["width"]} characters wide. Keep it in a code block and do not trim the lines. <a href="../../ai-agents/">Install the skill</a> to have an agent do this for you.</p>')
        mine = set(ps[0]["tags"])
        near = sorted((o for o in subjects if o != s), key=lambda o: (-len(mine & set(subjects[o][0]["tags"])), o))[:6]
        body.append(f'<h2>As a README banner</h2><pre><code>python3 ascii.py svg "Your Project" --art {e(json.dumps(s) if " " in s else s)} --out assets/banner</code></pre>'
                    f'<p>Writes a dark and a light picture. <a href="../../readme/">How it works</a>.</p><h2>Where it comes from</h2>'
                    + "".join(f'<p class="soft">Made from {e(c)} <a href="{e(n, quote=True)}">Source</a></p>' for c, n in dict.fromkeys((p["credit"], p["note"]) for p in ps))
                    + "<h2>More like this</h2><p>" + ", ".join(f'<a href="../{o.replace(" ", "-")}/">{e(o)}</a>' for o in near) + "</p>")
        W(f"art/{slug}/index.html", page(f"art/{slug}/", f"{name} ASCII art: copy and paste, {len(ps)} sizes",
                                          f"{name} ASCII art to copy and paste, {', '.join(str(p['width']) for p in dots)} characters wide. Free (CC0). Also as a GitHub README banner.", "\n".join(body), "../../"))
        urls.append(f"art/{slug}/")
    cli = lambda *a: art.run(art.parser().parse_args(a))[0]
    W("site.css", CSS.strip() + "\n")
    W("site.js", JS + "\n")
    demo = [("Emberline", "dragon", "a build tool that breathes fire", "fire"), ("nightowl", "owl", "logs for people who work late", "dusk")]
    shots = ""
    for i, (n, a, t, c) in enumerate(demo):
        try:
            pic = art.load(art.choose(a, None, "dots"))
        except art.Oops:
            continue
        for dark in (True, False):
            W(f"demo-{i}-{'dark' if dark else 'light'}.svg", art.svg(n, pic, t, c, dark))
        shots += f'<p><img src="demo-{i}-dark.svg" width="1200" height="360" alt="Example banner: {n}, {t}"></p>'
    install = ("<h2>For your AI agent</h2><p>One skill, no packages, works offline. After that, just ask: “make a banner for my repo”, “ASCII art of a wolf”, “a splash screen for my CLI”.</p>"
               "<pre><code>npx skills add Dukotah/ascii-art-toolbox\n\n# Claude Code\n/plugin marketplace add Dukotah/ascii-art-toolbox\n/plugin install ascii-art@ascii-art-toolbox</code></pre>")
    more = ("<h2>By theme</h2><p>" + " · ".join(f'<a href="{x[0]}/">{x[2].replace(" ASCII art", "")}</a>' for x in SETS)
            + ' · <a href="mascots/">Python, Rust, Linux, Docker</a></p><h2>How to</h2><p><a href="readme/">Banner for a GitHub README</a> · <a href="text-banner/">Big text letters</a> · '
            '<a href="image-to-ascii/">Image to ASCII</a> · <a href="terminal/">Splash screens and spinners</a> · <a href="text-tools/">Boxes and diagrams</a> · <a href="ai-agents/">AI agents</a></p>')
    W("index.html", page("", "ASCII art library and README banner generator, for people and AI agents",
        f"Copy and paste ASCII art of {len(subjects)} subjects, big text banners, GitHub README banners, boxes, tables, diagrams and spinners. Free, offline, made for people and AI agents.",
        f"<h1>ASCII art to copy, paste or give your AI agent</h1><p>{len(subjects)} subjects drawn from old engravings, paintings and space photographs. Banners for your README. Boxes, tables and arrows that line up. Free for any use, for people and for their AI agents.</p>"
        f"{shots}{install}{more}<h2>The library</h2><input id=\"q\" type=\"search\" placeholder=\"Search {len(subjects)} subjects\" aria-label=\"Search subjects\"><div class=\"grid\">{''.join(cards)}</div>", ""))
    link = lambda t: t.replace("](references/", "](../")
    guide = lambda n: link((ROOT / f"skills/ascii-art/references/{n}.md").read_text(encoding="utf-8"))
    readme = md(guide("readme"), "../")
    banners = "".join(f"<h3>{s}</h3><p class='soft'>{e(art.STYLES[s][3])}</p>" + block("b-" + s, art.banner("My Tool", s, 90)[0]) for s in art.STYLES)
    W("readme/index.html", page("readme/", "ASCII art for a GitHub README: banners that work in light and dark",
        "How to put an ASCII art banner in a GitHub README: a picture banner that follows light and dark mode, text styles to copy, sizes that fit.",
        readme + (shots.replace('src="', 'src="../') and "<h2>Examples</h2>" + shots.replace('src="', 'src="../')) + "<h2>Text styles</h2>" + banners, "../"))
    spins = "<h2>Spinners</h2><table><tr><th>Name</th><th>Speed</th><th>Frames</th></tr>" + "".join(
        f"<tr><td>{n}</td><td>{ms} ms</td><td><code>{e('  '.join(f))}</code></td></tr>" for n, (ms, f) in art.SPINNERS.items()) + "</table>"
    W("terminal/index.html", page("terminal/", "ASCII art and spinners for terminal and CLI apps",
        "Splash screens, title banners and loading spinners for command line programs, with the traps: Windows, colours, pipes, escaping.", md(guide("terminal"), "../") + spins, "../"))
    ex = [("Boxes and arrows", ["flow", "Browser -> API -> Postgres | Redis | Queue -> Worker"]), ("A box", ["box", "Back up first.\nThis cannot be undone.", "--title", "Careful"]),
          ("A table", ["table", "name,stars,language\nalpha,4200,Rust\nbeta,87,Go"]), ("A file tree", ["tree", "my-app\n  src\n    main.py\n    util.py\n  tests\n  README.md"]),
          ("A bar chart", ["bars", "python 42\ngo 17\nrust 9.5"]), ("Dividers", ["divider", "Usage", "--style", "fade"])]
    tools = "<h1>Text diagrams, boxes, tables and trees that line up</h1><p>Copy one of these, or let the script draw yours: counting spaces by hand is what makes text diagrams crooked.</p>"
    for i, (t, a) in enumerate(ex):
        shown = " ".join([a[0], *(x if re.fullmatch(r"[\w-]+", x) else json.dumps(x, ensure_ascii=False) for x in a[1:])])
        tools += f"<h2>{t}</h2>" + block(f"t{i}", cli(*a).split("\n"), f"<code>ascii.py {e(shown)}</code>")
    W("text-tools/index.html", page("text-tools/", "ASCII diagrams, boxes, tables, file trees and dividers",
        "Make ASCII boxes, flow diagrams, tables, file trees, bar charts and dividers that line up. Copy an example or generate your own.", tools, "../"))
    W("broken/index.html", page("broken/", "Why does my ASCII art look broken? Causes and cures",
        "ASCII art slanted, shifted or full of squares? The usual causes in GitHub, Discord, Slack, terminals and Windows, and how to fix each.", md(guide("broken"), "../"), "../"))
    urls += ["readme/", "terminal/", "text-tools/", "broken/"]
    grid = lambda names: '<div class="grid">' + "".join(c.replace('href="art/', 'href="../art/') for s, c in zip(sorted(subjects), cards) if s in names) + "</div>"
    for slug, title, head, line, tags in SETS:
        names = [s for s in sorted(subjects) if tags & set(subjects[s][0]["tags"])]
        W(f"{slug}/index.html", page(f"{slug}/", title, f"{line} {len(names)} subjects in several sizes, free to copy (CC0).",
                                     f"<h1>{head}</h1><p>{line} {len(names)} subjects, each in several sizes. Free for any use (CC0).</p>" + grid(names), "../"))
        urls.append(f"{slug}/")
    rows = "".join(f'<h2>{t}: {a}</h2>' + block(f"m{i}", art.load(art.choose(a, 50, "dots")), f'<a href="../art/{a}/">all sizes</a>') for i, (t, a) in enumerate(TOOLS))
    W("mascots/index.html", page("mascots/", "ASCII art for Python, Rust, Linux, Docker and other projects",
        "Animal ASCII art that fits developer tools: a snake for Python, a crab for Rust, a penguin for Linux, a whale for Docker, an elephant for PostgreSQL.",
        "<h1>ASCII art for developer projects</h1><p>The animals people connect with well-known tools, for a README or a startup screen. They are drawn from old prints. They are not the official logos.</p>" + rows, "../"))
    urls.append("mascots/")
    for n, title, about in (("ai-agents", "ASCII art skill for Claude Code, Codex, Cursor, Gemini and other AI agents", "How to give an AI agent good ASCII art: an agent skill, a Claude Code plugin, an MCP server, or plain files to fetch."),
                            ("image-to-ascii", "Image to ASCII art: turn a picture or logo into text or braille dots", "Convert a PNG, JPG or logo into ASCII letters or braille dots from the command line, and what makes a picture work."),
                            ("text-banner", "ASCII text banner generator: big letters from words", "Turn a name into big ASCII letters for a README, script or CLI. Seven styles, fitted to a width, plain ASCII or blocks.")):
        text = md((ROOT / f"tools/pages/{n}.md").read_text(encoding="utf-8"), "../")
        W(f"{n}/index.html", page(f"{n}/", title, about, text + (banners if n == "text-banner" else ""), "../"))
        urls.append(f"{n}/")
    W("index.json", (art.ART / "index.json").read_text(encoding="utf-8"))
    names = ", ".join(f"[{s}]({URL}art/{s.replace(' ', '-')}/)" for s in sorted(subjects))
    W("llms.txt", f"""# ASCII Art Toolbox

> {len(pieces)} finished pieces of ASCII and braille-dot art of {len(subjects)} subjects, plus one Python file (no packages, no network) that makes text banners, README banners, boxes, tables, trees, flow diagrams, bar charts, spinners, and checks art for mistakes. Art is CC0, code is MIT.

Useful when someone wants ASCII art of something, a banner for a GitHub README, a title or splash screen for a terminal app, or a text diagram that lines up. Not useful for photographs, vector logos or Mermaid diagrams.

- To take one piece without installing: read [index.json]({URL}index.json) (fields: subject, also, style, width, height, plain, ink, file, credit), then fetch `{RAW}art/` + `file`. Keep it exactly as it is, inside a code block.
- To make banners and diagrams: get [ascii.py]({RAW}scripts/ascii.py) and run `python3 ascii.py --help`. `find` and `show` need the `art` folder beside it, so clone the repo for those: {REPO}

## Guides
- [README banners]({URL}readme/): light and dark, sizes, what GitHub does to text art
- [Terminal apps]({URL}terminal/): splash screens, spinners, Windows
- [Text tools]({URL}text-tools/): boxes, arrows, tables, trees, charts
- [Broken art]({URL}broken/): causes and cures
- [Big text letters]({URL}text-banner/): seven styles
- [Image to ASCII]({URL}image-to-ascii/): pictures and logos to letters or dots
- [Art for developer projects]({URL}mascots/): snake for Python, crab for Rust, penguin for Linux, whale for Docker
- [Installing for AI agents]({URL}ai-agents/): skill, Claude Code plugin, MCP server

## Themes
{chr(10).join(f"- [{x[2]}]({URL}{x[0]}/): {x[3]}" for x in SETS)}

## Subjects
{names}
""")
    W("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
      + "".join(f"<url><loc>{URL}{u}</loc></url>" for u in urls) + "</urlset>\n")
    W("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n")
    W(".nojekyll", "")
    return len(urls)


if __name__ == "__main__":
    docs = ROOT / "docs"
    if (docs / "art").exists():
        shutil.rmtree(docs / "art")
    print(build(docs), "pages")
    (ROOT / "README.md").write_bytes(readme_subjects((ROOT / "README.md").read_text(encoding="utf-8")).encode("utf-8"))
