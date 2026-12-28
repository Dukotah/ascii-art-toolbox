<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="ASCII art toolbox: finished art, README banners and text tools" src="assets/banner-light.svg" width="100%">
</picture>

**A free ASCII art library, README banner generator and text diagram tool, made for AI agents and for people.** 308 finished pieces of 75 subjects to copy and paste, banners for your GitHub README that follow light and dark mode, big text letters, image to ASCII, boxes, tables, flow diagrams and spinners. It works as a skill for Claude Code, Codex, Cursor and other agents, as an MCP server, or as one Python file with nothing to install.

AI models are bad at drawing ASCII art: they write it one character at a time and cannot see it. With this skill your agent takes finished art instead. Install it once, then just ask:

> "Make an ASCII art banner for my GitHub repo" · "ASCII art of a wolf" · "Give my CLI a splash screen" · "Print a skull when the build fails" · "Turn my logo into ASCII" · "Why does my ASCII diagram look crooked?"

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

**No agent**: [browse and copy on the web](https://labs.copperbaytech.com/ascii-art-toolbox/), or run the script yourself.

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

## ASCII art by subject

Every name opens a page with all sizes and a copy button.

<!-- subjects -->
[anteater](https://labs.copperbaytech.com/ascii-art-toolbox/art/anteater/), [astronaut](https://labs.copperbaytech.com/ascii-art-toolbox/art/astronaut/), [bat](https://labs.copperbaytech.com/ascii-art-toolbox/art/bat/), [bear](https://labs.copperbaytech.com/ascii-art-toolbox/art/bear/), [beetle](https://labs.copperbaytech.com/ascii-art-toolbox/art/beetle/), [bison](https://labs.copperbaytech.com/ascii-art-toolbox/art/bison/), [buddha](https://labs.copperbaytech.com/ascii-art-toolbox/art/buddha/), [butterfly](https://labs.copperbaytech.com/ascii-art-toolbox/art/butterfly/), [cactus](https://labs.copperbaytech.com/ascii-art-toolbox/art/cactus/), [camel](https://labs.copperbaytech.com/ascii-art-toolbox/art/camel/), [cat](https://labs.copperbaytech.com/ascii-art-toolbox/art/cat/), [cheetah](https://labs.copperbaytech.com/ascii-art-toolbox/art/cheetah/), [cow](https://labs.copperbaytech.com/ascii-art-toolbox/art/cow/), [crab](https://labs.copperbaytech.com/ascii-art-toolbox/art/crab/), [crocodile](https://labs.copperbaytech.com/ascii-art-toolbox/art/crocodile/), [deer](https://labs.copperbaytech.com/ascii-art-toolbox/art/deer/), [dog](https://labs.copperbaytech.com/ascii-art-toolbox/art/dog/), [dragon](https://labs.copperbaytech.com/ascii-art-toolbox/art/dragon/), [dragonfly](https://labs.copperbaytech.com/ascii-art-toolbox/art/dragonfly/), [duck](https://labs.copperbaytech.com/ascii-art-toolbox/art/duck/), [eagle](https://labs.copperbaytech.com/ascii-art-toolbox/art/eagle/), [earth](https://labs.copperbaytech.com/ascii-art-toolbox/art/earth/), [elephant](https://labs.copperbaytech.com/ascii-art-toolbox/art/elephant/), [eye](https://labs.copperbaytech.com/ascii-art-toolbox/art/eye/), [fish](https://labs.copperbaytech.com/ascii-art-toolbox/art/fish/), [fox](https://labs.copperbaytech.com/ascii-art-toolbox/art/fox/), [frog](https://labs.copperbaytech.com/ascii-art-toolbox/art/frog/), [giraffe](https://labs.copperbaytech.com/ascii-art-toolbox/art/giraffe/), [goat](https://labs.copperbaytech.com/ascii-art-toolbox/art/goat/), [gorilla](https://labs.copperbaytech.com/ascii-art-toolbox/art/gorilla/), [griffin](https://labs.copperbaytech.com/ascii-art-toolbox/art/griffin/), [hippo](https://labs.copperbaytech.com/ascii-art-toolbox/art/hippo/), [horse](https://labs.copperbaytech.com/ascii-art-toolbox/art/horse/), [hot air balloon](https://labs.copperbaytech.com/ascii-art-toolbox/art/hot-air-balloon/), [kangaroo](https://labs.copperbaytech.com/ascii-art-toolbox/art/kangaroo/), [lighthouse](https://labs.copperbaytech.com/ascii-art-toolbox/art/lighthouse/), [lion](https://labs.copperbaytech.com/ascii-art-toolbox/art/lion/), [llama](https://labs.copperbaytech.com/ascii-art-toolbox/art/llama/), [medusa](https://labs.copperbaytech.com/ascii-art-toolbox/art/medusa/), [moon](https://labs.copperbaytech.com/ascii-art-toolbox/art/moon/), [moth](https://labs.copperbaytech.com/ascii-art-toolbox/art/moth/), [motorcycle](https://labs.copperbaytech.com/ascii-art-toolbox/art/motorcycle/), [mountain](https://labs.copperbaytech.com/ascii-art-toolbox/art/mountain/), [mushroom](https://labs.copperbaytech.com/ascii-art-toolbox/art/mushroom/), [narwhal](https://labs.copperbaytech.com/ascii-art-toolbox/art/narwhal/), [ostrich](https://labs.copperbaytech.com/ascii-art-toolbox/art/ostrich/), [owl](https://labs.copperbaytech.com/ascii-art-toolbox/art/owl/), [padlock](https://labs.copperbaytech.com/ascii-art-toolbox/art/padlock/), [penguin](https://labs.copperbaytech.com/ascii-art-toolbox/art/penguin/), [phoenix](https://labs.copperbaytech.com/ascii-art-toolbox/art/phoenix/), [rabbit](https://labs.copperbaytech.com/ascii-art-toolbox/art/rabbit/), [raven](https://labs.copperbaytech.com/ascii-art-toolbox/art/raven/), [rhino](https://labs.copperbaytech.com/ascii-art-toolbox/art/rhino/), [rocket](https://labs.copperbaytech.com/ascii-art-toolbox/art/rocket/), [rose](https://labs.copperbaytech.com/ascii-art-toolbox/art/rose/), [samurai](https://labs.copperbaytech.com/ascii-art-toolbox/art/samurai/), [saturn](https://labs.copperbaytech.com/ascii-art-toolbox/art/saturn/), [shell](https://labs.copperbaytech.com/ascii-art-toolbox/art/shell/), [ship](https://labs.copperbaytech.com/ascii-art-toolbox/art/ship/), [skeleton](https://labs.copperbaytech.com/ascii-art-toolbox/art/skeleton/), [skull](https://labs.copperbaytech.com/ascii-art-toolbox/art/skull/), [snake](https://labs.copperbaytech.com/ascii-art-toolbox/art/snake/), [sphinx](https://labs.copperbaytech.com/ascii-art-toolbox/art/sphinx/), [swan](https://labs.copperbaytech.com/ascii-art-toolbox/art/swan/), [tiger](https://labs.copperbaytech.com/ascii-art-toolbox/art/tiger/), [toucan](https://labs.copperbaytech.com/ascii-art-toolbox/art/toucan/), [train](https://labs.copperbaytech.com/ascii-art-toolbox/art/train/), [tree](https://labs.copperbaytech.com/ascii-art-toolbox/art/tree/), [tulip](https://labs.copperbaytech.com/ascii-art-toolbox/art/tulip/), [turtle](https://labs.copperbaytech.com/ascii-art-toolbox/art/turtle/), [unicorn](https://labs.copperbaytech.com/ascii-art-toolbox/art/unicorn/), [vase](https://labs.copperbaytech.com/ascii-art-toolbox/art/vase/), [whale](https://labs.copperbaytech.com/ascii-art-toolbox/art/whale/), [windmill](https://labs.copperbaytech.com/ascii-art-toolbox/art/windmill/), [wolf](https://labs.copperbaytech.com/ascii-art-toolbox/art/wolf/)
<!-- end -->

By theme: [space](https://labs.copperbaytech.com/ascii-art-toolbox/space/), [animals](https://labs.copperbaytech.com/ascii-art-toolbox/animals/), [sea](https://labs.copperbaytech.com/ascii-art-toolbox/sea/), [fantasy](https://labs.copperbaytech.com/ascii-art-toolbox/fantasy/), [Halloween](https://labs.copperbaytech.com/ascii-art-toolbox/halloween/), [plants](https://labs.copperbaytech.com/ascii-art-toolbox/plants/), and [animals for Python, Rust, Linux and Docker projects](https://labs.copperbaytech.com/ascii-art-toolbox/mascots/).

## Common questions

**How do I add ASCII art to a GitHub README?** For plain text, use a code block, or Markdown eats the spaces. For a banner that follows light and dark mode, run `ascii.py svg` and paste the lines it prints. [Full guide](https://labs.copperbaytech.com/ascii-art-toolbox/readme/).

**How do I show ASCII art when my CLI starts?** `ascii.py banner "My Tool" > title.txt`, then `ascii.py wrap title.txt --lang python` (or js, go, rust, c, bash) gives code with everything escaped. [Full guide](https://labs.copperbaytech.com/ascii-art-toolbox/terminal/).

**How do I turn an image into ASCII art?** `ascii.py convert picture.png --width 60`. [What makes a picture work](https://labs.copperbaytech.com/ascii-art-toolbox/image-to-ascii/).

**Why does my ASCII art look broken?** Usually a font that is not monospaced, eaten spaces, or an emoji in the line. `ascii.py check FILE` finds the spot. [All causes and cures](https://labs.copperbaytech.com/ascii-art-toolbox/broken/).

**Can an agent use the art without installing anything?** Yes: read [index.json](skills/ascii-art/art/index.json) and fetch the file it names. [llms.txt](https://labs.copperbaytech.com/ascii-art-toolbox/llms.txt) explains how.

**Can I use the art in a commercial project?** Yes. It is CC0, no credit needed.

## Good to know

- Most pieces are braille dots, which show far more detail in the same space. 42 pictures also come in plain ASCII letters: add `--plain`.
- Pieces marked "light" are drawn for light text on a dark ground. On white they look like a photo negative; "ink" pieces are right on both.
- Not made for photographs, vector logos, or big diagrams. For those, use an image, or [Mermaid](https://mermaid.js.org).

## Where the art comes from

Old engravings, paintings and space photographs that are in the public domain or CC0, from The Met, the Art Institute of Chicago, the Cleveland Museum of Art, Wellcome Collection, NASA and Wikimedia Commons. Each picture was picked by eye, cut out and set in dots by a program. The source of each piece is in [index.json](skills/ascii-art/art/index.json).

Art: CC0, use it for anything. Code: MIT. Made with Claude Code.

Want this moving on your desktop? See [Glyphflight](https://github.com/Dukotah/glyphflight), animated ASCII wallpapers.
