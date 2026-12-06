# Builds assets/fwui-frat.pdf, the fillable yes/no FRAT, from tools/frat_data.py.
# Usage: python3 tools/build_frat_pdf.py FONT_DIR
# FONT_DIR must hold static TTF instances: Inter-Regular.ttf, Inter-SemiBold.ttf, Bahn-Bold.ttf, Bahn-SemiBold.ttf
# (Bahnschrift is a Microsoft font: it may be embedded in documents but must not be committed or served as a web font.)
import os, sys, importlib.util
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("frat_data", os.path.join(ROOT, "tools", "frat_data.py"))
FD = importlib.util.module_from_spec(spec); spec.loader.exec_module(FD)
FONTS = sys.argv[1]
for n in ["Inter-Regular", "Inter-SemiBold", "Bahn-Bold", "Bahn-SemiBold"]:
    pdfmetrics.registerFont(TTFont(n, os.path.join(FONTS, n + ".ttf")))

CHAR = HexColor("#1E1F21"); CRIMSON = HexColor("#A51C30"); SILVER = HexColor("#ECEBE8")
STEEL = HexColor("#87888B"); MUTED = HexColor("#56585C"); LINE = HexColor("#DFDFDC"); PAPER = HexColor("#F5F5F3")
W, H = letter; M = 40; CW = W - 2 * M
OUT = os.path.join(ROOT, "assets", "fwui-frat.pdf")
LOGO = os.path.join(ROOT, "brand", "logos", "png", "wordmark-horizontal-reversed.png")

c = canvas.Canvas(OUT, pagesize=letter)
c.setTitle("Flight Risk Assessment Tool (FRAT) | Fort Worth UAS Institute")
c.setAuthor("Fort Worth UAS Institute"); c.setSubject("Small UAS flight risk assessment, Part 107")
form = c.acroForm
page = [1]

def tracked(x, y, txt, font, size, track, color):
    c.setFillColor(color); t = c.beginText(x, y); t.setFont(font, size); t.setCharSpace(track); t.textOut(txt); t.setCharSpace(0); c.drawText(t)

def header(first):
    bh = 58 if first else 40
    c.setFillColor(CHAR); c.rect(0, H - bh, W, bh, stroke=0, fill=1)
    c.setFillColor(CRIMSON); c.rect(0, H - bh - 3, W, 3, stroke=0, fill=1)
    lh = 30 if first else 22
    from PIL import Image as _I; iw, ih = _I.open(LOGO).size
    c.drawImage(LOGO, M, H - bh / 2 - lh / 2, height=lh, width=lh * iw / ih, mask="auto")
    label = "FLIGHT RISK ASSESSMENT TOOL"
    sw = pdfmetrics.stringWidth(label, "Bahn-SemiBold", 8) + 1.4 * (len(label) - 1)
    tracked(W - M - sw, H - bh / 2 - 3, label, "Bahn-SemiBold", 8, 1.4, SILVER)
    return H - bh - 3

def footer():
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, 40, W - M, 40)
    c.setFillColor(MUTED); c.setFont("Inter-Regular", 6.6)
    c.drawString(M, 30, "Fort Worth UAS Institute · fortworthuas.org/frat · Point values and thresholds are set by the Institute and are not an FAA standard.")
    c.drawString(M, 21, "The remote pilot in command is directly responsible for, and is the final authority on, the operation (14 CFR 107.19). References: eCFR, current as of December 3, 2026.")
    c.drawRightString(W - M, 30, f"Page {page[0]}")

def newpage():
    footer(); c.showPage(); page[0] += 1
    return header(False) - 18

def field(name, x, y, w, h=16, tip="", multiline=False):
    form.textfield(name=name, tooltip=tip or name, x=x, y=y, width=w, height=h, borderWidth=0.8, borderColor=STEEL,
                   fillColor=white, textColor=CHAR, fontName="Helvetica", fontSize=9 if not multiline else 8.5,
                   fieldFlags="multiline" if multiline else "", forceBorder=True)

def label(x, y, txt):
    tracked(x, y, txt.upper(), "Inter-SemiBold", 6.4, 0.6, MUTED)

y = header(True) - 30
c.setFillColor(CHAR); c.setFont("Bahn-Bold", 21); c.drawString(M, y, "Flight Risk Assessment Tool")
y -= 16
c.setFillColor(MUTED); c.setFont("Inter-Regular", 8.6)
for ln in simpleSplit("Small UAS operations under 14 CFR Part 107. Answer every question yes or no. Each Yes adds the points shown. "
                      "A Yes marked STOP conflicts with a Part 107 requirement: do not fly unless a waiver or authorization covers the operation.",
                      "Inter-Regular", 8.6, CW):
    c.drawString(M, y, ln); y -= 11.5
y -= 10
cols = [("Date", 70), ("Time", 50), ("Remote pilot in command", 125), ("Visual observer", 110), ("Aircraft", 85), ("Location", CW - 70 - 50 - 125 - 110 - 85 - 25)]
x = M
for nm, w in cols:
    label(x, y, nm); field(nm, x, y - 20, w); x += w + 5
y -= 44

QX = M + 24; YESX = W - M - 118; NOX = W - M - 78; PX = W - M - 40
num = 0; dec_total = 0
for si, (sid, title, items) in enumerate(FD.SECTIONS):
    if y < 150: y = newpage()
    c.setStrokeColor(CRIMSON if sid == "decon" else CHAR); c.setLineWidth(2); c.line(M, y, W - M, y)
    y -= 15
    tracked(M, y, f"{si + 1:02d}", "Bahn-Bold", 10, 0, CRIMSON)
    c.setFillColor(CHAR); c.setFont("Bahn-Bold", 12); c.drawString(M + 22, y, title)
    tracked(YESX + 6, y + 1, "YES", "Inter-SemiBold", 6.4, 0.6, MUTED)
    tracked(NOX + 8, y + 1, "NO", "Inter-SemiBold", 6.4, 0.6, MUTED)
    tracked(PX + 4, y + 1, "PTS", "Inter-SemiBold", 6.4, 0.6, MUTED)
    y -= 8
    for q, p, refs, mit in items:
        num += 1
        ref = (" (" + ", ".join(r if r.startswith("Part") else "§ " + r for r in refs) + ")") if refs else ""
        lines = simpleSplit(q + ref, "Inter-Regular", 8.4, YESX - QX - 14)
        rh = max(22, len(lines) * 10.6 + 9)
        if y - rh < 60:
            y = newpage()
        top = y
        c.setFillColor(CRIMSON); c.setFont("Bahn-SemiBold", 8.6); c.drawString(M + 2, top - 13, str(num))
        c.setFillColor(CHAR); c.setFont("Inter-Regular", 8.4)
        ty = top - 13
        for ln in lines:
            if ref and ln.endswith(ref.strip()) or (ref and ref.strip() in ln):
                head = ln.split(ref.strip())[0]
                c.setFillColor(CHAR); c.drawString(QX, ty, head)
                c.setFillColor(MUTED); c.drawString(QX + pdfmetrics.stringWidth(head, "Inter-Regular", 8.4), ty, ref.strip())
            else:
                c.setFillColor(CHAR); c.drawString(QX, ty, ln)
            ty -= 10.6
        mid = top - rh / 2
        for val, bx in (("Yes", YESX + 6), ("No", NOX + 6)):
            form.radio(name=f"Q{num}", value=val, selected=False, tooltip=f"Question {num}: {val}", x=bx, y=mid - 6, size=12,
                       buttonStyle="check", borderStyle="solid", shape="square", borderColor=CHAR, fillColor=white,
                       textColor=CRIMSON if val == "Yes" else CHAR, borderWidth=0.9, forceBorder=True)
        if p == FD.S:
            c.setFillColor(CRIMSON); c.roundRect(PX - 2, mid - 6, 34, 12, 6, stroke=0, fill=1)
            c.setFillColor(white); c.setFont("Inter-SemiBold", 6.6); c.drawCentredString(PX + 15, mid - 2.4, "STOP")
        else:
            c.setFillColor(CHAR); c.setFont("Inter-SemiBold", 9); c.drawCentredString(PX + 15, mid - 3, f"+{p}")
        y = top - rh
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, y, W - M, y)
    y -= 6
    c.setFillColor(MUTED); c.setFont("Inter-SemiBold", 7.6); c.drawRightString(PX - 6, y - 12, "Section points")
    field(f"Section {si + 1} points", PX, y - 17, 34, 15)
    y -= 34

# results block
if y < 250: y = newpage()
c.setStrokeColor(CHAR); c.setLineWidth(2); c.line(M, y, W - M, y); y -= 16
c.setFillColor(CHAR); c.setFont("Bahn-Bold", 12); c.drawString(M, y, "Result"); y -= 18
label(M, y, "Total points"); label(M + 90, y, "Deconfliction points"); label(M + 200, y, "Any Yes marked STOP?")
field("Total points", M, y - 22, 70, 18); field("Deconfliction points", M + 90, y - 22, 90, 18)
for i, v in enumerate(("Yes", "No")):
    bx = M + 200 + i * 52
    form.radio(name="Any STOP", value=v, selected=False, tooltip=f"Any STOP: {v}", x=bx, y=y - 21, size=12, buttonStyle="check",
               shape="square", borderColor=CHAR, fillColor=white, textColor=CRIMSON, borderWidth=0.9, forceBorder=True)
    c.setFillColor(CHAR); c.setFont("Inter-Regular", 8.4); c.drawString(bx + 16, y - 18, v)
y -= 40
label(M, y, "Risk level")
levels = [("Low", f"0 to {FD.LOW}", HexColor("#3F8A55")), ("Elevated", f"{FD.LOW + 1} to {FD.HIGH - 1}", HexColor("#C9962B")),
          ("High", f"{FD.HIGH} or more", CRIMSON), ("No-go", "Any STOP", CHAR)]
bw = (CW - 18) / 4
for i, (nm, rng, col) in enumerate(levels):
    bx = M + i * (bw + 6)
    c.setFillColor(PAPER); c.setStrokeColor(LINE); c.rect(bx, y - 40, bw, 32, stroke=1, fill=1)
    c.setFillColor(col); c.rect(bx, y - 40, 3, 32, stroke=0, fill=1)
    form.radio(name="Risk level", value=nm, selected=False, tooltip=f"Risk level: {nm}", x=bx + 10, y=y - 30, size=12, buttonStyle="check",
               shape="square", borderColor=CHAR, fillColor=white, textColor=CRIMSON, borderWidth=0.9, forceBorder=True)
    c.setFillColor(CHAR); c.setFont("Bahn-Bold", 10); c.drawString(bx + 28, y - 21, nm)
    c.setFillColor(MUTED); c.setFont("Inter-Regular", 7.6); c.drawString(bx + 28, y - 33, rng)
y -= 52
c.setFillColor(MUTED); c.setFont("Inter-Regular", 7.6)
c.drawString(M, y, "Low: proceed with normal procedures.  Elevated: fly only with mitigations in place and briefed.  High: do not fly until the risk is reduced.")
y -= 16
label(M, y, "Mitigations applied"); field("Mitigations applied", M, y - 58, CW, 52, multiline=True); y -= 74
label(M, y, "Decision"); label(M + 150, y, "Remote pilot in command signature"); label(W - M - 110, y, "Date and time")
for i, v in enumerate(("Go", "No-go")):
    bx = M + i * 60
    form.radio(name="Decision", value=v, selected=False, tooltip=f"Decision: {v}", x=bx, y=y - 21, size=12, buttonStyle="check",
               shape="square", borderColor=CHAR, fillColor=white, textColor=CRIMSON, borderWidth=0.9, forceBorder=True)
    c.setFillColor(CHAR); c.setFont("Bahn-Bold", 9.5); c.drawString(bx + 16, y - 18, v)
field("RPIC signature", M + 150, y - 22, W - M - 110 - (M + 150) - 12, 18)
field("Decision date and time", W - M - 110, y - 22, 110, 18)
footer(); c.save()
print("wrote", OUT, page[0], "pages")
