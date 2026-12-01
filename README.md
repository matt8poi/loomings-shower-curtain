# Moby-Dick Shower Curtain

Print-ready shower curtain layouts from Herman Melville's *Moby-Dick*, formatted for a 72" × 72" custom shower curtain with extra top margin for grommets and staying well under the 15 MB upload limit.

## 1. Chapter I (*Loomings*) — 3 Columns

![Loomings Preview](preview.png)

- **PNG (6000 × 6000 px, ~2.3 MB):** [`loomings-shower-curtain.png`](https://github.com/matt8poi/loomings-shower-curtain/raw/main/loomings-shower-curtain.png)
- **PDF (vector, 24" × 24", ~63 KB, embedded fonts):** [`loomings-shower-curtain.pdf`](https://github.com/matt8poi/loomings-shower-curtain/raw/main/loomings-shower-curtain.pdf)

## 2. The Entire Novel — 12 Columns (4.8 pt)

All 135 chapters + Etymology, Extracts, and Epilogue (209,146 words / ~1.19M characters) laid out on a 72" × 72" square at **4.8 pt** (~1.2 mm cap height).

![Full Novel Preview](full_novel_preview.png)

- **PDF (vector, 72" × 72", ~2.8 MB, embedded fonts):** [`moby-dick-full-novel-curtain.pdf`](https://github.com/matt8poi/loomings-shower-curtain/raw/main/moby-dick-full-novel-curtain.pdf)

## Regenerating / Customizing

Edit `build.py` (Chapter I) or `build_full_novel.py` (full novel; uses the [Standard Ebooks *Moby-Dick*](https://github.com/standardebooks/herman-melville_moby-dick) XHTML source in `src-full/`), then run:

```bash
python3 build.py 14.9 1.31 --full
# or
python3 build_full_novel.py 4.8 1.17 12
```

Requires Python 3, `google-chrome` (headless), and `pdftoppm` (`poppler-utils`).

## Credits & Licenses

- Text: *Moby-Dick; or, The Whale* by Herman Melville (1851), public domain (full-novel source from [Standard Ebooks](https://github.com/standardebooks/herman-melville_moby-dick)).
- Font: [Libre Baskerville](https://github.com/impallari/Libre-Baskerville) (SIL Open Font License, see `fonts/OFL.txt`).
