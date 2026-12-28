# ASCII art for AI agents

Language models write ASCII art one character at a time and cannot see the result, so pictures and big letters often come out lopsided. This toolbox gives an agent finished art to take and a script that draws banners, boxes and diagrams for it.

## Install the skill

Codex, Cursor, Copilot, Claude Code and other agents that read skills:

```
npx skills add Dukotah/ascii-art-toolbox
```

Claude Code, as a plugin:

```
/plugin marketplace add Dukotah/ascii-art-toolbox
/plugin install ascii-art@ascii-art-toolbox
```

Gemini CLI:

```
gemini extensions install https://github.com/Dukotah/ascii-art-toolbox
```

Any MCP client: clone the repo and add `python3 /path/to/ascii-art-toolbox/mcp_server.py` as a stdio server. Its tools find art, return a piece, make text banners and README banners, lay out boxes and diagrams, and check art for mistakes.

## What to ask for

- "Make an ASCII art banner for my GitHub README"
- "Show me ASCII art of a dragon, 60 characters wide"
- "Add a splash screen to my command line tool"
- "Print a skull when the build fails"
- "Turn logo.png into something I can show in a terminal"
- "Why does this ASCII diagram look crooked?"

## Without installing anything

An agent that can fetch web pages can read [index.json](../index.json), pick a piece by `subject` and `width`, and fetch its text file from GitHub. [llms.txt](../llms.txt) has the addresses. The art is CC0, so it can go into any project.

## What it is not for

Photographs, vector logos, image generation and large diagrams. An image or [Mermaid](https://mermaid.js.org) is better for those. The library has a fixed set of subjects; for anything else, `convert` turns a picture you have into text.
