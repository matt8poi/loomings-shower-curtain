#!/usr/bin/env python3
"""Generate a print-ready 72"x72" shower curtain PDF containing the entire text of Moby-Dick."""

import html
import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

OUT_DIR = pathlib.Path(__file__).resolve().parent
EPUB_DIR = OUT_DIR / "src-full" / "src" / "epub"
XHTML_NS = "{http://www.w3.org/1999/xhtml}"


def extract_inline_text(elem) -> str:
    """Extract clean normalized plain text from an XHTML element."""
    text = "".join(elem.itertext())
    text = text.replace("\u2060", "")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def build_novel_html(include_frontmatter: bool = True) -> tuple[str, dict]:
    opf = ET.parse(EPUB_DIR / "content.opf").getroot()
    ns = {"opf": "http://www.idpf.org/2007/opf"}
    manifest = {
        item.attrib["id"]: item.attrib["href"]
        for item in opf.findall(".//opf:manifest/opf:item", ns)
    }
    spine = [
        manifest[ref.attrib["idref"]]
        for ref in opf.findall(".//opf:spine/opf:itemref", ns)
    ]

    pattern = (
        r"text/(etymology|extracts|chapter-\d+|epilogue)\.xhtml$"
        if include_frontmatter
        else r"text/(chapter-\d+|epilogue)\.xhtml$"
    )
    files = [h for h in spine if re.match(pattern, h)]

    parts = []
    total_chars = 0
    total_words = 0

    for href in files:
        tree = ET.parse(EPUB_DIR / href).getroot()
        section = tree.find(f".//{XHTML_NS}section")
        if section is None:
            continue

        is_chapter = bool(re.match(r"text/chapter-\d+\.xhtml$", href))

        # Extract heading & optional subtitle cleanly from hgroup / h2
        heading_text = ""
        subtitle_text = ""
        hgroup = section.find(f"{XHTML_NS}hgroup")
        hgroup_children = set()
        if hgroup is not None:
            hgroup_children = set(hgroup.iter())
            bits = [extract_inline_text(child) for child in hgroup]
            bits = [b for b in bits if b]
            if is_chapter and len(bits) >= 2:
                heading_text = f"CHAPTER {bits[0]}. {bits[1]}."
            elif len(bits) >= 2:
                heading_text = f"{bits[0]}."
                subtitle_text = bits[1]
            elif bits:
                heading_text = f"{bits[0]}."
        else:
            h2 = section.find(f".//{XHTML_NS}h2")
            if h2 is not None:
                heading_text = f"{extract_inline_text(h2)}."

        # Gather body paragraphs (excluding anything inside hgroup)
        paras = []
        for elem in section.iter():
            if elem in hgroup_children:
                continue
            tag = elem.tag.replace(XHTML_NS, "")
            if tag == "p":
                t = extract_inline_text(elem)
                if t:
                    paras.append(t)

        if heading_text:
            total_chars += len(heading_text)
            total_words += len(heading_text.split())
            parts.append(f'<div class="ch">{html.escape(heading_text)}</div>')
        if subtitle_text:
            total_chars += len(subtitle_text)
            total_words += len(subtitle_text.split())
            parts.append(f'<div class="sub">{html.escape(subtitle_text)}</div>')

        for idx, p in enumerate(paras):
            total_chars += len(p)
            total_words += len(p.split())
            cls = ' class="first"' if idx == 0 else ""
            parts.append(f"<p{cls}>{html.escape(p)}</p>")

    stats = {
        "sections": len(files),
        "chars": total_chars,
        "words": total_words,
    }
    return "\n".join(parts), stats


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moby-Dick; or, The Whale — Complete Novel</title>
<style>
  @font-face {{
    font-family: "CurtainSerif";
    src: url("fonts/LibreBaskerville-Regular.ttf") format("truetype");
    font-weight: 400;
    font-style: normal;
  }}
  @font-face {{
    font-family: "CurtainSerif";
    src: url("fonts/LibreBaskerville-Bold.ttf") format("truetype");
    font-weight: 700;
    font-style: normal;
  }}
  @font-face {{
    font-family: "CurtainSerif";
    src: url("fonts/LibreBaskerville-Italic.ttf") format("truetype");
    font-weight: 400;
    font-style: italic;
  }}

  @page {{
    size: 72in 72in;
    margin: 0;
  }}

  * {{
    box-sizing: border-box;
  }}

  html, body {{
    margin: 0;
    padding: 0;
    width: 72in;
    height: 72in;
    background: #ffffff;
    color: #000000;
    font-family: "CurtainSerif", serif;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  .page {{
    width: 72in;
    height: 72in;
    padding: 5.8in 2.4in 2.4in 2.4in;
    overflow: hidden;
  }}

  header {{
    text-align: center;
    padding-bottom: 0.55in;
    border-bottom: 5pt solid #000000;
    margin-bottom: 0.75in;
  }}

  .kicker {{
    font-size: 42pt;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    margin: 0 0 0.32in 0;
    font-weight: 400;
  }}

  h1 {{
    font-size: 120pt;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    font-weight: 700;
    margin: 0;
    line-height: 1.05;
  }}

  .columns {{
    width: 100%;
    column-count: {cols};
    column-gap: 0.36in;
    column-fill: balance;
    font-size: {font_size}pt;
    line-height: {line_height};
    text-align: justify;
    hyphens: auto;
    -webkit-hyphens: auto;
  }}

  .ch {{
    font-weight: 700;
    text-align: center;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin: 0.55em 0 0.2em 0;
    font-size: 1.05em;
    break-after: avoid;
  }}

  .sub {{
    font-style: italic;
    text-align: center;
    margin: 0 0 0.25em 0;
    font-size: 0.95em;
    break-after: avoid;
  }}

  .columns p {{
    margin: 0;
    text-indent: 1.2em;
  }}

  .columns p.first {{
    text-indent: 0;
  }}
</style>
</head>
<body>
  <div class="page">
    <header>
      <div class="kicker">HERMAN MELVILLE &middot; COMPLETE TEXT ({words:,} WORDS)</div>
      <h1>MOBY-DICK; OR, THE WHALE.</h1>
    </header>
    <main class="columns">
      {body_html}
    </main>
  </div>
</body>
</html>
"""


def build(font_size: float = 4.9, line_height: float = 1.18, cols: int = 12):
    body_html, stats = build_novel_html(include_frontmatter=True)
    print(f"Loaded {stats['sections']} sections: {stats['words']:,} words, {stats['chars']:,} chars")

    html_path = OUT_DIR / "moby-dick-full.html"
    pdf_path = OUT_DIR / "moby-dick-full-novel-curtain.pdf"
    html_path.write_text(
        HTML_TEMPLATE.format(
            cols=cols,
            font_size=font_size,
            line_height=line_height,
            words=stats["words"],
            body_html=body_html,
        ),
        encoding="utf-8",
    )

    cmd = [
        "google-chrome",
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path.as_uri(),
    ]
    subprocess.run(cmd, check=True)
    print(f"Built {pdf_path} ({pdf_path.stat().st_size:,} bytes)")

    # Whole-curtain preview at 25 DPI (1800x1800 px)
    subprocess.run(
        [
            "pdftoppm",
            "-png",
            "-r",
            "25",
            "-singlefile",
            str(pdf_path),
            str(OUT_DIR / "full_novel_preview"),
        ],
        check=True,
    )

    # Magnified close-up crop of top-left (200 DPI, 6"x6" patch)
    subprocess.run(
        [
            "pdftoppm",
            "-png",
            "-r",
            "200",
            "-x",
            "440",
            "-y",
            "1600",
            "-W",
            "1200",
            "-H",
            "1200",
            "-singlefile",
            str(pdf_path),
            str(OUT_DIR / "full_novel_zoom"),
        ],
        check=True,
    )

    # Magnified close-up crop of bottom-right Epilogue (200 DPI, 6"x6" patch)
    subprocess.run(
        [
            "pdftoppm",
            "-png",
            "-r",
            "200",
            "-x",
            "12800",
            "-y",
            "12800",
            "-W",
            "1200",
            "-H",
            "1200",
            "-singlefile",
            str(pdf_path),
            str(OUT_DIR / "full_novel_end_zoom"),
        ],
        check=True,
    )
    print("Rendered preview + top/bottom zoom crops")


if __name__ == "__main__":
    fs = float(sys.argv[1]) if len(sys.argv) > 1 else 4.8
    lh = float(sys.argv[2]) if len(sys.argv) > 2 else 1.17
    cols = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    build(fs, lh, cols)
