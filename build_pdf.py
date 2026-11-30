import os
import re
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak,
    Table, TableStyle, Preformatted, KeepTogether
)
from reportlab.lib.utils import ImageReader

ROOT = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(ROOT, "ctf2026-writeups-v2.pdf")

CHALLENGES = [
    ("Easy", "easy-challenge"),
    ("Medium", "medium-challenge"),
    ("Hard", "hard-challenge"),
]

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontSize=25, leading=31, alignment=TA_CENTER, textColor=colors.HexColor("#17324d"), spaceAfter=18))
styles.add(ParagraphStyle(name="CoverSub", parent=styles["Normal"], fontSize=13, leading=18, alignment=TA_CENTER, textColor=colors.HexColor("#526579")))
styles.add(ParagraphStyle(name="Challenge", parent=styles["Heading1"], fontSize=20, leading=24, textColor=colors.HexColor("#17324d"), spaceBefore=8, spaceAfter=12))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], fontSize=14, leading=18, textColor=colors.HexColor("#245b83"), spaceBefore=12, spaceAfter=6))
styles.add(ParagraphStyle(name="Body2", parent=styles["BodyText"], fontSize=10.2, leading=14, spaceAfter=7))
styles.add(ParagraphStyle(name="Bullet2", parent=styles["BodyText"], fontSize=10.2, leading=14, leftIndent=15, firstLineIndent=-8, bulletIndent=3, spaceAfter=3))
styles.add(ParagraphStyle(name="Caption", parent=styles["Normal"], fontSize=8, leading=10, alignment=TA_CENTER, textColor=colors.HexColor("#6b7280"), spaceAfter=8))
styles.add(ParagraphStyle(name="Small", parent=styles["Normal"], fontSize=8.5, leading=11))

def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

def inline(text):
    text = esc(text)
    text = re.sub(r"`([^`]+)`", r"<font name='Courier'>\1</font>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", text)
    return text

def image_flowable(path, caption=None):
    try:
        iw, ih = ImageReader(path).getSize()
        # Screenshots are supporting evidence, not full-page posters.  Keeping
        # them below the text area prevents a large image from being split or
        # pushed onto a mostly empty page by Platypus.
        max_w, max_h = 6.15 * inch, 4.65 * inch
        scale = min(max_w / iw, max_h / ih, 1.0)
        img = Image(path, width=iw * scale, height=ih * scale)
        result = [Spacer(1, 3), img]
        if caption:
            result.append(Paragraph(inline(caption), styles["Caption"]))
        result.append(Spacer(1, 5))
        return [KeepTogether(result)]
    except Exception:
        return []

def parse_markdown(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    story = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("### "):
            story.append(Paragraph(inline(line[4:]), styles["Section"])); i += 1; continue
        if line.startswith("## "):
            story.append(Paragraph(inline(line[3:]), styles["Section"])); i += 1; continue
        if line.startswith("# "):
            story.append(Paragraph(inline(line[2:]), styles["Challenge"])); i += 1; continue
        if line.startswith("!["):
            m = re.match(r"!\[([^]]*)\]\(([^)]+)\)", line)
            if m:
                img_path = os.path.join(os.path.dirname(path), m.group(2))
                story.extend(image_flowable(img_path, m.group(1)))
            i += 1; continue
        if line.startswith("```"):
            code = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i]); i += 1
            if i < len(lines): i += 1
            story.append(Preformatted("\n".join(code), styles["Code"])); story.append(Spacer(1, 6)); continue
        if line.startswith("- ") or line.startswith("* "):
            while i < len(lines) and (lines[i].startswith("- ") or lines[i].startswith("* ")):
                story.append(Paragraph("• " + inline(lines[i][2:]), styles["Bullet2"])); i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells): rows.append([Paragraph(inline(c), styles["Small"]) for c in cells])
                i += 1
            if rows:
                table = Table(rows, repeatRows=1, hAlign="LEFT")
                table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#dcecf7")), ("GRID", (0,0), (-1,-1), .35, colors.HexColor("#9fb3c3")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5), ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
                story.extend([table, Spacer(1, 8)])
            continue
        # Join ordinary lines into a paragraph, while preserving intentional breaks.
        paragraph = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|!\[|```|[-*] |\|)", lines[i]):
            paragraph.append(lines[i]); i += 1
        story.append(Paragraph(inline(" ".join(paragraph)), styles["Body2"]))
    return story

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#d4dde5"))
    canvas.line(0.65 * inch, 0.48 * inch, A4[0] - 0.65 * inch, 0.48 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.drawString(0.65 * inch, 0.3 * inch, "CTF 2026 Pre-DevFest CTF Challenge Writeups")
    canvas.drawRightString(A4[0] - 0.65 * inch, 0.3 * inch, f"Page {doc.page}")
    canvas.restoreState()

story = [Spacer(1, 1.5 * inch), Paragraph("CTF 2026 Pre-DevFest CTF Challenge Writeups", styles["CoverTitle"]), Paragraph("Alias: 0xFFFFFF", styles["CoverSub"]), Spacer(1, 0.25 * inch), Paragraph("A complete PDF edition of the repository writeups, including the accompanying screenshots and reference images.", styles["CoverSub"]), PageBreak()]

for level, folder in CHALLENGES:
    writeups = []
    base = os.path.join(ROOT, folder)
    if os.path.isdir(base):
        for name in sorted(os.listdir(base)):
            md = os.path.join(base, name, "writeup.md")
            if os.path.isfile(md): writeups.append(md)
    story.append(Paragraph(level + " Challenges", styles["Challenge"]))
    for idx, md in enumerate(writeups):
        # Let each writeup flow naturally.  The old forced page break before
        # every challenge created excessive whitespace when the preceding
        # screenshot ended near the bottom of a page.
        story.extend(parse_markdown(md))
        if idx < len(writeups) - 1:
            story.append(Spacer(1, 10))

doc = SimpleDocTemplate(OUTPUT, pagesize=A4, rightMargin=0.65*inch, leftMargin=0.65*inch, topMargin=0.65*inch, bottomMargin=0.7*inch, title="CTF 2026 Pre-DevFest CTF Challenge Writeups", author="0xFFFFFF")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUTPUT)
