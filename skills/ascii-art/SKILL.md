---
name: ascii-art
description: ASCII art library, README banner generator and text diagram tools, all offline. Use when the user wants ASCII art or text art of something (a dragon, a cat, a skull, a rocket...), a banner, header or logo for a GitHub README or repo, a splash screen, startup title or any big lettering for a CLI, script or terminal app, a picture that a script, build or server prints (a skull on failure, a rocket on deploy, a login message), a spinner or loading animation, a picture or logo turned into ASCII or braille dots, or a box, table, file tree, flow diagram, bar chart or divider made of text characters. Also when ASCII art or a text diagram looks crooked or broken, or has to go into source code. Not for cookie banners, ad banners, image generation, or diagrams that should be SVG or Mermaid.
license: MIT (code), CC0-1.0 (art)
compatibility: Needs Python 3.8+. No packages, no network. Only `convert` needs Pillow.
---

# ASCII art

Do not draw pictures or big letters by hand: characters drawn one at a time come out lopsided. Take a finished piece or let the script draw it. `SCRIPT` below is `scripts/ascii.py` in this skill's folder.

| They want | Run |
|---|---|
| Art of something | `python3 SCRIPT find wolf` then `python3 SCRIPT show wolf --width 60` |
| Banner picture for a README | `python3 SCRIPT svg "Name" --art wolf --tagline "what it does" --color ice --out assets/banner` |
| Title in text, for a README or CLI | `python3 SCRIPT banner "Name"` (`--all` shows every style) |
| Startup screen for a CLI | `banner` or `show --width 60`, then `wrap - --lang python` |
| Their own picture or logo | `python3 SCRIPT convert logo.png --width 60` (dark drawing on white: `--invert`) |
| Boxes and arrows | `python3 SCRIPT flow "Browser -> API -> Postgres \| Redis"` |
| Box, table, tree, bars, line | `box`, `table`, `tree`, `bars`, `divider` (text, or `-` to pipe in) |
| Loading animation | `python3 SCRIPT spinner` lists them, `spinner dots` gives frames and timing as JSON |
| Art in source code | `python3 SCRIPT wrap art.txt --lang js` (python js go rust c bash html markdown, and comments) |
| Crooked or broken art | `python3 SCRIPT check FILE`, then `check --fix FILE` |

Every command has `--help`. `find` with no words lists all subjects.

## Choosing

- **README of a repo:** offer `svg` first. It writes a dark and a light file and prints the lines to paste. Pick `--art` from what the project does or is called, not at random; leave it out if nothing fits. Colours: sea, fire, gold, forest, dusk, ice, neon, mono, or `#hex,#hex` to match the project.
- **Dots or letters:** `dots` (braille) shows far more in little space and is the better-looking default. Use `--style letters` or `--plain` when the user says "real ASCII", for old Windows consoles, plain-text email, or source files that must stay ASCII.
- **Width:** terminal 80, README code block about 90, chat on a phone 30.
- Drawn for light text on a dark ground. On white, art marked "ink" in `find` stays right; the rest looks like a photo negative, so say so or use `svg`.

## Before handing it over

1. Run `check` on anything you changed by hand. Never re-type art from memory: copy it, or write the file with the script (`show wolf > art.txt`).
2. Put text art in a code block. For source code always use `wrap`: backslashes and quotes break art without an error.
3. Library art is CC0; no credit is required. The source is printed when you use `show`; pass it on if the user cares where it came from.

If the subject is not in the library, say so and offer the nearest one, or `convert` with a picture the user has. Do not improvise a detailed picture by hand. Small one-line things such as `(=^.^=)` are fine to write yourself.

More, only when needed: [README recipes](references/readme.md), [terminal apps](references/terminal.md), [why art breaks](references/broken.md).
