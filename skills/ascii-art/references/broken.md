# Why ASCII art looks broken

Run `ascii.py check FILE` first. It reports tabs, lines that are too wide, characters of uncertain width and crooked boxes, with line numbers.

| What you see | Why | Cure |
|---|---|---|
| Slanted, squeezed | Font is not monospaced | Code block, `<pre>`, or a monospaced font |
| Left side collapsed | Markdown or HTML ate the spaces | Code block or `<pre>` |
| One line pushed right | An emoji, a tab or a Chinese, Japanese or Korean character | Remove it, or keep it at the end of the line |
| Backslashes missing | They were read as escapes in source code | `ascii.py wrap FILE --lang ...` |
| Squares or `?` | The font lacks the characters, or an old Windows console | `--plain`, `--style hash` |
| Dots picture sheared | Something replaced empty braille cells by spaces | Copy again from the file; do not trim or reformat |
| Looks like a negative | Made for a dark ground, shown on white | A piece marked "ink", or `svg`, or `convert --invert` |
| Thin gaps between blocks | Line spacing above 1 | CSS `line-height: 1`, or `svg` |
| Too tall or too flat | Different line spacing | Normal; characters are about twice as tall as wide |
| Wrapped into rubble | Wider than the window | A smaller `--width` |

`check --fix` straightens simple boxes and replaces tabs. Boxes side by side and tables with inner columns are reported, not changed: make those again with `table` or `flow`.

Discord: triple backticks; 2,000 characters a message, so about 50 columns of dots. Slack: triple backticks, and turn off "smart" quotes. Email: use `--plain`, most mail programs show plain text in a proportional font.
