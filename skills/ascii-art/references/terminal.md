# ASCII art in terminal programs

1. Make it: `ascii.py banner "Tool" --width 60 > banner.txt`, or `show rocket --width 50 > banner.txt`.
2. Put it in the code: `ascii.py wrap banner.txt --lang python` (or js, go, rust, c, bash).
3. Show it politely:
   - only when the output is a terminal (`sys.stdout.isatty()`), not into pipes or logs
   - not with `--quiet`, `--json`, `CI` or `NO_COLOR` set; `NO_COLOR` turns off colour, not the picture
   - on stderr if stdout carries data
   - not when the window is narrower than the art
   - once at start, not for every command

**Colour.** `--color fire` puts 24-bit colour codes around each line. Older terminals show wrong colours or none; keep a version without.

**Windows.** Windows Terminal shows everything. The old console may show `?` or squares for dots and blocks: use `--style hash` for lettering and `--plain` for pictures. In Python, `sys.stdout.reconfigure(encoding="utf-8")` prevents a crash on old code pages.

**Spinner.** `spinner dots` gives `{"interval_ms": 80, "frames": [...]}`. All frames of one spinner have the same width. Write a frame, then `\r`; clear the line at the end; hide the cursor (`\x1b[?25l`) and always bring it back (`\x1b[?25h`), also after Ctrl+C.
