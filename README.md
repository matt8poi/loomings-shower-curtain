# Loomings Shower Curtain

Print-ready 3-column layout of Chapter I (*Loomings*) from Herman Melville's *Moby-Dick*, formatted for a 72" × 72" custom shower curtain.

![Preview](preview.png)

## Downloads

Both files are formatted as a 1:1 square with extra top margin for curtain grommets and stay well under the 15 MB upload limit:

- **PNG (6000 × 6000 px, ~2.3 MB):** [`loomings-shower-curtain.png`](https://github.com/matt8poi/loomings-shower-curtain/raw/main/loomings-shower-curtain.png)
- **PDF (vector, 24" × 24", ~63 KB, embedded fonts):** [`loomings-shower-curtain.pdf`](https://github.com/matt8poi/loomings-shower-curtain/raw/main/loomings-shower-curtain.pdf)

## Regenerating / Customizing

Edit `build.py` to swap the text, font size, or margins, then run:

```bash
python3 build.py 14.9 1.31 --full
```

Requires Python 3, `google-chrome` (headless), and `pdftoppm` (`poppler-utils`).

## Credits & Licenses

- Text: *Moby-Dick; or, The Whale* by Herman Melville (1851), public domain.
- Font: [Libre Baskerville](https://github.com/impallari/Libre-Baskerville) (SIL Open Font License, see `fonts/OFL.txt`).
