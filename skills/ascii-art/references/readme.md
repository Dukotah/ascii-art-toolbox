# ASCII art in a GitHub README

**Picture banner.** `svg` writes `NAME-dark.svg` and `NAME-light.svg`. GitHub follows the reader's theme with this, which the command prints for you:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Project name" src="assets/banner-light.svg" width="100%">
</picture>
```

- Commit both files. Use a path relative to the README. PyPI and npm pages do not know relative paths: there use a full `https://raw.githubusercontent.com/OWNER/REPO/main/assets/banner-dark.svg`.
- Keep the alt text; it is what screen readers and search engines get.
- A slow shine passes over the letters; `--still` leaves it out. It stops by itself for people who ask their system for less motion.
- Everything is drawn as dots, so it looks the same without any font.

**Text banner.** Put it in a code block marked `text`, never as bare lines: Markdown eats the spaces.

- Up to about 90 columns shows without scrolling on a laptop, about 40 on a phone.
- GitHub sets lines further apart than a terminal, so solid blocks show thin gaps. `svg` does not have this problem.
- To centre a block: `<div align="center"><pre>` ... `</pre></div>`, and escape `<`, `>` and `&` (`wrap --lang html` does it).

**Do not** put a screen-tall picture above the first sentence that says what the project does.
