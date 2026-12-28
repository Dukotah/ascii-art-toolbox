#!/usr/bin/env python3
"""The toolbox as an MCP server over stdio, for agents without skills. No packages, no network.

    claude mcp add ascii-art -- python3 /path/to/ascii-art-toolbox/mcp_server.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "skills/ascii-art/scripts"))
import ascii as art  # noqa: E402  (scripts/ascii.py)

TEXT = {"type": "string"}
WIDTH = {"type": "integer", "minimum": 8, "maximum": 1000, "description": "Most columns allowed"}


def tool(name, about, props, need):
    return {"name": name, "description": about, "annotations": {"readOnlyHint": True, "openWorldHint": False},
            "inputSchema": {"type": "object", "properties": props, "required": need, "additionalProperties": False}}


TOOLS = [
    tool("find_ascii_art", "Search a library of finished ASCII and braille-dot art (animals, space, myth, plants, objects). "
         "Use when the user wants ASCII art or text art of something. No words lists every subject.",
         {"words": TEXT, "max_width": WIDTH, "plain": {"type": "boolean", "description": "Pure ASCII characters only"}}, []),
    tool("get_ascii_art", "Get one finished piece by subject or id. Show it in a code block, unchanged.",
         {"name": TEXT, "max_width": WIDTH, "style": {"type": "string", "enum": ["dots", "letters"]},
          "plain": {"type": "boolean"}}, ["name"]),
    tool("ascii_banner", "Big text lettering, for a CLI title or a README heading.",
         {"text": TEXT, "style": {"type": "string", "enum": list(art.STYLES)}, "max_width": WIDTH}, ["text"]),
    tool("readme_banner_svg", "SVG banner for a GitHub README: the name in dots, with a picture from the library beside it. "
         "Returns SVG source to save as a file; call once with dark true and once with dark false.",
         {"text": TEXT, "art": {"type": "string", "description": "A library subject"}, "tagline": TEXT,
          "color": {"type": "string", "description": ", ".join(art.PALETTES) + ", or #hex,#hex"},
          "dark": {"type": "boolean"}, "still": {"type": "boolean"}}, ["text"]),
    tool("ascii_layout", "Text furniture that lines up: a box, a table (CSV or | rows), a file tree (indented text), "
         "a flow diagram (\"A -> B -> C | D\"), a bar chart (\"name number\" lines) or a divider (its title).",
         {"kind": {"type": "string", "enum": ["box", "table", "tree", "flow", "bars", "divider"]}, "text": TEXT,
          "max_width": WIDTH}, ["kind", "text"]),
    tool("check_ascii", "Find what will look broken in ASCII art or a text diagram: crooked boxes, tabs, emoji, lines too wide.",
         {"text": TEXT, "max_width": WIDTH, "fix": {"type": "boolean", "description": "Return it mended instead"}}, ["text"]),
]


def call(name, a):
    w = a.get("max_width")
    if w is not None and not (isinstance(w, int) and 8 <= w <= 1000):
        raise art.Oops("max_width must be between 8 and 1000")
    if name == "find_ascii_art":
        hits = art.find(a.get("words", ""), w, None, a.get("plain", False))
        if not a.get("words"):
            return ", ".join(sorted({p["subject"] for p in hits}))
        return "\n".join(f"{p['id']}  {p['width']} x {p['height']}  {p['style']}  {p['about']}" for p in hits[:16]) \
            or "Nothing fits. Call without words for all subjects."
    if name == "get_ascii_art":
        p = art.choose(a["name"], w, a.get("style"), a.get("plain", False))
        return "\n".join(art.load(p))
    if name == "ascii_banner":
        return "\n".join(art.banner(a["text"], a.get("style", "shadow"), w or 80)[0])
    if name == "readme_banner_svg":
        pic = art.load(art.choose(a["art"], None, "dots")) if a.get("art") else None
        return art.svg(a["text"], pic, a.get("tagline", ""), a.get("color", "sea"), a.get("dark", True), a.get("still", False))
    if name == "ascii_layout":
        k, t = a["kind"], a["text"]
        if k == "divider":
            return art.divider("line", t, w or 60)
        return "\n".join(art.tree(t) if k == "tree" else {"box": art.box, "table": art.table, "flow": art.flow, "bars": art.bars}[k](t, limit=w or 80))
    if name == "check_ascii":
        lines = a["text"].rstrip("\n").split("\n")
        if a.get("fix"):
            return "\n".join(art.fix(lines))
        return "\n".join(f"line {i} {t}" for i, _, t in art.check(lines, w or 80)) or "looks right"
    raise art.Oops(f"no tool called {name!r}")


def answer(m):
    if not isinstance(m, dict) or "id" not in m:       # notifications get no answer
        return None
    out, method, p = {"jsonrpc": "2.0", "id": m["id"]}, m.get("method"), m.get("params") or {}
    if method == "initialize":
        out["result"] = {"protocolVersion": p.get("protocolVersion", "2025-06-18"), "capabilities": {"tools": {}},
                         "serverInfo": {"name": "ascii-art-toolbox", "version": art.VERSION}}
    elif method == "ping":
        out["result"] = {}
    elif method == "tools/list":
        out["result"] = {"tools": TOOLS}
    elif method == "tools/call":
        try:
            text, bad = call(p.get("name"), p.get("arguments") or {}), False
        except art.Oops as e:
            text, bad = str(e), True
        except (KeyError, TypeError, AttributeError) as e:
            text, bad = f"wrong or missing argument: {e}", True
        out["result"] = {"content": [{"type": "text", "text": text}], "isError": bad}
    else:
        out["error"] = {"code": -32601, "message": f"unknown method {method}"}
    return out


def main():
    for s in (sys.stdin, sys.stdout):
        s.reconfigure(encoding="utf-8")
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            r = answer(json.loads(line))
        except ValueError:
            r = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "not JSON"}}
        if r is not None:
            print(json.dumps(r, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
