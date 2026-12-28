# Big ASCII letters from your text

```
python3 ascii.py banner "My Tool"
python3 ascii.py banner "My Tool" --all
python3 ascii.py banner "My Tool" --style hash --width 60
```

`--all` shows every style. `--width` picks a narrower style when the name would not fit.

- **In a README:** put it in a code block. For something that follows light and dark mode, make a [picture banner](../readme/) instead.
- **In a script or CLI:** `ascii.py banner "My Tool" > title.txt`, then `ascii.py wrap title.txt --lang bash`. See [splash screens](../terminal/).
- **On old Windows consoles, in email or in source that must stay ASCII:** use the styles `hash` or `small`.

Want hundreds of lettering styles? [FIGlet](http://www.figlet.org) and pyfiglet have them. This tool has a few that always line up and need nothing installed but Python.

## The styles
