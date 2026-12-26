# PPTX builder: content is read from mobile.py so both versions match.
# Compatible with PowerPoint 2010+: no animations, no transparency, no gradients,
# Tahoma font (ships with every Windows, full Persian support), RTL paragraphs.
import io, re
from PIL import Image, ImageEnhance
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

src = open("mobile.py", encoding="utf-8").read()
ns = {}
exec(src[src.index("fa=str.maketrans"):src.index("def b64f")], ns)
exec(src[src.index("UNIT="):src.index("N=len(S)+1")], ns)
UNIT, S, fa = ns["UNIT"], ns["S"], ns["fa"]
N = len(S) + 1
FONT = "Tahoma"

BG = RGBColor(0x0A, 0x11, 0x22); CARD = RGBColor(0x13, 0x1D, 0x35); CARD2 = RGBColor(0x1A, 0x27, 0x45)
CY = RGBColor(0x22, 0xD3, 0xEE); IND = RGBColor(0x81, 0x8C, 0xF8); WH = RGBColor(0xF1, 0xF5, 0xF9)
MU = RGBColor(0x94, 0xA3, 0xB8); RED = RGBColor(0xFC, 0xA5, 0xA5)

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
W, H = 13.333, 7.5
BL = prs.slide_layouts[6]

def pic_bytes(path, w, h, dark=0.55):
    im = Image.open(path).convert("RGB")
    r = w / h; iw, ih = im.size
    if iw / ih > r:
        nw = int(ih * r); im = im.crop(((iw - nw) // 2, 0, (iw - nw) // 2 + nw, ih))
    else:
        nh = int(iw / r); im = im.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
    im = im.resize((int(w * 150), int(h * 150)))
    im = ImageEnhance.Brightness(im).enhance(dark)
    b = io.BytesIO(); im.save(b, "JPEG", quality=82); b.seek(0); return b

def rect(sl, x, y, w, h, color, shape=MSO_SHAPE.RECTANGLE):
    s = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = color; s.line.fill.background(); s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: s.adjustments[0] = 0.12
    return s

def text(sl, x, y, w, h, t, size, color=WH, bold=False, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, shape=None):
    s = shape or sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = s.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.15); tf.margin_top = tf.margin_bottom = Inches(0.04)
    lines = t.split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = 1.15
        p._p.get_or_add_pPr().set("rtl", "1")
        r = p.add_run(); r.text = ln
        f = r.font; f.size = Pt(size); f.bold = bold; f.color.rgb = color; f.name = FONT
        rPr = r._r.get_or_add_rPr(); rPr.set("lang", "fa-IR")
        for tag in ("a:cs", "a:ea"):
            el = rPr.find(qn(tag))
            if el is None:
                el = rPr.makeelement(qn(tag), {}); rPr.append(el)
            el.set("typeface", FONT)
    return s

def num(n): return str(n).translate(fa)

def base(i, title, img=None):
    sl = prs.slides.add_slide(BL)
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb = BG
    cw = W
    if img:
        sl.shapes.add_picture(pic_bytes(img, 4.6, H, 0.75), 0, 0, Inches(4.6), Inches(H))
        rect(sl, 4.6, 0, 0.06, H, CY)
        cw = W - 4.66
    x0 = W - cw
    rect(sl, W - 0.6 - 0.8, 0.55, 0.8, 0.07, CY)
    text(sl, x0 + 0.5, 0.7, cw - 1.1, 0.9, title, 27, bold=True)
    rect(sl, x0 + 0.5, 6.85, cw - 1.1, 0.012, CARD2)
    text(sl, x0 + 0.5, 6.9, cw - 2.6, 0.4, UNIT, 11, MU)
    text(sl, x0 + 0.5, 6.9, 1.5, 0.4, f"{num(i)} / {num(N)}", 11, CY, True, PP_ALIGN.LEFT)
    return sl, x0 + 0.5, cw - 1.1

def notes(sl, t):
    sl.notes_slide.notes_text_frame.text = t

# title slide
sl = prs.slides.add_slide(BL)
sl.background.fill.solid(); sl.background.fill.fore_color.rgb = BG
sl.shapes.add_picture(pic_bytes("t.jpg", W, H, 0.4), 0, 0, prs.slide_width, prs.slide_height)
rect(sl, W - 0.8 - 1.0, 3.3, 1.0, 0.08, CY)
text(sl, 0.8, 3.5, W - 1.6, 0.5, "ارائه‌دهنده", 18, CY, True)
text(sl, 0.8, 4.0, W - 1.6, 1.0, UNIT, 38, WH, True)
text(sl, 0.8, 5.0, W - 1.6, 0.5, "تاریخ: ۶ دی ۱۴۰۵", 18, MU)
rect(sl, 0, H - 0.12, W, 0.12, CY)
notes(sl, "خوش‌آمدگویی و معرفی کوتاه موضوع: امنیت سیستم‌های سازمانی بدون اینترنت و نقش مسئولین حراست.")

for i, (title, img, kind, body, nt) in enumerate(S, 2):
    sl, x, w = base(i, title, img)
    y = 1.85
    if kind in ("list", "end", "steps"):
        n = len(body); gap = 0.14
        avail = (4.0 if kind == "end" else 4.75)
        hh = min(0.82, (avail - gap * (n - 1)) / n)
        for j, t in enumerate(body, 1):
            yy = y + (j - 1) * (hh + gap)
            c = rect(sl, x, yy, w, hh, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
            if kind != "steps": rect(sl, x + w - 0.07, yy + 0.1, 0.07, hh - 0.2, CY)
            d = 0.5
            circ = rect(sl, x + w - 0.3 - d, yy + (hh - d) / 2, d, d, CY if kind == "steps" else CARD2, MSO_SHAPE.OVAL)
            text(sl, 0, 0, 0, 0, num(j), 16, BG if kind == "steps" else CY, True, PP_ALIGN.CENTER, shape=circ)
            circ.text_frame.margin_left = circ.text_frame.margin_right = 0
            text(sl, x + 0.2, yy, w - 1.3, hh, t, 19, WH, kind == "steps")
        if kind == "end":
            q = rect(sl, x, 6.0, w, 0.7, CY, MSO_SHAPE.ROUNDED_RECTANGLE)
            text(sl, 0, 0, 0, 0, "اگر سوالی دارید مطرح کنید", 22, BG, True, PP_ALIGN.CENTER, shape=q)
    elif kind == "grid":
        cols = 2; rows = (len(body) + 1) // 2; gw = (w - 0.3) / 2; gh = (4.7 - 0.3 * (rows - 1)) / rows
        for j, (a, c) in enumerate(body):
            col = j % 2; row = j // 2
            xx = x + w - (col + 1) * gw - col * 0.3; yy = y + row * (gh + 0.3)
            rect(sl, xx, yy, gw, gh, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
            rect(sl, xx + gw - 0.35 - 0.6, yy + 0.3, 0.6, 0.07, CY if j % 2 == 0 else IND)
            text(sl, xx + 0.2, yy + 0.45, gw - 0.4, 0.6, a, 21, WH, True, anchor=MSO_ANCHOR.TOP)
            text(sl, xx + 0.2, yy + 1.05, gw - 0.4, gh - 1.15, c, 15, MU, anchor=MSO_ANCHOR.TOP)
    elif kind == "pw":
        rows = len(body); cols = len(body[0])
        tb = sl.shapes.add_table(rows, cols, Inches(x), Inches(y), Inches(w), Inches(0.62 * rows)).table
        tb._tbl.tblPr.set("rtl", "1")
        tb._tbl.tblPr.set("firstRow", "0"); tb._tbl.tblPr.set("bandRow", "0")
        tb.columns[0].width = Inches(w * 0.42)
        for k in (1, 2): tb.columns[k].width = Inches(w * 0.29)
        for r, row in enumerate(body):
            tb.rows[r].height = Inches(0.62)
            for c, val in enumerate(row):
                cell = tb.cell(r, c); cell.fill.solid()
                cell.fill.fore_color.rgb = CARD2 if r == 0 else CARD
                color = CY if r == 0 else (RED if r == rows - 1 else WH)
                text(sl, 0, 0, 0, 0, val, 17 if r else 15, color, r == 0 or c == 0, shape=cell)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        text(sl, x, y + 0.62 * rows + 0.15, w, 0.4, "بدترین حالت، جست‌وجوی کامل با یک کارت RTX 5090", 12, MU)
    elif kind == "check":
        gw = (w - 0.4) / 2
        for col, ((hd, items), colr) in enumerate(zip(body, (CY, IND))):
            xx = x + w - (col + 1) * gw - col * 0.4
            hb = rect(sl, xx, y, gw, 0.6, colr, MSO_SHAPE.ROUNDED_RECTANGLE)
            text(sl, 0, 0, 0, 0, hd, 17, BG, True, shape=hb)
            for j, it in enumerate(items):
                yy = y + 0.8 + j * 0.78
                rect(sl, xx, yy, gw, 0.66, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
                bx = rect(sl, xx + gw - 0.2 - 0.36, yy + 0.15, 0.36, 0.36, colr, MSO_SHAPE.ROUNDED_RECTANGLE)
                text(sl, xx + 0.1, yy, gw - 0.8, 0.66, it, 16)
    notes(sl, nt)

prs.save("ارائه-امنیت-حراست.pptx")
print("ok", N)

# ---------- Pro version (PowerPoint 2013+/365): subtle fade transitions + staggered fade-in ----------
from lxml import etree
P = "http://schemas.openxmlformats.org/presentationml/2006/main"

def anim_xml(groups):
    nid = [3]
    def i():
        nid[0] += 1; return nid[0]
    pars = []
    t = 150
    for g in groups:
        effs = []
        for sp in g:
            effs.append(f'''<p:par><p:cTn id="{i()}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="withEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:set><p:cBhvr><p:cTn id="{i()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>
<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{i()}" dur="600"/><p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl></p:cBhvr></p:animEffect>
</p:childTnLst></p:cTn></p:par>''')
        pars.append(f'<p:par><p:cTn id="{i()}" fill="hold"><p:stCondLst><p:cond delay="{t}"/></p:stCondLst><p:childTnLst>{"".join(effs)}</p:childTnLst></p:cTn></p:par>')
        t += 250
    return f'''<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>
<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>{"".join(pars)}</p:childTnLst></p:cTn></p:par>
</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'''

def groups_for(slide, idx):
    shs = list(slide.shapes)
    if idx == 0:
        return [[s.shape_id] for s in shs[1:]]
    k = 7 if shs[0].shape_type == 13 else 5
    head = [shs[k - 4].shape_id, shs[k - 5 + 2].shape_id] if False else []
    groups, box = [], None
    for s in shs[k:]:
        cx, cy = s.left + s.width / 2, s.top + s.height / 2
        inside = box and box[0] <= cx <= box[2] and box[1] <= cy <= box[3]
        if inside:
            groups[-1].append(s.shape_id)
        else:
            groups.append([s.shape_id])
            box = (s.left, s.top, s.left + s.width, s.top + s.height) if s.width > Inches(1.5) else None
    return groups

pro = Presentation("ارائه-امنیت-حراست.pptx")
for idx, slide in enumerate(pro.slides):
    sld = slide._element
    gs = groups_for(slide, idx)
    tr = etree.fromstring(f'<p:transition xmlns:p="{P}" spd="slow"><p:fade/></p:transition>')
    tm = etree.fromstring(anim_xml(gs))
    ext = sld.find(f"{{{P}}}extLst")
    if ext is not None:
        ext.addprevious(tr); ext.addprevious(tm)
    else:
        sld.append(tr); sld.append(tm)
    for el in sld.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}latin", "{http://schemas.openxmlformats.org/drawingml/2006/main}cs", "{http://schemas.openxmlformats.org/drawingml/2006/main}ea"):
        if el.get("typeface") == FONT: el.set("typeface", "Segoe UI")
pro.save("ارائه-امنیت-حراست-نسخه-جدید.pptx")
print("pro ok")
