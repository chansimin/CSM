#!/usr/bin/env python3
"""Producer: build the key-themes Word doc in the user's table layout (Key Themes v2 house format).

Usage: python3 build_themes_table.py CONTENT.json OUT.docx

Layout (user pick, trial 1):
  Recap table:   KEY MESSAGE | SUPPORTING STATEMENTS | EVIDENCE | SO WHAT
  Outlook table: KEY PREDICTIONS | KEY DEBATE | UPSWING TO MONITOR ~ DOWNSWING TO MONITOR
No charts in this format (Visualiser optional). A4 landscape, navy header row, pale-blue first column,
evidence as coloured squares: Vantage orange (B04A00), public blue (1F5FA8).
"""
import json, sys
from docx import Document
from docx.shared import Pt, RGBColor, Emu
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
SLATE = RGBColor(0x5A, 0x65, 0x77)
INK = RGBColor(0x2B, 0x36, 0x4A)
BLUE = RGBColor(0x1F, 0x5F, 0xA8)
ORANGE = RGBColor(0xB0, 0x4A, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREY = RGBColor(0x6B, 0x72, 0x80)
BODY = 7.5


def shade(cell, fill):
    pr = cell._tc.get_or_add_tcPr()
    s = OxmlElement("w:shd"); s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), fill)
    pr.append(s)


def width(cell, twips):
    pr = cell._tc.get_or_add_tcPr()
    w = OxmlElement("w:tcW"); w.set(qn("w:w"), str(twips)); w.set(qn("w:type"), "dxa"); pr.append(w)


def repeat_header(row):
    pr = row._tr.get_or_add_trPr(); h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); pr.append(h)


def keep_row(row):
    pr = row._tr.get_or_add_trPr(); c = OxmlElement("w:cantSplit"); c.set(qn("w:val"), "true"); pr.append(c)


def run(par, text, bold=False, color=None, size=BODY, italic=False):
    r = par.add_run(text); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    if color is not None: r.font.color.rgb = color
    return r


def link(par, text, url, color, size=BODY):
    rid = par.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), rid)
    r = OxmlElement("w:r"); rpr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), str(color)); rpr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(size * 2))); rpr.append(sz)
    r.append(rpr); t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); r.append(t)
    h.append(r); par._p.append(h)


def para(cell, first):
    p = cell.paragraphs[0] if first else cell.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    return p


def table(doc, headers, widths):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = "Table Grid"; t.autofit = False
    for gc, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), widths): gc.set(qn("w:w"), str(w))
    for c, h, w in zip(t.rows[0].cells, headers, widths):
        shade(c, "1F3A5F"); width(c, w); run(c.paragraphs[0], h, True, WHITE, 8.5)
    repeat_header(t.rows[0])
    return t


def legend(doc):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    run(p, "Evidence:  ", True, SLATE)
    run(p, "■ ", color=ORANGE); run(p, "Vantage (internal tracker, research, customer discussions)   ", color=ORANGE)
    run(p, "■ ", color=BLUE); run(p, "Public sources (linked)", color=INK)
    run(p, "   * subscription source", color=GREY, italic=True)


def build(content, out):
    d = json.load(open(content))
    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"; doc.styles["Normal"].font.size = Pt(BODY)
    s = doc.sections[0]
    s.orientation = WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = Emu(10692130), Emu(7560310)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Emu(504190)

    r = d["recap"]
    p = doc.add_paragraph(); run(p, r["heading"], True, NAVY, 15)
    p = doc.add_paragraph(); run(p, r["lead"], True, NAVY, 8.5)
    legend(doc)
    t = table(doc, ["KEY MESSAGE", "SUPPORTING STATEMENTS", "EVIDENCE", "SO WHAT"], [2608, 3628, 6009, 3005])
    for i, th in enumerate(r["themes"], 1):
        rw = t.add_row(); keep_row(rw); row = rw.cells
        for c, w in zip(row, [2608, 3628, 6009, 3005]): width(c, w)
        shade(row[0], "E8EEF7"); run(para(row[0], True), f'{i}. {th["headline"]}', True, NAVY)
        for k, st in enumerate(th["statements"]): run(para(row[1], k == 0), "• " + st)
        for k, ex in enumerate(th["examples"]):
            text, src, url, date = ex[:4]
            extra = ex[4] if len(ex) > 4 and str(ex[4]).startswith("http") else None
            col = ORANGE if "vantage" in ex[4:] else BLUE
            p = para(row[2], k == 0); point, _, proof = text.partition(": ")
            run(p, "■ ", color=col); run(p, point + ": ", True, col); run(p, proof + " (", color=col)
            names = src.split("; ")
            if url: link(p, names[0], url, col)
            else: run(p, names[0], color=col)
            if extra and len(names) > 1: run(p, "; ", color=col); link(p, names[1], extra, col)
            run(p, f", {date})", color=col)
        run(para(row[3], True), th["sowhat"])

    doc.add_page_break()
    o = d["outlook"]
    p = doc.add_paragraph(); run(p, o["heading"], True, NAVY, 15)
    p = doc.add_paragraph(); run(p, o["lead"], True, NAVY, 8.5)
    W = [4200, 4300, 6750]
    t = table(doc, ["KEY PREDICTIONS", "KEY DEBATE", "UPSWING TO MONITOR ~ DOWNSWING TO MONITOR"], W)
    for i, c in enumerate(o["calls"], 1):
        rw = t.add_row(); keep_row(rw); row = rw.cells
        for cell, w in zip(row, W): width(cell, w)
        shade(row[0], "E8EEF7")
        run(para(row[0], True), f'{i}. {c["headline"]}', True, NAVY)
        run(para(row[0], False), c["expect"])
        run(para(row[0], False), f'Confidence: {c["conf"]} · Scored by: {c["score"]}', color=GREY, size=6.5, italic=True)
        run(para(row[1], True), c["debate"])
        p = para(row[2], True); run(p, "▲ Upswing: ", True, RGBColor(0x2E, 0x7D, 0x32)); run(p, c["up"])
        p = para(row[2], False); run(p, "▼ Downswing: ", True, RGBColor(0xB2, 0x3B, 0x3B)); run(p, c["down"])
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6)
    run(p, "Bottom line: ", True, NAVY, 9); run(p, o["bottomline"], True, NAVY, 9)

    if d.get("evidence_note"):
        doc.add_page_break()
        p = doc.add_paragraph(); run(p, "Evidence note and sources", True, NAVY, 12)
        for line in d["evidence_note"]:
            p = doc.add_paragraph(); run(p, line, size=8)
    if d.get("qa"):
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); run(p, "Board Q&A prep", True, NAVY, 12)
        for q, a in d["qa"]:
            p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(1); run(p, q, True, size=8)
            p = doc.add_paragraph(); run(p, a, size=8)
    doc.save(out)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
