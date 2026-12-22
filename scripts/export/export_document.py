"""Export a Markdown document (for example a requirements file) to Word (.docx) or PDF with provenance metadata.

The Markdown file stays the source of truth. The export is a derived, read-only representation.
Only one format is produced per run; choose it with --format, or answer the prompt when run interactively.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
from dataclasses import dataclass, field
from html import escape
from pathlib import Path

EXPORT_DIR = Path(__file__).resolve().parent
ROOT = EXPORT_DIR.parents[1]
if str(EXPORT_DIR) not in sys.path:
    sys.path.insert(0, str(EXPORT_DIR))

from export_artifact import git_revision, now_iso  # noqa: E402

FORMATS = ("docx", "pdf")
HEADER_FILL = "002060"  # same title-row color as the XLSX exports (shared/standards/Export.md)


# --------------------------------------------------------------------------------------
# Markdown model
# --------------------------------------------------------------------------------------
@dataclass
class Span:
    text: str = ""
    bold: bool = False
    italic: bool = False
    code: bool = False
    href: str | None = None
    br: bool = False


@dataclass
class Block:
    kind: str  # heading | paragraph | table | list | quote | code | hr
    level: int = 0
    inline: list[Span] = field(default_factory=list)  # heading / paragraph
    lines: list[list[Span]] = field(default_factory=list)  # quote lines
    raw_lines: list[str] = field(default_factory=list)  # code
    headers: list[list[Span]] = field(default_factory=list)
    rows: list[list[list[Span]]] = field(default_factory=list)
    items: list[tuple[int, str, list[Span]]] = field(default_factory=list)  # (depth, marker, spans)


INLINE_RE = re.compile(
    r"(`[^`]+`"
    r"|\*\*[^*]+?\*\*"
    r"|(?<![\w*])\*[^*\s](?:[^*]*[^*\s])?\*(?![\w*])"
    r"|\[[^\]]+\]\([^)\s]+\)"
    r"|<br\s*/?>)",
    re.I,
)


def parse_inline(text: str, bold: bool = False, italic: bool = False) -> list[Span]:
    spans: list[Span] = []
    pos = 0
    for match in INLINE_RE.finditer(text):
        if match.start() > pos:
            spans.append(Span(text[pos:match.start()], bold=bold, italic=italic))
        token = match.group(0)
        if token.lower().startswith("<br"):
            spans.append(Span(br=True))
        elif token.startswith("`"):
            spans.append(Span(token[1:-1], bold=bold, italic=italic, code=True))
        elif token.startswith("**"):
            spans.extend(parse_inline(token[2:-2], bold=True, italic=italic))
        elif token.startswith("*"):
            spans.extend(parse_inline(token[1:-1], bold=bold, italic=True))
        else:
            label, url = re.match(r"\[([^\]]+)\]\(([^)\s]+)\)", token).groups()
            for inner in parse_inline(label, bold=bold, italic=italic):
                inner.href = url
                spans.append(inner)
        pos = match.end()
    if pos < len(text):
        spans.append(Span(text[pos:], bold=bold, italic=italic))
    return spans


def plain(spans: list[Span]) -> str:
    return "".join(" " if s.br else s.text for s in spans)


HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
HR_RE = re.compile(r"^\s*([-*_])(\s*\1){2,}\s*$")
FENCE_RE = re.compile(r"^\s*```")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")


def split_row(line: str) -> list[str]:
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|") and not text.endswith("\\|"):
        text = text[:-1]
    cells, current, escaped = [], [], False
    for char in text:
        if char == "|" and not escaped:
            cells.append("".join(current).strip())
            current = []
            continue
        if char == "\\" and not escaped:
            escaped = True
            current.append(char)
            continue
        escaped = False
        current.append(char)
    cells.append("".join(current).strip())
    return [c.replace("\\|", "|") for c in cells]


def starts_block(line: str, nxt: str | None) -> bool:
    return bool(
        HEADING_RE.match(line) or HR_RE.match(line) or FENCE_RE.match(line) or line.lstrip().startswith(">")
        or LIST_RE.match(line) or ("|" in line and nxt is not None and TABLE_SEP_RE.match(nxt))
    )


def parse_markdown(text: str) -> list[Block]:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    blocks: list[Block] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        nxt = lines[i + 1] if i + 1 < len(lines) else None
        if not line.strip():
            i += 1
        elif FENCE_RE.match(line):
            i += 1
            code: list[str] = []
            while i < len(lines) and not FENCE_RE.match(lines[i]):
                code.append(lines[i])
                i += 1
            i += 1
            blocks.append(Block("code", raw_lines=code))
        elif HEADING_RE.match(line):
            m = HEADING_RE.match(line)
            blocks.append(Block("heading", level=len(m.group(1)), inline=parse_inline(m.group(2))))
            i += 1
        elif HR_RE.match(line):
            blocks.append(Block("hr"))
            i += 1
        elif "|" in line and nxt is not None and TABLE_SEP_RE.match(nxt):
            headers = [parse_inline(c) for c in split_row(line)]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip() and "|" in lines[i]:
                cells = [parse_inline(c) for c in split_row(lines[i])]
                cells = (cells + [[] for _ in headers])[: len(headers)]
                rows.append(cells)
                i += 1
            blocks.append(Block("table", headers=headers, rows=rows))
        elif line.lstrip().startswith(">"):
            quote = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                quote.append(parse_inline(lines[i].lstrip()[1:].strip()))
                i += 1
            blocks.append(Block("quote", lines=quote))
        elif LIST_RE.match(line):
            items: list[tuple[int, str, list[Span]]] = []
            while i < len(lines) and lines[i].strip():
                m = LIST_RE.match(lines[i])
                if m:
                    depth = len(m.group(1).replace("\t", "    ")) // 2
                    items.append([depth, m.group(2), m.group(3)])
                elif lines[i].startswith(" ") and items:
                    items[-1][2] += " " + lines[i].strip()
                else:
                    break
                i += 1
            blocks.append(Block("list", items=[(d, mk, parse_inline(t)) for d, mk, t in items]))
        else:
            para = [line.strip()]
            i += 1
            while i < len(lines) and lines[i].strip():
                following = lines[i + 1] if i + 1 < len(lines) else None
                if starts_block(lines[i], following):
                    break
                para.append(lines[i].strip())
                i += 1
            blocks.append(Block("paragraph", inline=parse_inline(" ".join(para))))
    return blocks


def expected_texts(blocks: list[Block]) -> list[str]:
    """Texts that must survive the export (used for the integrity check)."""
    out: list[str] = []
    for b in blocks:
        if b.kind in ("heading", "paragraph"):
            out.append(plain(b.inline))
        elif b.kind == "quote":
            out.extend(plain(line) for line in b.lines)
        elif b.kind == "code":
            out.extend(b.raw_lines)
        elif b.kind == "table":
            out.extend(plain(c) for c in b.headers)
            for row in b.rows:
                out.extend(plain(c) for c in row)
        elif b.kind == "list":
            out.extend(plain(spans) for _, _, spans in b.items)
    return [t for t in out if t.strip()]


# --------------------------------------------------------------------------------------
# DOCX
# --------------------------------------------------------------------------------------
def _docx_field(run, instruction: str) -> None:
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    for kind, text in (("begin", None), (None, instruction), ("end", None)):
        if kind:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)


def _docx_spans(paragraph, spans: list[Span], size=None, color=None, force_bold=False, force_color=None) -> None:
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from docx.shared import Pt, RGBColor

    for span in spans:
        if span.br:
            paragraph.add_run().add_break()
            continue
        run = paragraph.add_run(span.text)
        run.bold = True if (span.bold or force_bold) else None
        run.italic = True if span.italic else None
        if size:
            run.font.size = Pt(size)
        if span.code:
            run.font.name = "Consolas"
            run._r.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Consolas")
        if force_color:
            run.font.color.rgb = RGBColor.from_string(force_color)
        if span.href and re.match(r"^(https?://|mailto:)", span.href, re.I):
            run.font.underline = True
            run.font.color.rgb = RGBColor.from_string("0563C1")
            link = OxmlElement("w:hyperlink")
            link.set(qn("r:id"), paragraph.part.relate_to(span.href, RT.HYPERLINK, is_external=True))
            paragraph._p.remove(run._r)
            link.append(run._r)
            paragraph._p.append(link)


def _docx_shade(cell, fill: str) -> None:
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    cell._tc.get_or_add_tcPr().append(shd)


def write_docx(blocks: list[Block], output: Path, title: str) -> None:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor

    doc = Document()
    doc.core_properties.title = title
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21.0), Cm(29.7)
    for side in ("left_margin", "right_margin"):
        setattr(section, side, Cm(1.8))
    section.top_margin = section.bottom_margin = Cm(2.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Calibri")
    for level in range(1, 7):
        style = doc.styles[f"Heading {level}"]
        style.font.name = "Calibri"
        style.font.color.rgb = RGBColor.from_string(HEADER_FILL)
        style.font.size = Pt({1: 20, 2: 16, 3: 13}.get(level, 11.5))
        style.element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Calibri")
        rfonts = style.element.rPr.rFonts
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            if rfonts.get(qn(attr)) is not None:
                del rfonts.attrib[qn(attr)]

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for label, instr in (("Page ", "PAGE"), (" / ", "NUMPAGES")):
        footer.add_run(label).font.size = Pt(8)
        _docx_field(footer.add_run(), instr)

    for b in blocks:
        if b.kind == "heading":
            p = doc.add_paragraph(style=f"Heading {min(b.level, 6)}")
            _docx_spans(p, b.inline)
        elif b.kind == "paragraph":
            _docx_spans(doc.add_paragraph(), b.inline)
        elif b.kind == "quote":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            for n, line in enumerate(b.lines):
                if n:
                    p.add_run().add_break()
                _docx_spans(p, line, force_color="6B7280")
        elif b.kind == "code":
            p = doc.add_paragraph()
            run = p.add_run("\n".join(b.raw_lines))
            run.font.name = "Consolas"
            run.font.size = Pt(9)
            p.paragraph_format.left_indent = Cm(0.4)
        elif b.kind == "hr":
            p = doc.add_paragraph()
            border = OxmlElement("w:pBdr")
            bottom = OxmlElement("w:bottom")
            for k, v in (("val", "single"), ("sz", "6"), ("space", "1"), ("color", "BBBBBB")):
                bottom.set(qn(f"w:{k}"), v)
            border.append(bottom)
            p._p.get_or_add_pPr().append(border)
        elif b.kind == "list":
            counters: dict[int, int] = {}
            for depth, marker, spans in b.items:
                for deeper in [d for d in counters if d > depth]:
                    del counters[deeper]
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.6 + 0.6 * depth)
                p.paragraph_format.first_line_indent = Cm(-0.5)
                p.paragraph_format.space_after = Pt(2)
                if marker[0].isdigit():
                    counters[depth] = counters.get(depth, 0) + 1
                    p.add_run(f"{counters[depth]}.\t")
                else:
                    p.add_run("\u2022\t")
                _docx_spans(p, spans)
        elif b.kind == "table":
            cols = len(b.headers)
            table = doc.add_table(rows=1, cols=cols)
            table.style = "Table Grid"
            table.autofit = True
            header_row = table.rows[0]
            trpr = header_row._tr.get_or_add_trPr()
            repeat = OxmlElement("w:tblHeader")
            repeat.set(qn("w:val"), "true")
            trpr.append(repeat)
            for cell, spans in zip(header_row.cells, b.headers):
                _docx_shade(cell, HEADER_FILL)
                _docx_spans(cell.paragraphs[0], spans, size=9, force_bold=True, force_color="FFFFFF")
            for row in b.rows:
                new = table.add_row()
                cant_split = OxmlElement("w:cantSplit")
                new._tr.get_or_add_trPr().append(cant_split)
                for cell, spans in zip(new.cells, row):
                    _docx_spans(cell.paragraphs[0], spans, size=9)
            doc.add_paragraph()
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)


def read_docx_text(path: Path) -> str:
    from docx import Document

    doc = Document(path)
    parts = [p.text for p in doc.paragraphs]
    for table in doc.tables:
        for row in table.rows:
            parts.extend(cell.text for cell in row.cells)
    return "\n".join(parts)


# --------------------------------------------------------------------------------------
# PDF
# --------------------------------------------------------------------------------------
FONT_CANDIDATES = [
    # (regular, bold, italic) - first set found wins. All sets cover Vietnamese.
    ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/segoeuii.ttf"),
    ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/ariali.ttf"),
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Italic.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"),
    ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"),
    ("/usr/share/fonts/TTF/DejaVuSans.ttf", "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", "/usr/share/fonts/TTF/DejaVuSans-Oblique.ttf"),
]
MONO_CANDIDATES = [
    "C:/Windows/Fonts/consola.ttf",
    "/System/Library/Fonts/Supplemental/Courier New.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/TTF/DejaVuSansMono.ttf",
]


def find_fonts(custom: str | None) -> tuple[Path, Path, Path, Path | None]:
    if custom:
        regular = Path(custom)
        if not regular.is_file():
            raise FileNotFoundError(f"--font not found: {regular}")
        return regular, regular, regular, None
    for regular, bold, italic in FONT_CANDIDATES:
        paths = [Path(p) for p in (regular, bold, italic)]
        if all(p.is_file() for p in paths):
            mono = next((Path(p) for p in MONO_CANDIDATES if Path(p).is_file()), None)
            return paths[0], paths[1], paths[2], mono
    raise RuntimeError("No Unicode TrueType font found for PDF export; pass --font <path-to-.ttf> (must cover Vietnamese).")


def _html_spans(spans: list[Span]) -> str:
    out = []
    for s in spans:
        if s.br:
            out.append("<br/>")
            continue
        text = escape(s.text)
        if s.code:
            text = f'<span class="mono">{text}</span>'
        if s.bold:
            text = f"<b>{text}</b>"
        if s.italic:
            text = f"<i>{text}</i>"
        if s.href and re.match(r"^(https?://|mailto:)", s.href, re.I):
            text = f'<a href="{escape(s.href, quote=True)}">{text}</a>'
        out.append(text)
    return "".join(out)


def _column_widths(table: Block) -> list[str]:
    """Give short columns (IDs, statuses) a fixed width so they do not wrap; long columns share the rest."""
    widths: list[str] = []
    for col in range(len(table.headers)):
        longest = max([len(plain(table.headers[col]))] + [len(plain(r[col])) for r in table.rows])
        widths.append(f' style="width:{min(int(longest * 5.8) + 16, 100)}pt"' if longest <= 14 else "")
    return widths


def build_html(blocks: list[Block]) -> str:
    out: list[str] = []
    for b in blocks:
        if b.kind == "heading":
            out.append(f"<h{min(b.level, 6)}>{_html_spans(b.inline)}</h{min(b.level, 6)}>")
        elif b.kind == "paragraph":
            out.append(f"<p>{_html_spans(b.inline)}</p>")
        elif b.kind == "quote":
            out.append('<p class="quote">' + "<br/>".join(_html_spans(line) for line in b.lines) + "</p>")
        elif b.kind == "code":
            out.append('<p class="code">' + "<br/>".join(escape(line) or "&nbsp;" for line in b.raw_lines) + "</p>")
        elif b.kind == "hr":
            out.append('<p class="rule">&nbsp;</p>')
        elif b.kind == "list":
            counters: dict[int, int] = {}
            for depth, marker, spans in b.items:
                for deeper in [d for d in counters if d > depth]:
                    del counters[deeper]
                if marker[0].isdigit():
                    counters[depth] = counters.get(depth, 0) + 1
                    bullet = f"{counters[depth]}."
                else:
                    bullet = "\u2022"
                indent = 14 + 14 * depth
                out.append(f'<p class="li" style="margin-left:{indent}pt">{bullet}&nbsp;{_html_spans(spans)}</p>')
        elif b.kind == "table":
            widths = _column_widths(b)
            rows = ['<table cellpadding="4" cellspacing="0" width="100%" style="width:100%">']
            rows.append(
                "<tr>" + "".join(
                    f'<th bgcolor="#{HEADER_FILL}"{w}>{_html_spans(c)}</th>' for c, w in zip(b.headers, widths)
                ) + "</tr>"
            )
            for row in b.rows:
                rows.append("<tr>" + "".join(f"<td{w}>{_html_spans(c)}</td>" for c, w in zip(row, widths)) + "</tr>")
            rows.append("</table>")
            out.append("".join(rows))
            # A spacer paragraph directly after a full-width table makes PyMuPDF Story
            # overflow the page and stop early, so the gap is emitted as its own element.
            out.append('<p class="gap">&nbsp;</p>')
    return "\n".join(out)


def write_pdf(blocks: list[Block], output: Path, title: str, font_path: str | None) -> None:
    import pymupdf

    regular, bold, italic, mono = find_fonts(font_path)
    archive = pymupdf.Archive()
    archive.add(regular.read_bytes(), "docsans.ttf")
    archive.add(bold.read_bytes(), "docsans-b.ttf")
    archive.add(italic.read_bytes(), "docsans-i.ttf")
    mono_family = "DocSans"
    if mono:
        archive.add(mono.read_bytes(), "docmono.ttf")
        mono_family = "DocMono"
    css = f"""
    @font-face {{ font-family: DocSans; src: url(docsans.ttf); }}
    @font-face {{ font-family: DocSans; font-weight: bold; src: url(docsans-b.ttf); }}
    @font-face {{ font-family: DocSans; font-style: italic; src: url(docsans-i.ttf); }}
    {"@font-face { font-family: DocMono; src: url(docmono.ttf); }" if mono else ""}
    body {{ font-family: DocSans; font-size: 10pt; color: #1F2937; }}
    h1 {{ font-size: 20pt; color: #{HEADER_FILL}; margin-top: 4pt; margin-bottom: 8pt; }}
    h2 {{ font-size: 15pt; color: #{HEADER_FILL}; margin-top: 14pt; margin-bottom: 6pt; }}
    h3 {{ font-size: 12.5pt; color: #{HEADER_FILL}; margin-top: 10pt; margin-bottom: 4pt; }}
    h4, h5, h6 {{ font-size: 11pt; color: #{HEADER_FILL}; margin-top: 8pt; margin-bottom: 3pt; }}
    p {{ margin-top: 0pt; margin-bottom: 6pt; }}
    p.li {{ margin-bottom: 2pt; }}
    p.gap {{ font-size: 4pt; margin-bottom: 0pt; }}
    p.quote {{ margin-left: 12pt; color: #6B7280; }}
    p.code, .mono {{ font-family: {mono_family}; font-size: 9pt; }}
    p.rule {{ font-size: 2pt; border-bottom: 1px solid #BBBBBB; }}
    table {{ font-size: 8.5pt; width: 100%; }}
    th {{ color: #FFFFFF; font-weight: bold; text-align: left; }}
    td, th {{ vertical-align: top; border: 0.5pt solid #BBBBBB; }}
    a {{ color: #0563C1; }}
    """
    story = pymupdf.Story(html=build_html(blocks), user_css=css, archive=archive)
    mediabox = pymupdf.paper_rect("a4")
    where = mediabox + (40, 40, -40, -50)
    buffer = io.BytesIO()
    writer = pymupdf.DocumentWriter(buffer)
    more, pages = 1, 0
    while more:
        pages += 1
        if pages > 1000:
            raise RuntimeError("PDF layout did not converge")
        device = writer.begin_page(mediabox)
        more, _ = story.place(where)
        story.draw(device)
        writer.end_page()
    writer.close()

    doc = pymupdf.open("pdf", buffer.getvalue())
    total = doc.page_count
    for number, page in enumerate(doc, start=1):
        page.insert_text(
            (mediabox.width / 2 - 20, mediabox.height - 28), f"Page {number} / {total}",
            fontname="docfont", fontfile=str(regular), fontsize=8, color=(0.42, 0.45, 0.5),
        )
    doc.set_metadata({"title": title, "producer": "QA-AI export_document.py"})
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output, deflate=True, garbage=3)
    doc.close()


def read_pdf_text(path: Path) -> str:
    import pymupdf

    with pymupdf.open(path) as doc:
        # Exclude the page-number footer so it cannot interrupt a paragraph in extraction order.
        return "\n".join(
            page.get_text(clip=pymupdf.Rect(0, 0, page.rect.width, page.rect.height - 45)) for page in doc
        )


# --------------------------------------------------------------------------------------
# Verification, metadata, CLI
# --------------------------------------------------------------------------------------
EXTRACTION_FIXES = str.maketrans({"\u2010": "-", "\u2011": "-", "\u00ad": "-", "\ufd3e": "(", "\ufd3f": ")"})


def squash(text: str) -> str:
    """Whitespace-insensitive form; also undoes PDF extraction substitutions (hyphen variants, mirrored parentheses)."""
    return re.sub(r"\s+", "", text.translate(EXTRACTION_FIXES))


def verify(blocks: list[Block], output: Path, fmt: str) -> int:
    haystack = squash(read_docx_text(output) if fmt == "docx" else read_pdf_text(output))
    texts = expected_texts(blocks)
    missing = [t for t in texts if squash(t) not in haystack]
    if missing:
        preview = "; ".join(m[:60] for m in missing[:5])
        raise RuntimeError(f"export integrity check failed: {len(missing)} of {len(texts)} text item(s) missing, e.g. {preview}")
    return len(texts)


def choose_format() -> str:
    if not sys.stdin.isatty():
        raise SystemExit("ERROR --format is required (docx or pdf) when not running interactively")
    print("Export format:\n  1) Word (.docx)\n  2) PDF (.pdf)")
    try:
        answer = input("Choose 1 or 2: ").strip().lower()
    except EOFError:
        raise SystemExit("ERROR --format is required (docx or pdf) when no answer is given")
    mapping = {"1": "docx", "word": "docx", "docx": "docx", "2": "pdf", "pdf": "pdf"}
    if answer not in mapping:
        raise SystemExit("ERROR choose 1 (Word) or 2 (PDF)")
    return mapping[answer]


def export(source: Path, fmt: str, output: Path | None, font: str | None = None, check: bool = True) -> Path:
    if fmt not in FORMATS:
        raise ValueError(f"unsupported format: {fmt}")
    if not source.is_file():
        raise FileNotFoundError(source)
    raw = source.read_bytes()
    blocks = parse_markdown(raw.decode("utf-8-sig"))
    if not blocks:
        raise ValueError("source document is empty")
    first_heading = next((plain(b.inline) for b in blocks if b.kind == "heading"), source.stem)
    output = output or source.parent / "exports" / f"{source.stem}.{fmt}"
    if output.suffix.lower() != f".{fmt}":
        raise ValueError(f"output extension must be .{fmt}")

    write_docx(blocks, output, first_heading) if fmt == "docx" else write_pdf(blocks, output, first_heading, font)
    verified = verify(blocks, output, fmt) if check else 0

    try:
        source_ref = source.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        source_ref = source.resolve().as_posix()
    metadata = {
        "schema_version": "1.0", "artifact_type": "document", "source_path": source_ref,
        "source_checksum": hashlib.sha256(raw).hexdigest(), "export_path": output.as_posix(),
        "export_format": fmt, "export_profile": "generic", "record_count": len(blocks),
        "exported_at": now_iso(), "framework_revision": git_revision(),
    }
    sidecar = output.with_suffix(output.suffix + ".export.json")
    sidecar.write_text(json.dumps(metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Exported {len(blocks)} block(s) -> {output}")
    if check:
        print(f"Integrity check passed: {verified} text item(s) found in the {fmt.upper()}")
    print(f"Metadata -> {sidecar}")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Markdown source, for example workspace/projects/Demo/Requirement/REQUIREMENTS-FULL.md")
    parser.add_argument("--format", choices=FORMATS, help="docx (Word) or pdf; asked interactively when omitted")
    parser.add_argument("--output", help="Output path; default <source folder>/exports/<name>.<format>")
    parser.add_argument("--font", help="PDF only: path to a Unicode .ttf font (default: Segoe UI / Arial / DejaVu Sans)")
    parser.add_argument("--no-verify", action="store_true", help="Skip the post-export text integrity check")
    args = parser.parse_args()
    fmt = args.format or choose_format()
    try:
        export(Path(args.input), fmt, Path(args.output) if args.output else None, args.font, not args.no_verify)
    except Exception as exc:
        print(f"ERROR {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
