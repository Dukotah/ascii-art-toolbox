#!/usr/bin/env python3
"""ASCII art toolbox. One file, Python 3.8+, nothing to install, never goes online.

  ascii.py find dragon                  look in the library
  ascii.py show dragon --width 60       print a finished piece
  ascii.py banner "My App"              big lettering
  ascii.py svg "My App" --art dragon    a picture banner for a README, light and dark
  ascii.py box | table | tree | flow | bars | divider     text furniture that lines up
  ascii.py spinner                      loading animations
  ascii.py convert photo.jpg            your own picture (needs Pillow)
  ascii.py check FILE                   finds what will look broken, --fix mends crooked boxes
  ascii.py wrap FILE --lang python      art as safe source code
"""
import argparse
import csv
import io
import json
import re
import sys
import unicodedata
from html import escape
from pathlib import Path

VERSION = "0.1.0"
ART = Path(__file__).resolve().parent.parent / "art"
BLANK = "\u2800"          # the empty braille cell: as wide as the drawn ones in every font


class Oops(Exception):
    """A mistake to tell the user about, without a traceback."""


# ---------------------------------------------------------------- widths

def char_width(c):
    if unicodedata.combining(c) or c in "\u200b\u200d\ufe0e\ufe0f":
        return 0
    return 2 if unicodedata.east_asian_width(c) in "WF" else 1


def width(s):
    return sum(map(char_width, s))


def pad(s, n, align="left"):
    gap = max(0, n - width(s))
    if align == "right":
        return " " * gap + s
    if align == "center":
        return " " * (gap // 2) + s + " " * (gap - gap // 2)
    return s + " " * gap


def wrap_text(s, n):
    """Words onto lines of at most n columns. Lines that fit keep their spacing."""
    out = []
    for line in s.expandtabs(4).split("\n"):
        if width(line) <= n:
            out.append(line.rstrip())
            continue
        now = ""
        for word in line.split():
            while width(word) > n:
                if now:
                    out.append(now)
                    now = ""
                k = 1
                while width(word[:k + 1]) <= n and k < len(word):
                    k += 1
                out.append(word[:k])
                word = word[k:]
            if now and width(now) + 1 + width(word) > n:
                out.append(now)
                now = word
            else:
                now = (now + " " + word) if now else word
        out.append(now)
    return out


# ---------------------------------------------------------------- lettering
# Two alphabets of our own, five and seven pixels tall. Every banner style is drawn from them.

_F5 = """
A .###. #...# ##### #...# #...#
B ####. #...# ####. #...# ####.
C .#### #.... #.... #.... .####
D ####. #...# #...# #...# ####.
E ##### #.... ####. #.... #####
F ##### #.... ####. #.... #....
G .#### #.... #..## #...# .####
H #...# #...# ##### #...# #...#
I ### .#. .#. .#. ###
J ..### ...#. ...#. #..#. .##..
K #...# #..#. ###.. #..#. #...#
L #.... #.... #.... #.... #####
M #...# ##.## #.#.# #...# #...#
N #...# ##..# #.#.# #..## #...#
O .###. #...# #...# #...# .###.
P ####. #...# ####. #.... #....
Q .###. #...# #.#.# #..#. .##.#
R ####. #...# ####. #..#. #...#
S .#### #.... .###. ....# ####.
T ##### ..#.. ..#.. ..#.. ..#..
U #...# #...# #...# #...# .###.
V #...# #...# #...# .#.#. ..#..
W #...# #...# #.#.# ##.## #...#
X #...# .#.#. ..#.. .#.#. #...#
Y #...# .#.#. ..#.. ..#.. ..#..
Z ##### ...#. ..#.. .#... #####
0 .###. #..## #.#.# ##..# .###.
1 .#. ##. .#. .#. ###
2 ####. ....# .###. #.... #####
3 ####. ....# .###. ....# ####.
4 #...# #...# ##### ....# ....#
5 ##### #.... ####. ....# ####.
6 .###. #.... ####. #...# .###.
7 ##### ....# ...#. ..#.. ..#..
8 .###. #...# .###. #...# .###.
9 .###. #...# .#### ....# .###.
. . . . . #
, .. .. .. .# #.
! # # # . #
? ###. ...# .##. .... .#..
- ... ... ### ... ...
_ .... .... .... .... ####
+ ... .#. ### .#. ...
= ... ### ... ### ...
/ ....# ...#. ..#.. .#... #....
\\ #.... .#... ..#.. ...#. ....#
: . # . # .
; .. .# .. .# #.
' # # . . .
" #.# #.# ... ... ...
( .# #. #. #. .#
) #. .# .# .# #.
[ ## #. #. #. ##
] ## .# .# .# ##
< ..# .#. #.. .#. ..#
> #.. .#. ..# .#. #..
# .#.#. ##### .#.#. ##### .#.#.
@ .###. #.### #.#.# #.### .##..
& .##.. #..#. .##.# #..#. .##.#
* #.#.# .###. ##### .###. #.#.#
% #...# ...#. ..#.. .#... #...#
$ .#### #.#.. .###. ..#.# ####.
"""
_F7 = """
A .###. #...# #...# ##### #...# #...# #...#
B ####. #...# #...# ####. #...# #...# ####.
C .###. #...# #.... #.... #.... #...# .###.
D ####. #...# #...# #...# #...# #...# ####.
E ##### #.... #.... ####. #.... #.... #####
F ##### #.... #.... ####. #.... #.... #....
G .###. #...# #.... #.### #...# #...# .####
H #...# #...# #...# ##### #...# #...# #...#
I ### .#. .#. .#. .#. .#. ###
J ..### ...#. ...#. ...#. ...#. #..#. .##..
K #...# #..#. #.#.. ##... #.#.. #..#. #...#
L #.... #.... #.... #.... #.... #.... #####
M #...# ##.## #.#.# #.#.# #...# #...# #...#
N #...# #...# ##..# #.#.# #..## #...# #...#
O .###. #...# #...# #...# #...# #...# .###.
P ####. #...# #...# ####. #.... #.... #....
Q .###. #...# #...# #...# #.#.# #..#. .##.#
R ####. #...# #...# ####. #.#.. #..#. #...#
S .#### #.... #.... .###. ....# ....# ####.
T ##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..
U #...# #...# #...# #...# #...# #...# .###.
V #...# #...# #...# #...# #...# .#.#. ..#..
W #...# #...# #...# #.#.# #.#.# #.#.# .#.#.
X #...# #...# .#.#. ..#.. .#.#. #...# #...#
Y #...# #...# .#.#. ..#.. ..#.. ..#.. ..#..
Z ##### ....# ...#. ..#.. .#... #.... #####
a ..... ..... .###. ....# .#### #...# .####
b #.... #.... ####. #...# #...# #...# ####.
c .... .... .### #... #... #... .###
d ....# ....# .#### #...# #...# #...# .####
e ..... ..... .###. #...# ##### #.... .###.
f ..## .#.. #### .#.. .#.. .#.. .#..
g ..... ..... .#### #...# #...# #...# .#### ....# .###.
h #.... #.... ####. #...# #...# #...# #...#
i # . # # # # #
j ..# ... ..# ..# ..# ..# ..# #.# .#.
k #... #... #..# #.#. ##.. #.#. #..#
l #. #. #. #. #. #. .#
m ..... ..... ##.#. #.#.# #.#.# #.#.# #.#.#
n ..... ..... ####. #...# #...# #...# #...#
o ..... ..... .###. #...# #...# #...# .###.
p ..... ..... ####. #...# #...# #...# ####. #.... #....
q ..... ..... .#### #...# #...# #...# .#### ....# ....#
r .... .... #.## ##.. #... #... #...
s ..... ..... .#### #.... .###. ....# ####.
t .#.. .#.. #### .#.. .#.. .#.. ..##
u ..... ..... #...# #...# #...# #...# .####
v ..... ..... #...# #...# #...# .#.#. ..#..
w ..... ..... #...# #.#.# #.#.# #.#.# .#.#.
x ..... ..... #...# .#.#. ..#.. .#.#. #...#
y ..... ..... #...# #...# #...# #...# .#### ....# .###.
z ..... ..... ##### ...#. ..#.. .#... #####
0 .###. #...# #..## #.#.# ##..# #...# .###.
1 .#. ##. .#. .#. .#. .#. ###
2 .###. #...# ....# ...#. ..#.. .#... #####
3 .###. #...# ....# ..##. ....# #...# .###.
4 ...#. ..##. .#.#. #..#. ##### ...#. ...#.
5 ##### #.... ####. ....# ....# #...# .###.
6 .###. #.... #.... ####. #...# #...# .###.
7 ##### ....# ...#. ..#.. .#... .#... .#...
8 .###. #...# #...# .###. #...# #...# .###.
9 .###. #...# #...# .#### ....# ....# .###.
. . . . . . . #
, .. .. .. .. .. .# .# #.
! # # # # # . #
? .###. #...# ....# ...#. ..#.. ..... ..#..
- ... ... ... ### ... ... ...
_ .... .... .... .... .... .... ####
+ ..... ..#.. ..#.. ##### ..#.. ..#.. .....
= .... .... #### .... #### .... ....
/ ....# ....# ...#. ..#.. .#... #.... #....
\\ #.... #.... .#... ..#.. ...#. ....# ....#
: . . # . . # .
; .. .. .# .. .. .# .# #.
' # # . . . . .
" #.# #.# ... ... ... ... ...
( .# #. #. #. #. #. .#
) #. .# .# .# .# .# #.
[ ## #. #. #. #. #. ##
] ## .# .# .# .# .# ##
< ...# ..#. .#.. #... .#.. ..#. ...#
> #... .#.. ..#. ...# ..#. .#.. #...
# .#.#. .#.#. ##### .#.#. ##### .#.#. .#.#.
@ .###. #...# #.### #.#.# #.### #.... .###.
& .##.. #..#. #.#.. .#... #.#.# #..#. .##.#
* ..... #.#.# .###. ##### .###. #.#.# .....
% ##..# ##..# ...#. ..#.. .#... #..## #..##
$ ..#.. .#### #.#.. .###. ..#.# ####. ..#..
"""


def _font(src):
    out = {}
    for line in src.strip().split("\n"):
        key, *rows = line.split(" ")
        out["\\" if key == "\\" else key] = rows
    return out


F5, F7 = _font(_F5), _font(_F7)


def pixels(text, tall=False, gap=1, double=False):
    """The words as rows of booleans. double: every pixel two columns wide, as characters are narrow."""
    font, rows = (F7, 9) if tall else (F5, 5)
    text = "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))
    grid = [[] for _ in range(rows)]
    unknown = []
    for ch in text:
        if ch == " ":
            glyph = ["..."] * rows
        else:
            glyph = font.get(ch) or font.get(ch.upper())
            if glyph is None:
                unknown.append(ch)
                continue
        w = len(glyph[0])
        for r in range(rows):
            line = glyph[r] if r < len(glyph) else "." * w
            grid[r] += [c == "#" for c in line for _ in range(2 if double else 1)] + [False] * gap
    if unknown:
        raise Oops("no lettering for: " + " ".join(sorted(set(unknown))) + "  (letters, digits and common signs only)")
    if gap and grid[0]:
        grid = [r[:-gap] for r in grid]
    while len(grid) > 1 and not any(grid[-1]):
        grid.pop()
    return grid


def _at(g, x, y):
    return 0 <= y < len(g) and 0 <= x < len(g[y]) and g[y][x]


def style_block(g):
    return ["".join("█" if p else " " for p in row) for row in g]


def style_shadow(g):
    out = []
    for y in range(len(g) + 1):
        s = ""
        for x in range(len(g[0]) + 1):
            if _at(g, x, y):
                s += "█"
                continue
            left, up, corner = _at(g, x - 1, y), _at(g, x, y - 1), _at(g, x - 1, y - 1)
            s += ("╔" if up else "║" if corner else "╗") if left else ("═" if corner else "╚") if up else "╝" if corner else " "
        out.append(s)
    return out


def style_half(g):
    return ["".join(" ▀▄█"[_at(g, x, y) + 2 * _at(g, x, y + 1)] for x in range(len(g[0]))) for y in range(0, len(g), 2)]


def style_hash(g):
    return ["".join("#" if p else " " for p in row) for row in g]


def style_shade(g):
    out = []
    for y in range(len(g) + 1):
        out.append("".join("█" if _at(g, x, y) else "░" if _at(g, x - 1, y - 1) or _at(g, x - 2, y - 1) else " "
                           for x in range(len(g[0]) + 2)))
    return out


DOT = ((0, 0, 1), (1, 0, 2), (2, 0, 4), (0, 1, 8), (1, 1, 16), (2, 1, 32), (3, 0, 64), (3, 1, 128))


def style_dots(g, scale=2):
    big = [[p for p in row for _ in range(scale)] for row in g for _ in range(scale)]
    return ["".join(chr(0x2800 + sum(k for dy, dx, k in DOT if _at(big, x + dx, y + dy)))
                    for x in range(0, len(big[0]), 2)) for y in range(0, len(big), 4)]


# name: (drawer, alphabet settings, is it plain ASCII, what it is for)
STYLES = {
    "shadow": (style_shadow, dict(double=True), False, "solid letters with a drawn edge; the classic look for a CLI title"),
    "block": (style_block, dict(double=True, gap=2), False, "plain solid blocks"),
    "shade": (style_shade, dict(double=True, gap=2), False, "blocks with a soft dotted shadow"),
    "half": (style_half, dict(), False, "half the size, three lines tall; long names fit"),
    "dots": (style_dots, dict(tall=True), False, "upper and lower case drawn in braille dots; fine and small"),
    "hash": (style_hash, dict(double=True, gap=2), True, "pure ASCII, safe absolutely everywhere"),
    "small": (style_hash, dict(), True, "pure ASCII and narrow"),
}
NARROWER = {"shadow": "half", "block": "half", "shade": "half", "hash": "small", "small": None, "half": "dots", "dots": None}


def banner(text, style="shadow", limit=80):
    """Lines of big lettering no wider than limit. Returns (lines, style really used)."""
    if not text.strip():
        raise Oops("nothing to write")
    while True:
        draw, how, _, _ = STYLES[style]
        out, now, ok = [], "", True
        words = text.split()
        for i, word in enumerate(words):
            trial = (now + " " + word) if now else word
            if max(map(len, draw(pixels(trial, **how)))) <= limit:
                now = trial
                continue
            if now:
                out.append(draw(pixels(now, **how)))
            now = word
            if max(map(len, draw(pixels(word, **how)))) > limit:
                ok = False
        out.append(draw(pixels(now, **how)))
        if ok:
            lines = [ln.rstrip() for k, part in enumerate(out) for ln in ([""] if k else []) + part]
            while lines and not lines[-1].strip():
                lines.pop()
            return lines, style
        if not NARROWER[style]:
            raise Oops(f"{text!r} does not fit in {limit} columns; use fewer letters or a larger --width")
        style = NARROWER[style]


# ---------------------------------------------------------------- the library

def library():
    try:
        return json.loads((ART / "index.json").read_text(encoding="utf-8"))["pieces"]
    except (OSError, ValueError, KeyError):
        raise Oops(f"the art library is missing or damaged: {ART / 'index.json'}")


def _stem(w):
    if w.endswith(("ss", "us")):
        return w
    for a, b in (("ies", "y"), ("ves", "f"), ("sses", "ss"), ("tuses", "tus"), ("puses", "pus"), ("xes", "x"), ("ches", "ch"), ("shes", "sh"), ("s", "")):
        if w.endswith(a) and len(w) > len(a) + 1:
            return w[:-len(a)] + b
    return w


FILLER = set("a an the of my for in on and with some ascii art text picture drawing image banner logo cool good nice small large big".split())


def find(query, max_width=None, style=None, plain=False):
    """Pieces that fit, best first. Never guesses: an unknown subject gives an empty list."""
    words = [_stem(w) for w in re.findall(r"[a-z0-9]+", query.lower()) if w not in FILLER]
    hits = []
    for p in library():
        if max_width and p["width"] > max_width or style and p["style"] != style or plain and not p["plain"]:
            continue
        subject = {_stem(w) for w in re.findall(r"[a-z0-9]+", p["subject"])}
        also = {_stem(w) for a in p["also"] for w in re.findall(r"[a-z0-9]+", a)}
        tags = {_stem(w) for w in p["tags"]}
        score = sum(6 if w in subject else 4 if w in also else 1 if w in tags else 0 for w in words)
        if words and not score:
            continue
        if words and " ".join(words) in [" ".join(map(_stem, a.split())) for a in [p["subject"], *p["also"]]]:
            score += 5
        hits.append((-score, p["subject"], p["style"] != "dots", p["width"], p))
    hits.sort(key=lambda h: h[:4])
    return [h[-1] for h in hits]


def load(piece):
    return (ART / piece["file"]).read_text(encoding="utf-8").rstrip("\n").split("\n")


def choose(name, max_width=None, style=None, plain=False):
    """One piece: exact id, or the largest that fits of the best-matching subject."""
    for p in library():
        if p["id"] == name:
            return p
    hits = find(name, max_width, style, plain)
    if not hits:
        if find(name):
            sizes = ", ".join(f"{p['id']} ({p['width']} wide)" for p in find(name)[:6])
            raise Oops(f"no {name!r} with those limits. There is: {sizes}")
        raise Oops(f"nothing in the library for {name!r}. `find` with no words lists all subjects; "
                   "`convert` makes one from a picture.")
    first = [p for p in hits if p["subject"] == hits[0]["subject"]]
    look = first[0]["style"]
    return max((p for p in first if p["style"] == look), key=lambda p: p["width"])


# ---------------------------------------------------------------- colour

PALETTES = {
    "fire": ("#ffd166", "#f3722c", "#c1121f"), "sea": ("#a8f0e6", "#3fa7d6", "#2456a6"),
    "gold": ("#fff1b8", "#e9b44c", "#a8672a"), "forest": ("#d9f99d", "#52b788", "#1f7a5c"),
    "dusk": ("#ffb199", "#e0709a", "#7b61c9"), "ice": ("#f0fbff", "#9ad4f5", "#5b8def"),
    "mono": ("#e6edf3", "#adb7c2", "#6e7a87"), "neon": ("#7cf5ff", "#8f7bff", "#ff5fc4"),
}


def rgb(h):
    if not re.fullmatch(r"#?[0-9a-fA-F]{6}", h):
        raise Oops(f"{h!r} is not a colour like #ff8800")
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def palette(spec):
    if spec in PALETTES:
        return PALETTES[spec]
    cols = tuple(c if c.startswith("#") else "#" + c for c in spec.split(",") if c)
    for c in cols:
        rgb(c)
    if not cols:
        raise Oops("no colours given")
    return cols if len(cols) > 1 else cols * 2


def mix(cols, t):
    t = min(max(t, 0), 1) * (len(cols) - 1)
    i = min(int(t), len(cols) - 2)
    a, b = rgb(cols[i]), rgb(cols[i + 1])
    return tuple(round(x + (y - x) * (t - i)) for x, y in zip(a, b))


def paint(lines, spec):
    """Colours for a terminal, top to bottom."""
    cols, n = palette(spec), max(1, len(lines) - 1)
    return ["\x1b[38;2;%d;%d;%dm%s\x1b[0m" % (*mix(cols, i / n), ln) if ln.strip() else ln for i, ln in enumerate(lines)]


# ---------------------------------------------------------------- picture banner for a README

def _dot_grid(lines):
    """Braille lines to a set of dots."""
    on = set()
    for r, ln in enumerate(lines):
        for c, ch in enumerate(ln):
            v = ord(ch) - 0x2800
            if 0 < v < 256:
                on |= {(c * 2 + dx, r * 4 + dy) for dy, dx, k in DOT if v & k}
    return on


def _path(on, step, ox, oy):
    """Dots as one path of zero-length strokes with round ends: small files, no font needed."""
    f = lambda v: ("%.1f" % v).rstrip("0").rstrip(".")
    out, last = [], None
    for x, y in sorted(on, key=lambda p: (p[1], p[0])):
        if last and last[1] == y:
            out.append("m%s 0h0" % f((x - last[0]) * step))
        else:
            out.append("M%s %sh0" % (f(ox + x * step), f(oy + y * step)))
        last = (x, y)
    return "".join(out)


def svg(text, art=None, tagline="", colors="sea", dark=True, still=False, W=1200):
    """A banner drawn in dots: the picture on the left, the name on the right."""
    cols = palette(colors)
    if not dark:                                    # on white the pale end would vanish
        cols = tuple("#%02x%02x%02x" % tuple(round(v * k) for v in rgb(c))
                     for c, k in ((c, min(1, 95 / max(1, .3 * rgb(c)[0] + .59 * rgb(c)[1] + .11 * rgb(c)[2]))) for c in cols))
    H, margin = 360, 48
    parts, x_text, art_w = [], margin, 0
    if art:
        on = _dot_grid(art)
        if not on:
            raise Oops("a banner picture must be a dots piece")
        gw, gh = max(x for x, _ in on) + 1, max(y for _, y in on) + 1
        step = min((H - 56) / gh, W * .40 / gw)
        art_w = gw * step
        parts.append((_path(on, step, margin + step / 2, (H - gh * step) / 2 + step / 2), step * .84))
        x_text = margin + art_w + 56
    room = W - margin - x_text
    words, best = text.split(), None
    if not words:
        raise Oops("nothing to write")
    for n in range(1, min(3, len(words)) + 1):      # one to three lines, whichever is largest
        rows = [" ".join(w) for w in _split(words, n)]
        grids = [pixels(r, True) for r in rows]
        gw, gh = max(len(g[0]) for g in grids), 10 * n - (1 if any(len(g) > 7 for g in grids) else 3)
        size = min(room / gw, (H - 96 - (44 if tagline else 0)) / gh, 15)
        if best is None or size > best[0] * 1.15:
            best = (size, grids, gh)
    size, grids, gh = best
    if size < 2.6:
        raise Oops("that name is too long for a banner; shorten it or leave out --art")
    tag_h = 48 if tagline else 0
    y0 = (H - gh * size - tag_h) / 2
    n = 3 if size > 9 else 2                        # nine dots to a pixel, about the texture of the picture
    fine = size / n
    on = {(x * n + i, (y + 10 * k) * n + j) for k, g in enumerate(grids) for y, row in enumerate(g)
          for x, p in enumerate(row) if p for i in range(n) for j in range(n)}
    if not art:                                     # nothing beside it: centre the name
        x_text = (W - max(len(g[0]) for g in grids) * size) / 2
    parts.append((_path(on, fine, x_text + fine / 2, y0 + fine / 2), fine * .9))
    x_end = x_text + max(len(g[0]) for g in grids) * size
    bg, soft = ("#0d1117", "#9aa7b4") if dark else ("#ffffff", "#57606a")
    title = escape(text + (": " + tagline if tagline else ""), quote=True)
    stops = "".join(f'<stop offset="{i / (len(cols) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(cols))
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">',
         f"<title>{title}</title><defs>",
         f'<linearGradient id="c" gradientUnits="userSpaceOnUse" x1="0" y1="20" x2="{(margin + art_w) * .5 if art else W * .3:.0f}" y2="{H - 20}">{stops}</linearGradient>',
         f'<linearGradient id="n" gradientUnits="userSpaceOnUse" x1="{x_text:.0f}" y1="{y0:.0f}" x2="{x_end + (x_end - x_text) * .35:.0f}" y2="{y0 + gh * size:.0f}">{stops}</linearGradient>']
    if not still:
        shine = "#ffffff" if dark else "#ffffff"
        s.append(f'<linearGradient id="s" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="260" y2="90">'
                 f'<stop offset="0" stop-color="{shine}" stop-opacity="0"/><stop offset=".5" stop-color="{shine}" stop-opacity=".75"/>'
                 f'<stop offset="1" stop-color="{shine}" stop-opacity="0"/>'
                 f'<animateTransform attributeName="gradientTransform" type="translate" values="-400 0;{W + 200} 0;{W + 200} 0" '
                 'keyTimes="0;.45;1" dur="7s" repeatCount="indefinite"/></linearGradient>'
                 "<style>@media (prefers-reduced-motion:reduce){.s{display:none}}</style>")
    for i, (d, w) in enumerate(parts):
        s.append(f'<path id="p{i}" d="{d}" stroke-width="{w:.2f}" stroke-linecap="round" fill="none"/>')
    s.append(f'</defs><rect width="{W}" height="{H}" rx="14" fill="{bg}"/>')
    s += [f'<use href="#p{i}" stroke="url(#{"n" if i == len(parts) - 1 else "c"})"/>' for i in range(len(parts))]
    if not still:
        s += [f'<use href="#p{i}" class="s" stroke="url(#s)"/>' for i in range(len(parts))]
    if tagline:
        px = min(26, room / max(1, len(tagline)) / .56)
        where = f'x="{x_text:.0f}"' if art else f'x="{W / 2:.0f}" text-anchor="middle"'
        s.append(f'<text {where} y="{y0 + gh * size + 42:.0f}" fill="{soft}" font-size="{px:.1f}" '
                 f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">{escape(tagline)}</text>')
    s.append("</svg>\n")
    return "".join(s)


def _split(words, n):
    """Words onto n lines, as even as possible."""
    if n == 1:
        return [words]
    best = None
    for i in range(1, len(words) - n + 2):
        rest = _split(words[i:], n - 1)
        long = max(len(" ".join(p)) for p in [words[:i], *rest])
        if best is None or long < best[0]:
            best = (long, [words[:i], *rest])
    return best[1]


# ---------------------------------------------------------------- text furniture

BOXES = {"single": "┌─┐│└┘├┤┬┴┼", "round": "╭─╮│╰╯├┤┬┴┼", "double": "╔═╗║╚╝╠╣╦╩╬", "heavy": "┏━┓┃┗┛┣┫┳┻╋", "ascii": "+-+|+++++++"}


def box(text, style="round", title="", align="left", limit=80, padding=1):
    tl, h, tr, v, bl, br = BOXES[style][:6]
    lines = wrap_text(text.strip("\n"), limit - 2 - 2 * padding)
    w = max([width(ln) for ln in lines] + [width(title) + 2 - 2 * padding + 1 if title else 0])
    head = f"{h} {title} " if title else ""
    sp = " " * padding
    return [tl + head + h * (w + 2 * padding - width(head)) + tr,
            *(v + sp + pad(ln, w, align) + sp + v for ln in lines), bl + h * (w + 2 * padding) + br]


def table(text, style="single", limit=100):
    rows = _rows(text)
    n = max(map(len, rows))
    rows = [r + [""] * (n - len(r)) for r in rows]
    wide = [max(width(r[i]) for r in rows) for i in range(n)]
    while sum(wide) + 3 * n + 1 > limit and max(wide) > 8:
        wide[wide.index(max(wide))] -= 1
    if sum(wide) + 3 * n + 1 > limit:
        raise Oops(f"{n} columns do not fit in {limit}; use a larger --width")
    num = [len(rows) > 1 and all(re.fullmatch(r"[-+$€£]?[\d.,]+[%kKMBms]*", r[i]) or not r[i] for r in rows[1:]) for i in range(n)]
    tl, h, tr, v, bl, br, ml, mr, t, b, x = BOXES[style]
    rule = lambda a, m, z: a + m.join(h * (w + 2) for w in wide) + z
    out = [rule(tl, t, tr)]
    for k, r in enumerate(rows):
        cells = [wrap_text(c, w) for c, w in zip(r, wide)]
        for j in range(max(map(len, cells))):
            out.append(v + v.join(" " + pad(c[j] if j < len(c) else "", w, "right" if m else "left") + " "
                                  for c, w, m in zip(cells, wide, num)) + v)
        if k == 0 and len(rows) > 1:
            out.append(rule(ml, x, mr))
    return out + [rule(bl, b, br)]


def _rows(text):
    lines = [ln for ln in text.strip("\n").split("\n") if ln.strip()]
    if not lines:
        raise Oops("no rows")
    if all("|" in ln for ln in lines):
        rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines]
        return [r for r in rows if not all(re.fullmatch(r":?-+:?", c) for c in r)]
    return [[c.strip() for c in r] for r in csv.reader(io.StringIO("\n".join(lines)), delimiter="\t" if "\t" in text else ",")]


def tree(source, plain=False, depth=4):
    """A folder, or text where the indent says what is inside what."""
    tee, end, bar, gap = ("|-- ", "`-- ", "|   ", "    ") if plain else ("├── ", "└── ", "│   ", "    ")
    skip = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", ".DS_Store"}
    if isinstance(source, Path):
        def kids(p, d):
            if d >= depth:
                return []
            try:
                items = sorted((q for q in p.iterdir() if q.name not in skip), key=lambda q: (not q.is_dir(), q.name.lower()))
            except OSError:
                return []
            return [(q.name + ("/" if q.is_dir() else ""), kids(q, d + 1) if q.is_dir() and not q.is_symlink() else []) for q in items]
        roots = [(source.resolve().name + "/", kids(source, 0))]
    else:
        roots, stack = [], []
        for ln in source.expandtabs(4).split("\n"):
            if not ln.strip():
                continue
            ind, node = len(ln) - len(ln.lstrip()), (ln.strip(), [])
            while stack and stack[-1][0] >= ind:
                stack.pop()
            (stack[-1][1][1] if stack else roots).append(node)
            stack.append((ind, node))
    out = []

    def walk(nodes, lead):
        for i, (name, sub) in enumerate(nodes):
            last = i == len(nodes) - 1
            out.append(lead + (end if last else tee) + name)
            walk(sub, lead + (gap if last else bar))
    for name, sub in roots:
        out.append(name)
        walk(sub, "")
    return out


def flow(text, style="round", limit=80, down=False):
    """'A -> B -> C' as boxes and arrows; ' | ' puts several side by side in one step."""
    steps = [[p.strip() for p in s.split("|") if p.strip()] for s in re.split(r"\s*(?:->|→|\n)\s*", text.strip()) if s.strip()]
    if not steps or not all(steps):
        raise Oops("write it like: \"Browser -> API -> Database | Cache\"")
    tl, h, tr, v, bl, br, ml, mr, t, b, x = BOXES[style]
    plain = style == "ascii"
    if not down and all(len(s) == 1 for s in steps):
        names = [s[0] for s in steps]
        arrow = "-->" if plain else "──▶"
        if sum(width(n) + 4 for n in names) + 5 * (len(names) - 1) <= limit:
            tops = [tl + h * (width(n) + 2) + tr for n in names]
            return [(" " * 5).join(tops), f" {arrow} ".join(f"{v} {n} {v}" for n in names),
                    (" " * 5).join(bl + h * (width(n) + 2) + br for n in names)]
    drawn = []                                      # (lines, centre columns), one per step
    for s in steps:
        room = (limit - 3 * (len(s) - 1)) // len(s) - 4
        if room < 6:
            raise Oops(f"{len(s)} side by side do not fit in {limit} columns")
        cells = [wrap_text(n, room) for n in s]
        tall = max(map(len, cells))
        rows, mids, col = [""] * (tall + 2), [], 0
        for i, c in enumerate(cells):
            w = max(map(width, c))
            w += 1 - w % 2                          # odd, so that there is a middle
            c = c + [""] * (tall - len(c))
            part = [tl + h * (w + 2) + tr, *(f"{v} {pad(ln, w, 'center')} {v}" for ln in c), bl + h * (w + 2) + br]
            rows = [r + (" " * 3 if i else "") + q for r, q in zip(rows, part)]
            mids.append(col + (3 if i else 0) + (w + 4) // 2)
            col = width(rows[0])
        drawn.append((rows, mids))
    middle = lambda m: min(m, key=lambda x: abs(2 * x - m[0] - m[-1])) if len(m) % 2 else (m[0] + m[-1]) // 2
    axis = max(middle(m) for _, m in drawn)
    out, before = [], None
    down_v, tip = ("|", "v") if plain else ("│", "▼")
    for rows, mids in drawn:
        shift = axis - middle(mids)
        mids = [m + shift for m in mids]
        if before:
            up, dn = set(before), set(mids)
            if up == dn and len(up) == 1:
                out.append(" " * axis + down_v)
            else:
                pts = sorted(up | dn | {axis})
                line = ""
                out.append(_marks({m: down_v for m in up}))
                for c in range(pts[0], pts[-1] + 1):
                    key = (c in up, c in dn, c > pts[0], c < pts[-1])
                    line += ("+" if key[0] or key[1] else "-") if plain else _JOIN[key]
                out.append(" " * pts[0] + line)
            out.append(_marks({m: tip for m in dn}))
        out += [" " * shift + r for r in rows]
        before = mids
    return [ln.rstrip() for ln in out]


_JOIN = {(u, d, l, r): c for (u, d, l, r), c in zip(
    [(bool(k & 8), bool(k & 4), bool(k & 2), bool(k & 1)) for k in range(16)], " ╶╴─╷┌┐┬╵└┘┴│├┤┼")}


def _marks(at):
    return "".join(at.get(c, " ") for c in range(max(at) + 1))


def bars(text, limit=60, plain=False):
    """'name value' lines as a bar chart."""
    rows = []
    for ln in text.strip().split("\n"):
        m = re.match(r"\s*(.+?)[\s:,=|]+([\d.]+)\s*(%?)\s*$", ln)
        if not m:
            raise Oops(f"not 'name number': {ln!r}")
        rows.append((m[1], float(m[2]), m[2] + m[3]))
    name, num = max(width(r[0]) for r in rows), max(len(r[2]) for r in rows)
    room, top = limit - name - num - 3, max(r[1] for r in rows) or 1
    if room < 5:
        raise Oops("too narrow for these names")
    out = []
    for n, v, s in rows:
        k = v / top * room
        bar = "#" * round(k) if plain else "█" * int(k) + ("" if k == int(k) else "▏▎▍▌▋▊▉█"[min(7, int((k % 1) * 8))])
        out.append(f"{pad(n, name)}  {pad(bar, room)} {s.rjust(num)}")
    return out


DIVIDERS = {"line": "─", "heavy": "━", "double": "═", "dots": "· ", "dash": "╌", "wave": "∿", "blocks": "▀▄", "fade": None,
            "ascii": "-", "ascii-wave": "~", "ascii-star": "* ", "ascii-zigzag": "/\\"}


def divider(style="line", title="", w=60):
    if style == "fade":
        side = lambda n: ("·" * n)[:n // 3] + ("─" * n)[:n - 2 * (n // 3)] + ("━" * n)[:n // 3]
        if not title:
            a = side(w // 2)
            return a + "━" * (w % 2) + a[::-1]
    else:
        side = lambda n: (DIVIDERS[style] * n)[:n]
    if not title:
        return side(w).rstrip()
    t = f" {title} "
    a = (w - width(t)) // 2
    b = w - width(t) - a
    if a < 1:
        raise Oops("the title is wider than the line")
    return (side(a) + t + (side(b)[::-1] if style == "fade" else side(b))).rstrip()


SPINNERS = {
    "dots": (80, "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"), "orbit": (90, "⠁⠈⠐⠠⢀⡀⠄⠂"), "fill": (90, "⡀⣀⣄⣤⣦⣶⣷⣿⣷⣶⣦⣤⣄⣀"),
    "ascii": (110, "|/-\\"), "arc": (100, "◜◠◝◞◡◟"), "quarter": (110, "◐◓◑◒"), "grow": (90, "▁▂▃▄▅▆▇█▇▆▅▄▃▂"),
    "bar": (90, ["[=   ]", "[==  ]", "[=== ]", "[ ===]", "[  ==]", "[   =]", "[    ]"]),
    "bounce": (90, ["(o    )", "( o   )", "(  o  )", "(   o )", "(    o)", "(   o )", "(  o  )", "( o   )"]),
    "wave": (100, ["▁▃▅▇", "▃▅▇▅", "▅▇▅▃", "▇▅▃▁", "▅▃▁▃", "▃▁▃▅"]),
    "train": (120, ["~o-o    ", " ~o-o   ", "  ~o-o  ", "   ~o-o ", "    ~o-o", "     ~o-", "      ~o", "       ~", "        "]),
    "cat": (260, ["=^.^= ", "=^.^=~", "=^-^= ", "=^-^=~"]),
}


# ---------------------------------------------------------------- checking

LEFT, RIGHT = "│┃║|", "│┃║|"
TOPS = "┌╭╔┏+", "┐╮╗┓+"
FEET = "└╰╚┗+", "┘╯╝┛+"


def check(lines, limit=80):
    """What will look broken, as (line number, kind, words)."""
    out = []
    say = lambda i, k, t: out.append((i, k, t))
    for i, ln in enumerate(lines, 1):
        if "\t" in ln:
            say(i, "tab", "has a tab; tabs differ from place to place, use spaces")
        if width(ln) > limit:
            say(i, "wide", f"is {width(ln)} columns wide, more than {limit}; it will wrap or scroll")
        odd = sorted({c for c in ln if char_width(c) == 2 or ord(c) >= 0x1F000})
        if odd:
            say(i, "emoji", f"has {' '.join(odd)}, two columns wide in some fonts and one in others; it shifts what follows")
        if "\u2800" in ln and " " in ln.strip():
            say(i, "blank", "mixes spaces with braille blanks; in a font where they differ the picture shears")
    for a, b, lft, rgt in _find_boxes(lines):
        for k in range(a, b + 1):
            if width(lines[k].rstrip()) != rgt + 1:
                say(k + 1, "crooked", f"ends at column {width(lines[k].rstrip())}, but its box ends at {rgt + 1}")
    return sorted(out)


def _find_boxes(lines):
    """Boxes that stand alone on their lines: (first, last, left column, right column)."""
    found = []
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if len(s) > 2 and s[0] in TOPS[0] and s[-1] in TOPS[1] and sum(c in "─━═-" for c in s) >= 2 and not re.search(r"[┐╮╗┓]\s", s[:-1]):
            left = len(lines[i]) - len(lines[i].lstrip())
            j = i + 1
            while j < len(lines) and len(lines[j]) > left and lines[j][:left].strip() == "" and lines[j][left] in LEFT + "├┣╠":
                j += 1
            if j < len(lines) and len(lines[j]) > left and lines[j][left] in FEET[0] and j > i + 1:
                found.append((i, j, left, max(width(lines[k].rstrip()) for k in range(i, j + 1)) - 1))
                i = j if lines[j][left] == "+" and j + 1 < len(lines) and lines[j + 1][left:left + 1] in tuple("|") else j + 1
                continue
        i += 1
    return found


def fix(lines):
    """Straightens the right edge of simple boxes and removes tabs. Leaves the rest alone."""
    lines = [ln.expandtabs(4).rstrip() for ln in lines]
    for a, b, left, _ in _find_boxes(lines):
        body = lines[a:b + 1]
        if any(c in "┬┴┼╦╩╬┳┻╋" for ln in body for c in ln):
            continue                                # tables have inner columns; check only reports those
        is_rule = [k in (0, len(body) - 1) or ln[left] in "├┣╠" for k, ln in enumerate(body)]
        edge = next((ln[-1] for ln, r in zip(body, is_rule) if not r and ln[-1] in RIGHT and len(ln) > left + 1), body[1][left])
        cut = []
        for ln, r in zip(body, is_rule):
            if r:                                   # keep a title, drop the run of line after it
                cut.append(re.sub(r"[─━═-]+$", "", ln[:-1]))
            else:
                cut.append(ln[:-1].rstrip() if ln[-1] in RIGHT and len(ln) > left + 1 else ln)
        end = max([width(t) + 1 for t, r in zip(cut, is_rule) if not r] + [width(t) + 1 for t, r in zip(cut, is_rule) if r] + [left + 3])
        for k, (ln, t, r) in enumerate(zip(body, cut, is_rule)):
            run = next((c for c in reversed(ln[:-1]) if c in "─━═-"), "-")
            lines[a + k] = t + run * (end - width(t)) + ln[-1] if r else pad(t, end) + edge
    return lines


# ---------------------------------------------------------------- pictures

def convert(path, cols=60, style="dots", invert=False):
    """Any picture. Best with one subject on a plain ground."""
    try:
        from PIL import Image, ImageFilter, ImageOps
    except ImportError:
        raise Oops("this needs Pillow. Try: uv run --with pillow python " + " ".join(sys.argv) + "   (or: pip install pillow)")
    try:
        im = Image.open(path)
        im = ImageOps.exif_transpose(im)
    except (OSError, ValueError) as e:
        raise Oops(f"cannot read that picture: {e}")
    alpha = None
    if im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info:
        im = im.convert("RGBA")
        alpha = im.getchannel("A")
        if alpha.getextrema()[0] > 250:
            alpha = None
        else:
            bb = alpha.point(lambda v: 255 * (v > 20)).getbbox()
            if bb:
                im, alpha = im.crop(bb), alpha.crop(bb)
    g = im.convert("L")
    if alpha:                                       # a logo in one dark colour must not turn out empty
        inside = [v for v, a in zip(g.resize((64, 64)).tobytes(), alpha.resize((64, 64)).tobytes()) if a > 128]
        if inside and max(inside) - min(inside) < 40:
            g = Image.new("L", g.size, 255)
        elif inside and sum(inside) / len(inside) < 70:
            g = ImageOps.invert(g)
        g = ImageOps.autocontrast(g, cutoff=1)
        g = Image.composite(g, Image.new("L", g.size, 0), alpha)
        if invert:
            g = Image.composite(ImageOps.invert(g), Image.new("L", g.size, 0), alpha)
    else:
        g = ImageOps.autocontrast(g, cutoff=1)
        if invert:
            g = ImageOps.invert(g)
    if style == "dots":
        W = cols * 2
        rows = max(1, round(W * g.height / g.width / 4 * .93))
        g = g.resize((W, rows * 4), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 110, 0))
        px = [[v / 255 for v in g.crop((0, y, W, y + 1)).tobytes()] for y in range(rows * 4)]
        on = [[False] * W for _ in px]
        for y, row in enumerate(px):
            for x, v in enumerate(row):
                on[y][x] = v > .5
                d = (v - on[y][x]) * .62 / 16
                for dx, dy, k in ((1, 0, 7), (-1, 1, 3), (0, 1, 5), (1, 1, 1)):
                    if 0 <= x + dx < W and y + dy < len(px):
                        px[y + dy][x + dx] += d * k
        out = ["".join(chr(0x2800 + sum(k for dy, dx, k in DOT if on[r * 4 + dy][c * 2 + dx])) for c in range(cols)).rstrip(BLANK)
               for r in range(rows)]
    else:
        ramp = " .:-=+*#%@"
        rows = max(1, round(cols * g.height / g.width * .47))
        g = g.resize((cols, rows), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1, 90, 0))
        data = g.tobytes()
        out = ["".join(ramp[round((v / 255) ** 1.1 * 9)] for v in data[r * cols:(r + 1) * cols]).rstrip() for r in range(rows)]
    while out and not out[0]:
        out.pop(0)
    while out and not out[-1]:
        out.pop()
    if not out:
        raise Oops("nothing left to draw; try --invert")
    return out


# ---------------------------------------------------------------- as source code

def as_code(lines, lang):
    text = "\n".join(lines)
    if lang == "markdown":
        fence = "`" * max(3, 1 + max([len(m) for m in re.findall("`+", text)] or [0]))
        return f"{fence}text\n{text}\n{fence}"
    if lang == "html":
        return f'<pre role="img" aria-label="ASCII art" style="line-height:1.15;font-family:monospace">\n{escape(text)}\n</pre>'
    if lang == "comment-hash":
        return "\n".join(("# " + ln).rstrip() for ln in lines)
    if lang == "comment-slash":
        return "\n".join(("// " + ln).rstrip() + ("." if ln.endswith("\\") else "") for ln in lines)
    if lang == "bash":
        mark = "ART"
        while mark in lines:
            mark += "_"
        return f"cat <<'{mark}'\n{text}\n{mark}"
    if lang == "go" and "`" not in text:
        return f"const banner = `{text}`"
    quoted = [json.dumps(ln, ensure_ascii=False) for ln in lines]
    if lang == "python":
        return "BANNER = \"\\n\".join([\n" + "".join(f"    {q},\n" for q in quoted) + "])"
    if lang == "js":
        return "const banner = [\n" + "".join(f"  {q},\n" for q in quoted) + "].join(\"\\n\");"
    if lang == "go":
        return "const banner = " + " +\n\t".join(q[:-1] + ("\\n\"" if i < len(quoted) - 1 else "\"") for i, q in enumerate(quoted))
    if lang == "rust":
        return "const BANNER: &str = concat!(\n" + "".join("    " + q[:-1] + "\\n\",\n" for q in quoted) + ");"
    if lang == "c":
        return "static const char *banner =\n" + "\n".join("    " + q[:-1].replace("??", "?\\?") + "\\n\"" for q in quoted) + ";"
    raise Oops(f"unknown language {lang!r}")


# ---------------------------------------------------------------- command line

def _read(arg):
    if arg in (None, "-"):
        if sys.stdin.isatty():
            raise Oops("give text, a file, or pipe something in")
        return sys.stdin.read()
    return arg.replace("\\n", "\n")


def _file(arg):
    if arg in (None, "-"):
        return _read(arg)
    try:
        return Path(arg).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise Oops(f"cannot read {arg}: {e}")


def parser():
    p = argparse.ArgumentParser(prog="ascii.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--version", action="version", version=VERSION)
    sub = p.add_subparsers(dest="cmd", metavar="COMMAND", required=True)

    def add(name, help):
        q = sub.add_parser(name, help=help, description=help)
        q.set_defaults(cmd=name)
        return q
    q = add("find", "look in the library; no words lists every subject")
    q.add_argument("words", nargs="*")
    q.add_argument("--max-width", type=int)
    q.add_argument("--style", choices=["dots", "letters"])
    q.add_argument("--plain", action="store_true", help="pure ASCII characters only")
    q.add_argument("--json", action="store_true")
    q = add("show", "print a finished piece; its credit goes to stderr")
    q.add_argument("name")
    q.add_argument("--width", type=int, help="no wider than this")
    q.add_argument("--style", choices=["dots", "letters"])
    q.add_argument("--plain", action="store_true", help="pure ASCII characters only")
    q.add_argument("--color", help="terminal colours: " + ", ".join(PALETTES) + ", or #hex,#hex")
    q = add("banner", "big lettering")
    q.add_argument("text")
    q.add_argument("--style", choices=list(STYLES), default="shadow")
    q.add_argument("--width", type=int, default=80)
    q.add_argument("--color", help="terminal colours: " + ", ".join(PALETTES) + ", or #hex,#hex")
    q.add_argument("--all", action="store_true", help="show every style")
    q = add("svg", "a picture banner for a README; writes NAME-dark.svg and NAME-light.svg and prints the lines to paste")
    q.add_argument("text")
    q.add_argument("--art", help="a subject from the library, or a text file of braille dots")
    q.add_argument("--tagline", default="")
    q.add_argument("--color", default="sea", help=", ".join(PALETTES) + ", or #hex,#hex")
    q.add_argument("--still", action="store_true", help="no moving shine")
    q.add_argument("--out", default="banner", help="file name to start with, e.g. assets/banner")
    q = add("box", "text in a box")
    q.add_argument("text", nargs="?")
    q.add_argument("--style", choices=list(BOXES), default="round")
    q.add_argument("--title", default="")
    q.add_argument("--align", choices=["left", "center", "right"], default="left")
    q.add_argument("--width", type=int, default=80)
    q = add("table", "a table from CSV, tabs or | rows; the first row is the heading")
    q.add_argument("text", nargs="?")
    q.add_argument("--style", choices=list(BOXES), default="single")
    q.add_argument("--width", type=int, default=100)
    q = add("tree", "a file tree from a folder, or from indented text")
    q.add_argument("source", nargs="?")
    q.add_argument("--plain", action="store_true")
    q.add_argument("--depth", type=int, default=4)
    q = add("flow", "boxes and arrows from \"A -> B -> C | D\"")
    q.add_argument("text", nargs="?")
    q.add_argument("--style", choices=list(BOXES), default="round")
    q.add_argument("--width", type=int, default=80)
    q.add_argument("--down", action="store_true", help="always top to bottom")
    q = add("bars", "a bar chart from \"name number\" lines")
    q.add_argument("text", nargs="?")
    q.add_argument("--width", type=int, default=60)
    q.add_argument("--plain", action="store_true")
    q = add("divider", "a line between sections")
    q.add_argument("title", nargs="?", default="")
    q.add_argument("--style", choices=list(DIVIDERS), default="line")
    q.add_argument("--width", type=int, default=60)
    q = add("spinner", "loading animations as frames")
    q.add_argument("name", nargs="?", choices=list(SPINNERS))
    q = add("convert", "a picture to text (needs Pillow)")
    q.add_argument("file")
    q.add_argument("--width", type=int, default=60)
    q.add_argument("--style", choices=["dots", "letters"], default="dots")
    q.add_argument("--invert", action="store_true", help="for dark drawings on white paper")
    q = add("check", "find what will look broken")
    q.add_argument("file", nargs="?")
    q.add_argument("--width", type=int, default=80)
    q.add_argument("--fix", action="store_true", help="print it mended")
    q = add("wrap", "art as safe source code")
    q.add_argument("file", nargs="?")
    q.add_argument("--lang", required=True, choices=["python", "js", "go", "rust", "c", "bash", "html", "markdown", "comment-hash", "comment-slash"])
    return p


def run(a):
    """Does one command; returns (text, exit code)."""
    c = a.cmd
    for k in ("width", "max_width"):
        v = getattr(a, k, None)
        if v is not None and not 8 <= v <= 1000:
            raise Oops("a width must be between 8 and 1000")
    if c == "find":
        hits = find(" ".join(a.words), a.max_width, a.style, a.plain)
        if a.json:
            return json.dumps(hits, ensure_ascii=False, indent=1), 0 if hits else 1
        if not a.words:
            subjects = {}
            for p in hits:
                subjects.setdefault(p["subject"], []).append(str(p["width"]))
            return f"{len(subjects)} subjects:\n" + "\n".join(wrap_text(", ".join(sorted(subjects)), 78)), 0
        if not hits:
            raise Oops(f"nothing for {' '.join(a.words)!r}. `find` with no words lists all subjects.")
        return "\n".join(f"{p['id']:<26} {p['width']:>3} x {p['height']:<3} {p['style']:<8} {p['about']}" for p in hits[:16]), 0
    if c == "show":
        p = choose(a.name, a.width, a.style, a.plain)
        lines = load(p)
        print(f"{p['id']}: {p['width']} x {p['height']}. Made from {p['credit']} {p['note']}".rstrip(), file=sys.stderr)
        return "\n".join(paint(lines, a.color) if a.color else lines), 0
    if c == "banner":
        if a.all:
            out = []
            for s in STYLES:
                try:
                    lines, used = banner(a.text, s, a.width)
                except Oops:
                    used = None
                if used == s:
                    out += [f"[{s}] {STYLES[s][3]}", *lines, ""]
            return "\n".join(out).rstrip(), 0
        lines, used = banner(a.text, a.style, a.width)
        if used != a.style:
            print(f"(too wide for --style {a.style}; drew it as {used})", file=sys.stderr)
        return "\n".join(paint(lines, a.color) if a.color else lines), 0
    if c == "svg":
        art, note = None, ""
        if a.art:
            if Path(a.art).is_file():
                art = _file(a.art).split("\n")
            else:
                p = choose(a.art, None, "dots")
                art, note = load(p), f"\nPicture made from {p['credit']}"
        out = Path(a.out)
        if out.suffix == ".svg":
            out = out.with_suffix("")
        out.parent.mkdir(parents=True, exist_ok=True)
        for name, dark in (("dark", True), ("light", False)):
            Path(f"{out}-{name}.svg").write_text(svg(a.text, art, a.tagline, a.color, dark, a.still), encoding="utf-8")
        alt = escape(a.text, quote=True)
        return (f"wrote {out}-dark.svg and {out}-light.svg. Paste this at the top of the README:\n\n<picture>\n"
                f'  <source media="(prefers-color-scheme: dark)" srcset="{out.as_posix()}-dark.svg">\n'
                f'  <img alt="{alt}" src="{out.as_posix()}-light.svg" width="100%">\n</picture>{note}'), 0
    if c == "box":
        return "\n".join(box(_read(a.text), a.style, a.title, a.align, a.width)), 0
    if c == "table":
        return "\n".join(table(_read(a.text), a.style, a.width)), 0
    if c == "tree":
        src = a.source
        return "\n".join(tree(Path(src) if src and src != "-" and Path(src).is_dir() else _read(src), a.plain, a.depth)), 0
    if c == "flow":
        return "\n".join(flow(_read(a.text), a.style, a.width, a.down)), 0
    if c == "bars":
        return "\n".join(bars(_read(a.text), a.width, a.plain)), 0
    if c == "divider":
        return divider(a.style, a.title, a.width), 0
    if c == "spinner":
        if not a.name:
            return "\n".join(f"{n:<8} {ms:>3} ms  " + " ".join(f) for n, (ms, f) in SPINNERS.items()), 0
        ms, f = SPINNERS[a.name]
        return json.dumps({"interval_ms": ms, "frames": list(f)}, ensure_ascii=False), 0
    if c == "convert":
        return "\n".join(convert(a.file, a.width, a.style, a.invert)), 0
    if c == "check":
        lines = _file(a.file).rstrip("\n").split("\n")
        if a.fix:
            lines = fix(lines)
            for i, _, t in check(lines, a.width):
                print(f"still: line {i} {t}", file=sys.stderr)
            return "\n".join(lines), 0
        bad = check(lines, a.width)
        plain = all(ord(ch) < 128 for ln in lines for ch in ln)
        end = f"{max(map(width, lines))} columns, {len(lines)} lines, " + ("pure ASCII" if plain else "not pure ASCII (needs a Unicode font)")
        return "\n".join([f"line {i} {t}" for i, _, t in bad[:40]] + [("looks right: " if not bad else f"{len(bad)} problems: ") + end]), 1 if bad else 0
    return as_code(_file(a.file).rstrip("\n").split("\n"), a.lang), 0


def main(argv=None):
    for s in (sys.stdin, sys.stdout, sys.stderr):    # Windows consoles still default to old code pages
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    try:
        text, code = run(parser().parse_args(argv))
        print(text)
        return code
    except Oops as e:
        print(f"ascii: {e}", file=sys.stderr)
        return 2
    except BrokenPipeError:
        return 0


if __name__ == "__main__":
    sys.exit(main())
