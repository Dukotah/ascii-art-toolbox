# For agents

**Using this repo to help someone with ASCII art:** read `skills/ascii-art/SKILL.md`. In short: `python3 skills/ascii-art/scripts/ascii.py find WORD`, then `show WORD --width 60`; `svg "Name" --art WORD` for a README banner.

**Changing this repo:**
- `python -m pytest -q` (needs pytest; Pillow for the picture tests).
- After changing art, guides or `ascii.py`: `python tools/site_pages.py` writes `docs/` again. A test fails if you forget.
- `ascii.py` stays one file, Python 3.8, standard library only (Pillow only inside `convert`).
- New art: public domain or CC0 sources only, with credit and link in `index.json`.
- The version is in `ascii.py`, `plugin.json`, `.claude-plugin/plugin.json` and `gemini-extension.json`.
