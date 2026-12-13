#!/usr/bin/env python3
"""Producer: build the key-themes Word doc from Boss's content JSON.

Usage: python3 build_themes.py CONTENT.json OUT.docx
Stored build script (stress test 1): rerun instead of rebuilding by hand.
Public examples are blue, Vantage examples orange (tag "vantage" as 6th field).
"""
import json, os, sys, tempfile
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY = RGBColor(0x1B, 0x2A, 0x41)
BLUE = RGBColor(0x1F, 0x5F, 0xA8)
ORANGE = RGBColor(0xD9, 0x6A, 0x1A)
GREY = RGBColor(0x5F, 0x66, 0x70)


def link(par, text, url, color):
    rid = par.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), rid)
    r = OxmlElement("w:r"); rpr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), str(color)); rpr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    r.append(rpr); t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); r.append(t)
    h.append(r); par._p.append(h)


def run(par, text, bold=False, color=None, size=None, italic=False):
    r = par.add_run(text); r.bold = bold; r.italic = italic
    if color is not None: r.font.color.rgb = color
    if size: r.font.size = Pt(size)
    return r


def chart(spec, path):
    fig, ax = plt.subplots(figsize=(6.2, 2.4), dpi=200)
    cols = ["#1F5FA8" if i == spec.get("highlight") else "#B8C4D3" for i in range(len(spec["values"]))]
    fmt = (lambda v: f"{v:,.2f}") if any(v % 1 for v in spec["values"]) else (lambda v: f"{v:,.0f}")
    if spec["type"] == "barh":
        y = list(range(len(spec["labels"])))[::-1]
        ax.barh(y, spec["values"], color=cols, height=0.6)
        ax.set_yticks(y, spec["labels"])
        for yy, v in zip(y, spec["values"]):
            ax.text(v, yy, " " + fmt(v), va="center", fontsize=9, color="#1B2A41")
        ax.set_xticks([])
    else:
        x = range(len(spec["labels"]))
        ax.bar(x, spec["values"], color=cols, width=0.55)
        ax.set_xticks(list(x), spec["labels"])
        for xx, v in zip(x, spec["values"]):
            ax.text(xx, v, fmt(v), ha="center", va="bottom", fontsize=9, color="#1B2A41")
        ax.set_yticks([]); ax.set_ylim(0, max(spec["values"]) * 1.18)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=9, colors="#1B2A41", length=0)
    ax.set_title(spec["title"], loc="left", fontsize=10.5, color="#1B2A41", fontweight="bold", pad=12)
    ax.text(0, -0.28 if spec["type"] == "bar" else -0.12, f'{spec["unit"]}. {spec["source"]}', transform=ax.transAxes, fontsize=7.5, color="#5F6670")
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


def build(content, out):
    d = json.load(open(content))
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
    for s in doc.sections: s.left_margin = s.right_margin = Cm(2.2)
    tmp = tempfile.mkdtemp()

    p = doc.add_paragraph(); run(p, d["title"], True, NAVY, 20)
    p = doc.add_paragraph(); run(p, d["subtitle"], color=GREY, size=9.5)
    p = doc.add_paragraph(); run(p, d["legend"], color=GREY, size=9, italic=True)

    r = d["recap"]
    doc.add_heading(r["heading"], 1)
    p = doc.add_paragraph(); run(p, r["lead"], italic=True)
    for i, t in enumerate(r["themes"], 1):
        doc.add_heading(f"Theme {i}", 2)
        p = doc.add_paragraph(); run(p, t["headline"], True, NAVY, 12)
        for s in t["statements"]:
            doc.add_paragraph(s, style="List Bullet")
        if t.get("visual"):
            png = os.path.join(tmp, t["visual"] + ".png"); chart(d["visuals"][t["visual"]], png)
            doc.add_picture(png, width=Cm(15)); doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        p = doc.add_paragraph(); run(p, "So what for Vantage: ", True, NAVY); run(p, t["sowhat"])
        p = doc.add_paragraph(); run(p, "Examples", True, GREY, 9.5)
        for ex in t["examples"]:
            text, src, url, date = ex[:4]
            extra = ex[4] if len(ex) > 4 and ex[4].startswith("http") else None
            col = ORANGE if "vantage" in ex[4:] else BLUE
            p = doc.add_paragraph(style="List Bullet")
            run(p, text + " (", color=col, size=9.5)
            names = src.split("; ")
            link(p, names[0], url, col)
            if extra and len(names) > 1:
                run(p, "; ", color=col, size=9.5); link(p, names[1], extra, col)
            run(p, f", {date})", color=col, size=9.5)

    o = d["outlook"]
    doc.add_page_break()
    doc.add_heading(o["heading"], 1)
    p = doc.add_paragraph(); run(p, o["lead"], italic=True)
    for c in o["calls"]:
        doc.add_heading(f'Prediction {c["id"][1:]}', 2)
        p = doc.add_paragraph(); run(p, c["headline"], True, NAVY, 12)
        doc.add_paragraph(c["expect"])
        for lab, key in (("Upside: ", "up"), ("Downside: ", "down"), ("So what for Vantage: ", "sowhat")):
            p = doc.add_paragraph(style="List Bullet"); run(p, lab, True); run(p, c[key])

    doc.add_heading("Calls tracker: how we will score these predictions at end-2027", 2)
    tb = doc.add_table(rows=1, cols=3); tb.style = "Light Grid Accent 1"
    for cell, h in zip(tb.rows[0].cells, ("Call", "Confidence", "Scored by")): cell.text = h
    for c in o["calls"]:
        row = tb.add_row().cells
        row[0].text = f'{c["id"]}. ' + c["headline"].split(":")[0].split(", but")[0].split(", though")[0]
        row[1].text = c["conf"]; row[2].text = c["score"]
    for row in tb.rows:
        for cell in row.cells:
            for pp in cell.paragraphs:
                for rr in pp.runs: rr.font.size = Pt(9)

    doc.add_heading("Bottom line", 2)
    p = doc.add_paragraph(); run(p, o["bottomline"], True, NAVY)

    doc.add_page_break()
    doc.add_heading("Board Q&A prep", 1)
    for q, a in d["qa"]:
        p = doc.add_paragraph(); run(p, q, True)
        doc.add_paragraph(a)

    doc.save(out)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
