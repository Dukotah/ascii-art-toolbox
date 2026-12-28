import ast
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/ascii-art"
SCRIPT = SKILL / "scripts/ascii.py"
sys.path[:0] = [str(SCRIPT.parent), str(ROOT)]
import ascii as art  # noqa: E402
import mcp_server  # noqa: E402

PIECES = art.library()


def cli(*args, stdin="", code=0):
    r = subprocess.run([sys.executable, str(SCRIPT), *args], input=stdin, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == code, r.stderr
    assert "Traceback" not in r.stderr
    return r.stdout.rstrip("\n")


def even(lines):
    return len({art.width(ln) for ln in lines}) == 1


# the library

def test_index_matches_files():
    files = {p.relative_to(art.ART).as_posix() for p in art.ART.rglob("*.txt")}
    assert files == {p["file"] for p in PIECES}
    assert len({p["id"] for p in PIECES}) == len(PIECES)


@pytest.mark.parametrize("p", PIECES, ids=lambda p: p["id"])
def test_piece(p):
    lines = art.load(p)
    assert max(map(art.width, lines)) == p["width"] and len(lines) == p["height"]
    assert p["width"] <= 100 and p["height"] <= 55
    assert lines[0].strip(" \u2800") and lines[-1].strip(" \u2800")
    assert p["plain"] == all(ord(c) < 128 for ln in lines for c in ln)
    if p["style"] == "dots":
        assert all(0x2800 <= ord(c) < 0x2900 for ln in lines for c in ln)
    assert "Public domain" in p["credit"] or "CC0" in p["credit"]
    assert p["note"].startswith("https://")


def test_every_subject_is_found_by_its_own_name():
    for p in PIECES:
        assert art.find(p["subject"])[0]["subject"] == p["subject"], p["subject"]
        assert art.find(p["subject"] + ("es" if p["subject"].endswith(("s", "x", "sh", "ch")) else "s"))[0]["subject"] == p["subject"]


def test_find_does_not_guess():
    assert art.find("tax return") == []
    assert art.find("cat") and {p["subject"] for p in art.find("cat")[:4]} == {"cat"}
    cli("find", "zzzz", code=2)
    cli("show", "zzzz", code=2)


def test_show_respects_width():
    s = PIECES[0]["subject"]
    assert max(map(len, cli("show", s, "--width", "40").split("\n"))) <= 40


# lettering

@pytest.mark.parametrize("style", list(art.STYLES))
def test_banner_fits_and_says_what_it_is(style):
    lines, used = art.banner("Tool 27", style, 200)
    assert used == style
    assert (style in ("hash", "small")) == all(ord(c) < 128 for ln in lines for c in ln)
    for text in ("a", "The quick brown fox jumps", "v1.2-beta_3"):
        assert max(map(len, art.banner(text, style, 80)[0])) <= 80


def test_alphabets_are_complete_and_even():
    for font, chars in ((art.F5, "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,!?-_+=/\\:;'\"()[]<>#@&*%$"), (art.F7, "abcdefghijklmnopqrstuvwxyz")):
        assert set(chars) <= set(font)
        shapes = {}
        for c, rows in font.items():
            assert len({len(r) for r in rows}) == 1 and set("".join(rows)) <= {"#", "."}, c
            assert shapes.setdefault(tuple(rows), c) == c, f"{c} looks like {shapes[tuple(rows)]}"


def test_banner_refuses_kindly():
    cli("banner", "漢字", code=2)
    cli("banner", "  ", code=2)
    cli("banner", "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz", "--width", "40", code=2)
    assert art.banner("Ünï")[0] == art.banner("Uni")[0]


# README banner

@pytest.mark.parametrize("dark", [True, False])
@pytest.mark.parametrize("name", ["x", "glyphflight", "My Long Project Name", "a-very-long-package-name"])
@pytest.mark.parametrize("pic", [None, "dots"])
def test_svg_is_valid_and_inside_the_frame(name, dark, pic):
    lines = art.load(next(p for p in PIECES if p["style"] == "dots" and p["width"] > 40)) if pic else None
    s = art.svg(name, lines, "a <tag> & \"quotes\"", "fire", dark)
    root = ET.fromstring(s)
    assert root.get("viewBox") == "0 0 1200 360" and "<script" not in s and "http" not in s.replace("http://www.w3.org/2000/svg", "")
    for d in re.findall(r' d="([^"]+)"', s):
        x = 0
        for a, b, c in re.findall(r"M([\d.]+) ([\d.]+)|m([\d.]+) 0", d):
            x = float(a) if a else x + float(c)
            assert 0 < x < 1200 and (not b or 0 < float(b) < 360)


def test_svg_command_writes_both(tmp_path):
    out = cli("svg", "Tool", "--art", PIECES[0]["subject"], "--out", str(tmp_path / "sub/b"))
    assert (tmp_path / "sub/b-dark.svg").exists() and (tmp_path / "sub/b-light.svg").exists() and "<picture>" in out
    cli("svg", "Tool", "--color", "nope", "--out", str(tmp_path / "c"), code=2)


# furniture

@pytest.mark.parametrize("style", list(art.BOXES))
def test_boxes_and_tables_line_up(style):
    assert even(art.box("one\na much longer line 日本", style, "Title"))
    assert even(art.box("x", style, "a title longer than the text"))
    assert even(art.table("name,n\nab,1\n日本語,20", style))
    assert even(art.table("| a | b |\n|---|---|\n| 1 | " + "word " * 60 + "|", style, 60))
    if style != "double":
        assert not [p for p in art.check(art.box("hi\nthere you", style)) if p[1] == "crooked"]


def test_flow():
    assert even(art.flow("A -> B -> C"))
    out = art.flow("Browser -> API -> Postgres | Redis | Queue -> Worker")
    assert max(map(len, out)) <= 80 and "┼" in "".join(out)
    assert all(ord(c) < 128 for ln in art.flow("a -> b | c", "ascii") for c in ln)
    for n in range(1, 5):                           # every arrow touches a box above and below
        out = art.flow("top -> " + " | ".join("abcd"[:n]) + " -> end", down=True)
        for i, ln in enumerate(out):
            for x, c in enumerate(ln):
                if c == "▼":
                    assert out[i + 1][x] == "─" and out[i - 1][x] in "│┬┼┐┌", "\n".join(out)
    cli("flow", "->", code=2)


def test_tree(tmp_path):
    assert art.tree("a\n  b\n    c\n  d") == ["a", "├── b", "│   └── c", "└── d"]
    (tmp_path / "x").mkdir()
    (tmp_path / "x/y.txt").write_text("")
    assert cli("tree", str(tmp_path)).split("\n")[1:] == ["└── x/", "    └── y.txt"]


def test_bars_dividers_spinners():
    assert even(art.bars("python 42\ngo 17\nrust 9.5"))
    for s in art.DIVIDERS:
        for w in range(8, 40):
            assert art.width(art.divider(s, "", w)) in (w, w - 1)
            assert art.width(art.divider(s, "Ab", w)) in (w, w - 1)
    for name, (ms, frames) in art.SPINNERS.items():
        assert even(list(frames)), name
        assert json.loads(cli("spinner", name))["interval_ms"] == ms


# check and fix

def test_check_finds_and_fix_mends():
    bad = "┌─ Title ─┐\n│ hello world this is long │\n├───┤\n│ x\n└──┘"
    assert "crooked" in {k for _, k, _ in art.check(bad.split("\n"))}
    good = art.fix(bad.split("\n"))
    assert even(good) and not art.check(good)
    assert art.fix(good) == good
    assert {k for _, k, _ in art.check(["a\tb", "ok 🚀 go", "x" * 90, "⠿⠀ ⠿"])} == {"tab", "emoji", "wide", "blank"}


@pytest.mark.parametrize("text", ["plain words", "| a | b |\n|---|---|\n| 1 | 2 |", "+--+  +--+\n|a |  |b |\n+--+  +--+", ""])
def test_fix_leaves_other_things_alone(text):
    assert art.fix(text.split("\n")) == text.split("\n")


def test_furniture_and_library_pass_our_own_check():
    for lines in (art.box("a\nbb"), art.table("a,b\n1,2"), art.flow("a -> b | c"), art.banner("Hi")[0]):
        assert not art.check(lines)
    for p in PIECES:
        assert not [c for c in art.check(art.load(p), 100)], p["id"]


# source code

NASTY = ["/\\_/\\ `x` \"q\" 'q' ${a} %s", "\\", "( o.o ) ?? */", "# not a comment", "⠿⠀⠿"]


def test_wrap_python_js_bash_round_trip(tmp_path):
    text = "\n".join(NASTY)
    assert ast.literal_eval(art.as_code(NASTY, "python").split("join(")[1][:-1]) == NASTY
    f = tmp_path / "a.sh"
    f.write_text(art.as_code(NASTY, "bash") + "\n", encoding="utf-8")
    if sys.platform != "win32":
        assert subprocess.run(["bash", str(f)], capture_output=True, encoding="utf-8").stdout.rstrip("\n") == text
    assert json.loads("[" + re.search(r"\[\n(.*),\n\]", art.as_code(NASTY, "js"), re.S)[1] + "]") == NASTY
    for lang in ("go", "rust", "c"):
        assert text.count("\\") * 2 <= art.as_code(NASTY, lang).count("\\")
    assert art.as_code(["```"], "markdown").startswith("````text")
    assert "&lt;" in art.as_code(["<"], "html")


# pictures

def test_convert(tmp_path):
    Image = pytest.importorskip("PIL.Image")
    from PIL import ImageDraw
    im = Image.new("RGB", (300, 200))
    ImageDraw.Draw(im).ellipse((80, 30, 220, 170), fill="white")
    im.save(tmp_path / "a.png")
    dots = art.convert(tmp_path / "a.png", 40)
    assert max(map(len, dots)) <= 40 and "⣿" in "".join(dots)
    assert "@" in "".join(art.convert(tmp_path / "a.png", 40, "letters"))
    logo = Image.new("RGBA", (200, 200), (0, 0, 0, 0))      # one dark colour on nothing must not vanish
    ImageDraw.Draw(logo).rectangle((50, 50, 150, 150), fill=(10, 10, 30, 255))
    logo.save(tmp_path / "b.png")
    assert "⣿" in "".join(art.convert(tmp_path / "b.png", 30))
    (tmp_path / "c.png").write_text("no")
    cli("convert", str(tmp_path / "c.png"), code=2)


# the skill and the server

def test_skill_file():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    front = text.split("---")[1]
    assert re.search(r"^name: ascii-art$", front, re.M)
    about = re.search(r"^description: (.+)$", front, re.M)[1]
    assert 100 < len(about) <= 1024 and ": " not in about
    for cmd in re.findall(r"`(?:python3 SCRIPT )?(find|show|svg|banner|flow|box|table|tree|bars|divider|spinner|convert|wrap|check)\b", text):
        cli(cmd, "--help")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        assert (SKILL / link).exists(), link


def test_versions_agree():
    for f in (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json"):
        assert json.loads((ROOT / f).read_text())["version"] == art.VERSION


def test_mcp():
    ask = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
           {"jsonrpc": "2.0", "method": "notifications/initialized"},
           {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
           {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "ascii_banner", "arguments": {"text": "Hi"}}},
           {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "get_ascii_art", "arguments": {"name": "zzz"}}},
           {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "ascii_banner", "arguments": {}}}]
    r = subprocess.run([sys.executable, str(ROOT / "mcp_server.py")], input="\n".join(map(json.dumps, ask)) + "\nrubbish\n",
                       capture_output=True, text=True, encoding="utf-8")
    out = [json.loads(ln) for ln in r.stdout.splitlines()]
    assert [m["id"] for m in out] == [1, 2, 3, 4, 5, None] and not r.stderr
    assert len(out[1]["result"]["tools"]) == len(mcp_server.TOOLS)
    assert "█" in out[2]["result"]["content"][0]["text"]
    assert out[3]["result"]["isError"] and out[4]["result"]["isError"]
    for kind, text in dict(box="a", table="a,b\n1,2", tree="a\n b", flow="a -> b", bars="a 1", divider="x").items():
        assert mcp_server.call("ascii_layout", {"kind": kind, "text": text})
    assert mcp_server.call("readme_banner_svg", {"text": "x"}).startswith("<svg")
    assert mcp_server.call("find_ascii_art", {}) and mcp_server.call("check_ascii", {"text": "a"}) == "looks right"


# the web site

def test_site_is_fresh(tmp_path):
    sys.path.insert(0, str(ROOT / "tools"))
    import site_pages
    site_pages.build(tmp_path)
    made = {p.relative_to(tmp_path).as_posix(): p.read_text(encoding="utf-8") for p in tmp_path.rglob("*") if p.is_file()}
    have = {p.relative_to(ROOT / "docs").as_posix(): p for p in (ROOT / "docs").rglob("*") if p.is_file() and p.suffix != ".png"}
    assert set(made) == set(have)
    stale = [n for n in made if made[n] != have[n].read_text(encoding="utf-8")]
    assert not stale, "run python tools/site_pages.py"
    for n, text in made.items():
        if n.endswith(".html"):
            for link in re.findall(r'(?:href|src)="([^"#:]+)"', text):
                to = (tmp_path / n).parent / link
                assert to.exists(), f"{n} -> {link}"


def test_readme_counts_are_true():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"{len(PIECES)} finished pieces of {len({p['subject'] for p in PIECES})} subjects" in text
    assert f"{sum(p['plain'] for p in PIECES)} pictures also come" in text


def test_readme_lists_every_subject():
    sys.path.insert(0, str(ROOT / "tools"))
    import site_pages
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert site_pages.readme_subjects(text) == text and f"]({site_pages.URL}art/{PIECES[0]['subject']}/)" in text
    for link in set(re.findall(re.escape(site_pages.URL) + r"([^)\s]*)", text)):
        assert (ROOT / "docs" / link).exists(), link
