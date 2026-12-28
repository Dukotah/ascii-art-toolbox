<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="ASCII art toolbox: finished art, README banners and text tools" src="assets/banner-light.svg" width="100%">
</picture>

**ASCII art worth pasting, for people and for their AI agents.** 308 finished pieces of 75 subjects, picture banners for your README, big text titles, and boxes, tables and arrows that line up. One Python file, no packages, no network.

AI models are bad at drawing ASCII art: they write it one character at a time and cannot see it. With this skill your agent takes finished art instead. Install it once, then just ask.

> "Make a banner for my repo" · "ASCII art of a wolf" · "Give my CLI a splash screen" · "Why does my ASCII diagram look crooked?"

## Install

**Claude Code**

```text
/plugin marketplace add Dukotah/ascii-art-toolbox
/plugin install ascii-art@ascii-art-toolbox
```

**Codex, Cursor, Copilot and other agents that read skills**

```bash
npx skills add Dukotah/ascii-art-toolbox
```

**Gemini CLI**

```bash
gemini extensions install https://github.com/Dukotah/ascii-art-toolbox
```

**Any MCP client**: clone the repo and add `python3 /path/to/ascii-art-toolbox/mcp_server.py` as a stdio server.

**No agent**: [browse and copy on the web](https://dukotah.github.io/ascii-art-toolbox/), or run the script yourself.

## What you get

```text
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣤⣄⡀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣄⢠⠞⠡⠐⠈⠉⢩⠙⠚⣫⢛⠳⢚⣓⡚⠋⡉⡁⡈⠉⠓⠲⠦⢤⡀
⠀⢰⡜⢶⡴⣒⣒⢒⡲⠤⠞⡈⢋⠀⠒⠄⠀⠄⠀⠀⢢⡀⠥⡉⠉⠛⣶⡤⠀⠁⠑⠵⣀⡀⠐⠦⠹⠤⢤⣄
⠀⣸⢧⠴⢃⣿⡯⣮⣿⡁⠐⠿⢸⠀⢀⠀⠁⠂⠄⠀⢻⣷⡄⠴⡀⠀⢹⣯⡡⢀⠀⠠⣚⡎⣧⠀⠨⢿⡶⣌⡹⡆
⢸⡅⢠⠤⠶⣾⠀⢫⣀⠈⠢⡁⢾⣦⣤⠁⠀⠀⡁⠀⢸⣿⣿⡀⡑⠀⣼⢿⣜⣀⢨⠠⡠⣞⢸⣤⠰⣹⢳⣾⢠⠉⢳⡄
⢼⡀⢈⠲⠦⠉⠃⢘⡥⠔⢣⢿⡾⢭⣕⢤⢄⢤⣆⠀⣸⣿⣿⡓⢤⣶⣿⣏⣗⢇⡇⣚⠢⡝⣖⣿⣳⡗⠸⠧⢳⡀⠸⣅⡀
⠘⢦⠂⣗⠈⠀⠅⠈⠓⣶⠷⢙⠵⣩⡎⣕⣇⣵⠃⣠⣽⣻⢛⣼⣿⣻⣺⣫⢞⡎⡆⢴⢽⣹⣾⡿⣝⡇⢺⠳⡀⠆⢇⠸⣟
⠀⠈⠙⢦⠑⢠⠀⠀⠨⢠⠼⣃⣡⢻⣡⡷⣱⣽⣰⡿⡝⡆⣾⣿⢿⢾⡯⡋⣷⣋⠮⡖⣟⢺⣿⡝⢽⠇⢸⢠⡇⡘⡙⣦⢳
⠀⠀⠀⢸⡠⣾⡼⢈⣝⠻⢾⡿⠯⠛⣁⡻⠟⢃⢏⠖⣕⣿⡿⠹⡙⡗⣑⣄⣕⠮⠈⣡⠴⢲⡘⣠⢽⢃⡏⠘⡆⣑⣧⡆⠯⣄
⠀⠀⠀⠀⠳⢬⡴⠏⠀⠙⢲⡐⢯⡉⠁⠙⣆⠀⠃⣟⠽⢏⣃⣥⡤⠭⣄⠢⣷⡷⣰⠇⠀⠈⣧⢹⠃⡞⠀⠀⠳⣬⡨⣿⣷⢌⠳⡄
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢦⠉⣝⢳⣸⣟⡆⢃⡴⠋⠀⠁⠀⠀⠈⣧⠹⢰⠁⠀⠀⠀⢹⠐⡼⠃⠀⠀⠀⠈⠓⠲⣍⣛⣃⡟
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡄⣿⢨⡏⢧⠀⡟⠀⠀⠀⠀⠀⠀⠀⢺⢰⠸⡆⠀⠀⢀⡟⢸⡃⠀⠀⠀⠀⠀⠀⠀⠀⠈⠈
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⣿⢸⠅⡼⡼⠁⠀⠀⠀⠀⠀⠀⠀⢸⡆⢣⡟⠀⠀⠈⡇⢸⠄
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⢼⠘⢚⡽⠁⠀⠀⠀⠀⠀⠀⠀⠀⡼⢡⠏⠀⠀⠀⠀⢻⢸⡄
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢨⠇⠀⡀⣼⠃⠀⠀⠀⠀⠀⠀⠠⣰⠖⢃⡟⠀⠀⠀⠀⠀⣸⡴⢷⣄
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⠞⣨⡋⡼⠃⠀⠀⠀⠀⠀⠀⠀⠙⠓⠚⠚⠀⠀⠀⠀⠀⠀⠈⠓⠚⠃
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢾⣉⣀⣰⡷⠃⡇
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⡇⢴⢳
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⠛
```

| You want | Command |
|---|---|
| Art of something | `ascii.py find cat`, `ascii.py show cat --width 60` |
| A README banner, dark and light | `ascii.py svg "My Tool" --art owl --tagline "what it does" --color dusk` |
| A big text title | `ascii.py banner "My Tool" --all` |
| Your picture as dots or letters | `ascii.py convert logo.png --width 60` |
| Boxes and arrows | `ascii.py flow "Browser -> API -> Postgres \| Redis"` |
| Box, table, tree, bars, divider | `ascii.py table data.csv`, `ascii.py tree src` |
| A loading spinner | `ascii.py spinner dots` |
| Art inside source code | `ascii.py wrap art.txt --lang go` |
| To mend crooked art | `ascii.py check --fix diagram.txt` |

The script is `skills/ascii-art/scripts/ascii.py` and needs Python 3.8 or newer. Only `convert` needs Pillow.

```text
██╗     ██╗██╗     ██╗       ██████████╗  ██████╗    ██████╗  ██╗
████╗ ████║╚═██╗ ██╔═╝       ╚═══██╔═══╝██╔═════██╗██╔═════██╗██║
██╔═██╔═██║  ╚═██╔═╝             ██║    ██║     ██║██║     ██║██║
██║ ╚═╝ ██║    ██║               ██║    ██║     ██║██║     ██║██║
██║     ██║    ██║               ██║    ╚═██████╔═╝╚═██████╔═╝██████████╗
╚═╝     ╚═╝    ╚═╝               ╚═╝      ╚═════╝    ╚═════╝  ╚═════════╝

               ╭─────────╮
               │ Browser │
               ╰─────────╯
                    │
                    ▼
                 ╭─────╮
                 │ API │
                 ╰─────╯
                    │
      ┌─────────────┼───────────┐
      ▼             ▼           ▼
╭───────────╮   ╭───────╮   ╭───────╮
│ Postgres  │   │ Redis │   │ Queue │
╰───────────╯   ╰───────╯   ╰───────╯
      │             │           │
      └─────────────┼───────────┘
                    ▼
               ╭─────────╮
               │ Worker  │
               ╰─────────╯
```

## Good to know

- Most pieces are braille dots, which show far more detail in the same space. 42 pictures also come in plain ASCII letters: add `--plain`.
- Pieces marked "light" are drawn for light text on a dark ground. On white they look like a photo negative; "ink" pieces are right on both.
- Not made for photographs, vector logos, or big diagrams. For those, use an image, or [Mermaid](https://mermaid.js.org).

## Where the art comes from

Old engravings, paintings and space photographs that are in the public domain or CC0, from The Met, the Art Institute of Chicago, the Cleveland Museum of Art, Wellcome Collection, NASA and Wikimedia Commons. Each picture was picked by eye, cut out and set in dots by a program. The source of each piece is in [index.json](skills/ascii-art/art/index.json).

Art: CC0, use it for anything. Code: MIT. Made with Claude Code.

Want this moving on your desktop? See [Glyphflight](https://github.com/Dukotah/glyphflight), animated ASCII wallpapers.
