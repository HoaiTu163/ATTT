# -*- coding: utf-8 -*-
"""Ham tien ich tao file Word (python-docx) cho bao cao Case study 1.1A."""
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"
ALIGN = {"left": WD_ALIGN_PARAGRAPH.LEFT,
         "center": WD_ALIGN_PARAGRAPH.CENTER,
         "right": WD_ALIGN_PARAGRAPH.RIGHT,
         "justify": WD_ALIGN_PARAGRAPH.JUSTIFY}


# ---------------------------------------------------------------- co ban
def _set_run_font(run, name=FONT, size=None, bold=None, italic=None, color=None):
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color is not None:
        run.font.color.rgb = RGBColor.from_string(color)


def new_document():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin, sec.right_margin = Cm(2.8), Cm(2.0)
    sec.top_margin, sec.bottom_margin = Cm(2.0), Cm(2.0)
    sec.header_distance, sec.footer_distance = Cm(1.0), Cm(1.0)

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(11.5)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = normal.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.15

    for name, size in [("Heading 1", 14), ("Heading 2", 12.5), ("Heading 3", 11.5)]:
        st = doc.styles[name]
        st.font.name = FONT
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.italic = False
        st.font.color.rgb = RGBColor(0, 0, 0)
        rpr = st.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rfonts.set(qn(attr), FONT)
        st.paragraph_format.space_before = Pt(10 if name == "Heading 1" else 8)
        st.paragraph_format.space_after = Pt(4)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.line_spacing = 1.1
    return doc


def add_field(paragraph, code):
    run = paragraph.add_run()
    b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin")
    i = OxmlElement("w:instrText"); i.set(qn("xml:space"), "preserve"); i.text = code
    s = OxmlElement("w:fldChar"); s.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = "1"
    e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), "end")
    for el in (b, i, s, t, e):
        run._r.append(el)
    return run


def setup_header_footer(doc, header_text):
    sec = doc.sections[0]
    sec.different_first_page_header_footer = True

    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = hp.add_run(header_text)
    _set_run_font(r, size=8.5, italic=True, color="595959")

    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("Trang ")
    _set_run_font(r, size=9)
    add_field(fp, "PAGE")
    r = fp.add_run(" / ")
    _set_run_font(r, size=9)
    add_field(fp, "NUMPAGES")


def h(doc, text, level=1):
    p = doc.add_heading(level=level)
    r = p.add_run(text)
    _set_run_font(r, size={1: 14, 2: 12.5, 3: 11.5}[level], bold=True,
                  color="000000")
    return p


def p(doc, text="", size=11.5, bold=False, italic=False, align="justify",
      space_after=4, space_before=0, indent_first=0.0, left_indent=0.0,
      line_spacing=1.15, keep_with_next=False, color=None):
    par = doc.add_paragraph()
    par.alignment = ALIGN[align]
    pf = par.paragraph_format
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    pf.line_spacing = line_spacing
    pf.first_line_indent = Cm(indent_first)
    pf.left_indent = Cm(left_indent)
    pf.keep_with_next = keep_with_next
    if text:
        r = par.add_run(text)
        _set_run_font(r, size=size, bold=bold, italic=italic, color=color)
    return par


def rich(doc, parts, size=11.5, align="justify", space_after=4, indent_first=0.0,
         line_spacing=1.15):
    """parts = [(text, bold, italic), ...]"""
    par = doc.add_paragraph()
    par.alignment = ALIGN[align]
    pf = par.paragraph_format
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing
    pf.first_line_indent = Cm(indent_first)
    for text, bold, italic in parts:
        r = par.add_run(text)
        _set_run_font(r, size=size, bold=bold, italic=italic)
    return par


def bullet(doc, text, size=11.5, level=0, space_after=2):
    par = doc.add_paragraph(style="List Bullet")
    par.alignment = ALIGN["justify"]
    pf = par.paragraph_format
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.12
    pf.left_indent = Cm(0.7 + 0.55 * level)
    pf.first_line_indent = Cm(-0.45)
    r = par.add_run(text)
    _set_run_font(r, size=size)
    return par


def caption(doc, text, before=0, after=3, keep_next=False):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = par.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.keep_with_next = keep_next
    pf.line_spacing = 1.0
    r = par.add_run(text)
    _set_run_font(r, size=9.5, bold=True)
    return par


def note(doc, text, size=9):
    par = doc.add_paragraph()
    par.alignment = ALIGN["justify"]
    pf = par.paragraph_format
    pf.space_before = Pt(2)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.0
    r = par.add_run(text)
    _set_run_font(r, size=size, italic=True, color="404040")
    return par


def page_break(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def add_toc(doc):
    par = doc.add_paragraph()
    run = par.add_run()
    b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin")
    i = OxmlElement("w:instrText"); i.set(qn("xml:space"), "preserve")
    i.text = 'TOC \\o "1-2" \\h \\z \\u'
    s = OxmlElement("w:fldChar"); s.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t")
    t.text = "Mục lục sẽ được cập nhật tự động (chuột phải > Update Field)."
    e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), "end")
    for el in (b, i, s, t, e):
        run._r.append(el)


# ---------------------------------------------------------------- bang
def _shade(cell, hex_color):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcpr.append(shd)


def _cell_margins(table, left=0.08, right=0.08, top=0.03, bottom=0.03):
    tblpr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(int(Cm(val).twips)))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblpr.append(mar)


def _repeat_header(row):
    trpr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trpr.append(el)


def _no_split(row):
    trpr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit")
    el.set(qn("w:val"), "true")
    trpr.append(el)


def _fixed_layout(table):
    tblpr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblpr.append(layout)


def _set_cell(cell, text, size, bold=False, align="left", color=None, italic=False):
    cell.vertical_alignment = 1  # center
    par = cell.paragraphs[0]
    par.alignment = ALIGN[align]
    pf = par.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.0
    lines = str(text).split("\n")
    for idx, line in enumerate(lines):
        target = par if idx == 0 else cell.add_paragraph()
        if idx:
            target.alignment = ALIGN[align]
            target.paragraph_format.space_before = Pt(0)
            target.paragraph_format.space_after = Pt(0)
            target.paragraph_format.line_spacing = 1.0
        r = target.add_run(line)
        _set_run_font(r, size=size, bold=bold, italic=italic, color=color)


def add_table(doc, headers, rows, widths, font_size=8.2, header_bg="D9E2F3",
              group_bg="EDEDED", center_cols=(), align_cols=None, cap=None,
              keep_rows_together=True):
    if cap:
        caption(doc, cap, keep_next=True)
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _fixed_layout(table)
    _cell_margins(table)

    hdr = table.rows[0]
    _repeat_header(hdr)
    for i, text in enumerate(headers):
        c = hdr.cells[i]
        c.width = Cm(widths[i])
        _shade(c, header_bg)
        _set_cell(c, text, font_size, bold=True, align="center")

    for row in rows:
        tr = table.add_row()
        if keep_rows_together:
            _no_split(tr)
        if isinstance(row, tuple) and row and row[0] == "GROUP":
            merged = tr.cells[0].merge(tr.cells[-1])
            _shade(merged, group_bg)
            _set_cell(merged, row[1], font_size, bold=True, align="left")
            continue
        for i, val in enumerate(row):
            c = tr.cells[i]
            c.width = Cm(widths[i])
            al = "left"
            if align_cols and i in align_cols:
                al = align_cols[i]
            elif i in center_cols:
                al = "center"
            _set_cell(c, val, font_size, align=al)
    for i, w in enumerate(widths):
        for row in table.rows:
            row.cells[i].width = Cm(w)
    p(doc, "", space_after=2, size=6)
    return table


def add_figure(doc, path, width_cm, cap):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_before = Pt(4)
    par.paragraph_format.space_after = Pt(2)
    par.paragraph_format.keep_with_next = True
    par.add_run().add_picture(path, width=Cm(width_cm))
    caption(doc, cap, after=6)


def set_orientation(section, landscape, left=2.8, right=2.0, top=2.0, bottom=2.0):
    """Doi huong trang cho mot section (giu nguyen kho giay A4)."""
    from docx.enum.section import WD_ORIENT
    if landscape:
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width, section.page_height = Cm(29.7), Cm(21.0)
        section.left_margin, section.right_margin = Cm(2.0), Cm(2.0)
        section.top_margin, section.bottom_margin = Cm(1.6), Cm(1.6)
    else:
        section.orientation = WD_ORIENT.PORTRAIT
        section.page_width, section.page_height = Cm(21.0), Cm(29.7)
        section.left_margin, section.right_margin = Cm(left), Cm(right)
        section.top_margin, section.bottom_margin = Cm(top), Cm(bottom)
    section.header_distance = Cm(1.0)
    section.footer_distance = Cm(1.0)
    # section moi khong duoc co trang dau khac biet, neu khong header/footer se bi trong
    section.different_first_page_header_footer = False
