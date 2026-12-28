# Turn an image or logo into ASCII art

```
python3 ascii.py convert logo.png --width 60
python3 ascii.py convert logo.png --width 60 --style letters
```

The first makes braille dots, which hold eight dots per character and show the most detail. The second uses only plain ASCII letters and signs, for places that cannot show dots. `convert` needs Pillow: `pip install pillow`.

## Getting a good result

- **One clear subject.** A logo, a face or an animal on a plain background works. A busy street does not.
- **Cut the background away.** A PNG with a transparent background gives a clean edge.
- **Dark drawing on white?** Add `--invert`, or the background is drawn instead of the picture.
- **Width.** 60 fits any terminal, 80 is the usual limit, 30 suits a phone. Letters need about 80 to show what dots show in 40.
- **Crop first.** Empty space around the subject costs characters.

## Use the result

Save it with `> logo.txt`. To put it in a program, run `ascii.py wrap logo.txt --lang python` (or js, go, rust, c, bash): it takes care of backslashes and quotes. For a README, keep it in a code block, or turn dots into a [picture banner](../readme/) with `ascii.py svg "Name" --art logo.txt`.

No picture at hand? [Browse the finished art](../).
