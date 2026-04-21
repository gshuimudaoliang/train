from __future__ import annotations

import argparse
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


FONT_NAME = "仿宋"
BODY_SIZE = Pt(12)
BLACK = RGBColor(0, 0, 0)


def set_run_style(run, font_size=BODY_SIZE, bold=False):
    run.font.name = FONT_NAME
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_NAME)
    run.font.size = font_size
    run.font.bold = bold
    run.font.color.rgb = BLACK


def set_paragraph_format(paragraph, first_line=True):
    fmt = paragraph.paragraph_format
    fmt.space_after = Pt(6)
    fmt.line_spacing = 1.5
    fmt.first_line_indent = Pt(24) if first_line else Pt(0)


def clear_document(document: Document):
    body = document._element.body
    for child in list(body):
        if child.tag != qn("w:sectPr"):
            body.remove(child)


def set_style_if_exists(paragraph, style_name: str):
    try:
        paragraph.style = style_name
        return True
    except KeyError:
        return False


def add_field_run(paragraph, instruction: str):
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")

    run = paragraph.add_run()
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(separate)
    run = paragraph.add_run(" ")
    run._r.append(end)


def enable_update_fields(document: Document):
    settings = document.settings.element
    update = settings.find(qn("w:updateFields"))
    if update is None:
        update = OxmlElement("w:updateFields")
        settings.append(update)
    update.set(qn("w:val"), "true")


def add_cover(document: Document, title_text: str):
    project_name = title_text.replace("技术方案文档", "").strip()
    line1 = f"{project_name}项目" if not project_name.endswith("项目") else project_name
    line2 = "系统建设方案"

    for _ in range(6):
        document.add_paragraph()

    p1 = document.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_style_if_exists(p1, "Title")
    r1 = p1.add_run(line1)
    set_run_style(r1, font_size=Pt(22), bold=False)

    p2 = document.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run(line2)
    set_run_style(r2, font_size=Pt(22), bold=False)

    for _ in range(10):
        document.add_paragraph()


def configure_header_footer(section, header_text: str):
    section.different_first_page_header_footer = False
    header_para = section.header.paragraphs[0]
    header_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    header_para.text = ""
    r = header_para.add_run(header_text)
    set_run_style(r, font_size=Pt(10))

    footer_para = section.footer.paragraphs[0]
    footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer_para.text = ""
    add_field_run(footer_para, " PAGE ")
    for run in footer_para.runs:
        set_run_style(run, font_size=Pt(10))


def add_toc(document: Document):
    heading = document.add_paragraph()
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if not set_style_if_exists(heading, "TOC Heading"):
        set_paragraph_format(heading, first_line=False)
    run = heading.add_run("目录")
    set_run_style(run, font_size=Pt(16), bold=True)

    toc_para = document.add_paragraph()
    set_paragraph_format(toc_para, first_line=False)
    add_field_run(toc_para, r' TOC \\o "1-3" \\h \\z \\u ')
    for run in toc_para.runs:
        set_run_style(run)


def parse_table(lines: list[str], start: int):
    rows = []
    idx = start
    while idx < len(lines):
        line = lines[idx].rstrip()
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
        idx += 1
    return rows, idx


def add_table(document: Document, rows: list[list[str]]):
    if len(rows) < 2:
        return
    header = rows[0]
    body = rows[2:] if len(rows) > 1 and set(rows[1][0].replace("-", "")) == set() else rows[1:]
    table = document.add_table(rows=1, cols=len(header))
    for style_name in ("Table Grid", "Table", "Normal Table"):
        try:
            table.style = style_name
            break
        except KeyError:
            continue

    hdr_cells = table.rows[0].cells
    for i, value in enumerate(header):
        hdr_cells[i].text = value
        for p in hdr_cells[i].paragraphs:
            set_paragraph_format(p, first_line=False)
            for run in p.runs:
                set_run_style(run, bold=True)

    for row in body:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value
            for p in cells[i].paragraphs:
                set_paragraph_format(p, first_line=False)
                for run in p.runs:
                    set_run_style(run)


def add_heading(document: Document, text: str, level: int):
    if level == 2 and document.paragraphs:
        # 一级章节换页，保证目录层级与章节版式更贴合方案文档习惯。
        document.add_page_break()

    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT

    style_map = {1: "Title", 2: "Heading 1", 3: "Heading 2", 4: "Heading 3"}
    if not set_style_if_exists(paragraph, style_map.get(level, "Body Text")):
        set_paragraph_format(paragraph, first_line=False)

    font_size = {1: Pt(22), 2: Pt(16), 3: Pt(14), 4: Pt(12)}.get(level, BODY_SIZE)
    run = paragraph.add_run(text)
    set_run_style(run, font_size=font_size, bold=(level >= 2))


def clean_inline_marks(text: str) -> str:
    text = text.replace("**", "")
    text = text.replace("`", "")
    return text.strip()


def add_normal_paragraph(document: Document, text: str):
    paragraph = document.add_paragraph()
    label_only = text.endswith("：") and len(text) <= 20
    if label_only:
        style_name = "First Paragraph"
        first_line = False
        bold = True
    else:
        style_name = "Body Text"
        first_line = True
        bold = False
    if not set_style_if_exists(paragraph, style_name):
        set_paragraph_format(paragraph, first_line=first_line)
    run = paragraph.add_run(clean_inline_marks(text))
    set_run_style(run, bold=bold)


def add_bullet_paragraph(document: Document, text: str):
    paragraph = document.add_paragraph()
    if not set_style_if_exists(paragraph, "Compact"):
        set_paragraph_format(paragraph, first_line=False)
    run = paragraph.add_run(clean_inline_marks(text))
    set_run_style(run)


def add_image(document: Document, image_path: Path, alt_text: str):
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_format(paragraph, first_line=False)
    run = paragraph.add_run()
    run.add_picture(str(image_path), width=Inches(6.2))

    caption = document.add_paragraph()
    caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if not set_style_if_exists(caption, "Image Caption"):
        set_paragraph_format(caption, first_line=False)
    run = caption.add_run(alt_text)
    set_run_style(run, font_size=Pt(10))


def build_doc(markdown_path: Path, output_path: Path, template_path: Path | None):
    if template_path and template_path.exists():
        document = Document(str(template_path))
        clear_document(document)
    else:
        document = Document()

    enable_update_fields(document)

    lines = markdown_path.read_text(encoding="utf-8").splitlines()
    title_text = markdown_path.stem
    for line in lines:
        if line.strip().startswith("# "):
            title_text = line.strip()[2:].strip()
            break

    first_section = document.sections[0]
    first_section.different_first_page_header_footer = True
    add_cover(document, title_text)

    toc_section = document.add_section(WD_SECTION_START.NEW_PAGE)
    header_text = title_text.replace("文档", "").strip()
    configure_header_footer(toc_section, header_text)
    add_toc(document)
    document.add_page_break()

    idx = 0
    while idx < len(lines):
        line = lines[idx].rstrip()
        stripped = line.strip()

        if not stripped:
            idx += 1
            continue

        heading_match = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if heading_match:
            level = len(heading_match.group(1))
            heading_text = clean_inline_marks(heading_match.group(2))
            if level == 1 and heading_text == title_text:
                idx += 1
                continue
            add_heading(document, heading_text, level)
            idx += 1
            continue

        image_match = re.match(r"^!\[([^\]]*)\]\((.+)\)$", stripped)
        if image_match:
            alt_text = image_match.group(1) or "图示"
            image_path = (markdown_path.parent / image_match.group(2)).resolve()
            if image_path.exists():
                add_image(document, image_path, alt_text)
            else:
                add_normal_paragraph(document, f"[图片缺失] {image_match.group(2)}")
            idx += 1
            continue

        if stripped.startswith("|"):
            rows, idx = parse_table(lines, idx)
            add_table(document, rows)
            continue

        if stripped.startswith("```"):
            idx += 1
            code_lines = []
            while idx < len(lines) and not lines[idx].strip().startswith("```"):
                code_lines.append(lines[idx])
                idx += 1
            add_normal_paragraph(document, "\n".join(code_lines))
            idx += 1
            continue

        if stripped.startswith("- "):
            add_bullet_paragraph(document, stripped)
            idx += 1
            continue

        add_normal_paragraph(document, stripped)
        idx += 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(str(output_path))


def main():
    parser = argparse.ArgumentParser(description="Build docx from markdown tech solution.")
    parser.add_argument("--markdown", required=True, help="Path to markdown file.")
    parser.add_argument("--output", required=True, help="Path to output docx.")
    parser.add_argument("--template", help="Optional docx template path.")
    args = parser.parse_args()

    markdown_path = Path(args.markdown).resolve()
    output_path = Path(args.output).resolve()
    template_path = Path(args.template).resolve() if args.template else None

    build_doc(markdown_path, output_path, template_path)
    print(output_path)


if __name__ == "__main__":
    main()
