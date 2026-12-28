#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:20 KST
"""06_build_ko_pdf.py — Claude Conjecture #129 (IncP-1 Upf31) 독립 감사논문
국문 PDF 빌더 (ReportLab). 결과는 publish/upf31-129-audit/MANUSCRIPT_KO.pdf.

입력: figures/fig1–fig4 (*.png), results/*.json (수치는 scripts/00–05로 재계산).
폰트: reports/assets/fonts/Noto*KR*.ttf.
"""
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("UPF31_UPDATE_TS") or "2026-12-28 11:20 KST"
VERSION = "v1.0.0"
DATADATE = "2026-12-28"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))  # workspace root
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
OUT_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
PANEL_WARM = HexColor("#FAF8F3")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")
TEAL = HexColor("#1F6F8B")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["small"] = ParagraphStyle("small", fontName="NotoSansKR", fontSize=7.2, leading=10.7,
                            textColor=SLATE, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["h3"] = ParagraphStyle("h3", fontName="NotoSansKR-Bold", fontSize=9.45, leading=12.8,
                         textColor=NAVY_SOFT, wordWrap="CJK", spaceBefore=4.0, spaceAfter=1.6, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellc"] = ParagraphStyle("cellc", parent=S["cell"], alignment=TA_LEFT)
S["cellr"] = ParagraphStyle("cellr", parent=S["cell"], alignment=TA_RIGHT)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)
S["kpi_l"] = ParagraphStyle("kpi_l", fontName="NotoSansKR", fontSize=6.5, leading=9.0,
                            textColor=MUTED, alignment=TA_LEFT)
S["kpi_v"] = ParagraphStyle("kpi_v", fontName="NotoSansKR-Bold", fontSize=9.2, leading=12.2,
                            textColor=NAVY, alignment=TA_LEFT)
S["callout_t"] = ParagraphStyle("callout_t", fontName="NotoSansKR-Bold", fontSize=7.9, leading=10.8,
                                textColor=NAVY, alignment=TA_LEFT, spaceAfter=1.5)
S["callout_b"] = ParagraphStyle("callout_b", fontName="NotoSansKR", fontSize=7.35, leading=11.1,
                                textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK")


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def h3(text):
    return Paragraph(text, S["h3"])


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption} · 파일: <code>figures/{fname}</code>', S["figcap"]),
    ])


def callout(title, text, accent=GOLD, bg=HexColor("#F4F7FA")):
    inner = [[Paragraph(esc(title), S["callout_t"])], [Paragraph(text, S["callout_b"])]]
    t = Table(inner, colWidths=[CONTENT_W - 14], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 8),
    ]))
    return KeepTogether([Spacer(1, 2), t, Spacer(1, 7)])


def kpi_strip(items):
    cells = []
    for label, value in items:
        cells.append([Paragraph(esc(label), S["kpi_l"]), Paragraph(value, S["kpi_v"])])
    inner = [[c[0] for c in cells], [c[1] for c in cells]]
    n = len(items)
    t = Table(inner, colWidths=[CONTENT_W / n] * n, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PANEL),
        ("LINEABOVE", (0, 0), (-1, 0), 1.4, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.4, RULE),
        ("LINEAFTER", (0, 0), (-2, -1), 0.4, RULE_LIGHT),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


TITLE_KO = "Claude Conjecture #129 독립 컴퓨테이션 감사 — IncP-1 플라스미드 Upf31의 operator·base-15 기하와 AF3 15모델"
SUBTITLE_KO = "3 복합체 작업 × 5모델 (template on 129001 · template-free 129004 · scrambled 129002) · F185/R186 base 9/7 · DPPY 거리"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 9)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.2)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.8)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST)  |  버전 {VERSION} · 로컬 빌드(미투고 · DOI pending)")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.7)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #129  ·  IncP-1 Upf31  ·  AF3 3 JOBS × 5 MODELS = 15 MODELS  ·  OPERATOR vs SCRAMBLED · TEMPLATE-FREE CONTROL")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.4)
    c.drawString(LM + 2, H - 190, "Claude Conjecture #129")
    c.setFont("NotoSerifKR-Black", 20.0)
    c.drawString(LM + 2, H - 227, "독립 컴퓨테이션 감사 — IncP-1 플라스미드 Upf31의")
    c.drawString(LM + 2, H - 260, "operator · base-15 기하와 AF3 15모델")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 7.2)
    c.drawString(LM + 4, H - 284,
                 "Upf31 224 aa (AMR82478.1 / A0A142JWL6) × operator 40 bp dsDNA (CP014846.1:18190–18229) vs 조성 동일 scrambled 40 bp dsDNA")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 6.5)
    c.drawString(LM + 4, H - 301,
                 "— “조성 동일 무작위 DNA 대비 5/5 서열 특이적 도킹(템플릿 ON·FREE) — 그러나 절대 ipTM 0.30–0.42 중저신뢰, 방향성 6:4, DPPY→base 15 ≥16.6 Å”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.6)
    c.drawString(LM + 4, H - 318,
                 "AF3 체인 검증: A = Upf31 (224 aa, MET…AVE; 224 tokens) · B = 40 nt plus 가닥 DNA (40 tokens) · C = 40 nt 상보 가닥 DNA (40 tokens) — 출력 mmCIF 서열·토큰 수로 확인")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 336, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 356, "핵심 수치 — Phase 1 기록 + Phase 2 AF3 15모델", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 122
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("ipTM · operator vs scrambled", "0.35–0.36 · 0.30–0.42", "vs 0.12–0.14 · 5/5 완전 분리\nop (템플릿 ON) · opnt (템플릿-프리)", GREEN),
        ("PAE 최소 A→DNA", "5.40–6.56 Å", "vs 23.13–31.23 Å\nDNA→A 8.31–11.08 vs 27.14–31.59 Å", TEAL),
        ("F185 / R186 → base 9 / 7", "1.67–2.51 Å", "F185 pos 12–13 · R186 base 7 (9/10)\nbase 15 염기 접촉 0/15 (최근접 5.11–8.10 Å)", GOLD_DARK),
        ("DPPY → base 15", "16.62–20.49 Å", "근접 뉴클레오타이드 10.55–14.60 Å\n먼 쪽 84.76–91.41 Å · 직접 메틸화 기하 아님", TERRA),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.3)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 12.8 if len(val) <= 12 else 9.6)
        c.drawString(cx + 6, py + ph - 50, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 4.9)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 68 - k * 9, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 588, 2.2, 44, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.5)
    c.drawString(LM + 18, H - 548,
                 "“정확한 주장은 ‘조성 동일 무작위 DNA 대비 5/5 서열 특이적 도킹 신호’까지다 — AF3는")
    c.drawString(LM + 18, H - 561,
                 "operator 위 Upf31 도킹을 템플릿 없이도 재현하지만, 절대 ipTM은 중저신뢰이고 base 15 염기는")
    c.drawString(LM + 18, H - 574,
                 "촉매 DPPY에서 ≥16.6 Å 떨어져 있다.”  — Ⅲ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.4)
    c.drawString(LM + 18, H - 588, "본 논문 Ⅲ장 결과 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 670, W - 2 * LM - 8, 56
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("operator 도킹 (상대)", "5/5 완전 분리", "ON·FREE 모두 · 0.30–0.42\nvs 0.12–0.14", GREEN),
        ("템플릿 순환 우려", "DNA 도킹 해소", "opnt 129004 재현\nfold 자체는 템플릿", GOLD_DARK),
        ("base 15 메틸화 기하", "미지지", "DPPY→base 16.6–20.5 Å\nD92→base 17.9–21.6 Å", TERRA),
        ("절대 신뢰도·방향성", "중저신뢰 · 6:4", "ipTM 0.30–0.42\nFWD 6 / FLIP 4 · 습식 미검증", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 7.0)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.5)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.1)
        for k, line in enumerate(verdict.split("\n")):
            c.drawString(cx + 8, vy + 17 - k * 7.2, line)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-28 (KST)", LM + 4),
        ("작성일", "2026-12-28", LM + 104),
        ("업데이트", UPDATE_TS, LM + 176),
        ("버전", VERSION, LM + 340),
        ("작성", "Gilboda (@gilboda1), Ph.D.", LM + 394),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.2)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 6.8 if lab != "작성" else 6.0)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 7.2)
    c.drawString(LM + 4, 89, "로컬 프리프린트 패키지(Preprint, 미투고 · DOI pending) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · 작성: Gilboda (@gilboda1), Ph.D.")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 5.9)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색된 공개 인덱스)  ·  local build pending release / DOI pending")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01_analyze_af3_10models.py로 원시 AF3 출력에서 재계산 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © Gilboda")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.6)
    c.drawString(LM, H - 46, "Claude Conjecture #129 독립 감사 — IncP-1 Upf31 · operator/base-15 기하 · AF3 3작업 15모델 (129001 · 129004 · 129002)")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  로컬 패키지(미투고 · DOI pending)  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="Gilboda (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #129 독립 감사 — Upf31 operator/base-15 기하, AF3 3작업 15모델, DPPY 거리",
                                 keywords="Claude Conjecture 129; Upf31; IncP-1; Dam methyltransferase; DPPY; operator; base 15; AlphaFold 3; AlphaFold Server; template-free control",
                                 creator="Gilboda (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract + doc info =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #129(버전 3, 2026-12-17; <code>conjectures.claude.com/genome-gazing/129</code>; "
        "<code>content_sha256 157a30a4…b54be8</code>; status conjecture/Open)는 «플라스미드 억제자 Upf31이 자기 결합 자리 밖 일정한 거리의 DNA를 메틸화할 수 있다»고 묻는다[1]. "
        "카드 요지: IncP-1 플라스미드에서 제안된 결합 자리(18 bp <code>ATCG-N<sub>10</sub>-CGAT</code> operator)의 중심에서 15번째 염기(A 또는 C)가 "
        "공개 bisulfite·PacBio·nanopore 읽기에서 자주 변형되어 있다. Upf31은 N6-아데닌 메틸전달효소(Dam 계열, 모티프 IV <b>DPPY 92–95</b>)로 주석되지만, "
        "복제한 Upf31 단독은 <i>E. coli</i>에서 검출 가능한 메틸화를 내지 않았다[2]. 이 감사는 공개 기록과 AlphaFold 3(AF3, AlphaFold Server)로 검증 가능한 부분만 다룬다.", "abstract"))
    st.append(P(
        "<b>방법.</b> <i>Phase 1(공개 기록 재검증):</i> GenBank/RefSeq/UniProt/InterPro/AFDB 기록, 플라스미드 <code>CP014846.1</code>(60,711 bp)·<code>NZ_OR146256.1</code>(pBP136)의 "
        "operator 정규식 탐색, base-15 기하, 모티프·동족체 보존(UniProt IPR012327 127개, 200–245 aa), AFDB pLDDT·템플릿 기록. "
        "<i>Phase 2(AF3):</i> <b>복합체 3작업 × 5모델 = 15모델</b> — (i) <code>op</code>, seed <b>129001</b>: Upf31(224 aa) + operator 40 bp dsDNA(<code>CP014846.1:18190–18229</code>), "
        "<code>useStructureTemplate: true</code>; (ii) <code>opnt</code>, seed <b>129004</b>: 같은 복합체, <code>useStructureTemplate: false</code>(템플릿-프리 대조; <code>templates/</code> 없음); "
        "(iii) <code>sc</code>, seed <b>129002</b>: Upf31 + 조성 동일 scrambled 40 bp dsDNA(operator 모티프 없음), 템플릿 ON. "
        "모든 지표는 원시 AF3 출력에서 Python으로 재계산했다. <b>체인 귀속은 출력 mmCIF 서열과 full-data 토큰 수로 확인: "
        "A = Upf31(224 aa, MET…AVE; 224 tokens), B = 40 nt plus 가닥 DNA(40 tokens), C = 40 nt 상보 가닥 DNA(40 tokens)</b> — 입력 순서를 가정하지 않는다.", "abstract"))
    st.append(P(
        "<b>결과.</b> (1) <b>Phase 1은 서열·기하 핵심을 재현한다.</b> <code>CP014846.1</code>에 <code>ATCG-N<sub>10</sub>-CGAT</code> operator <b>16개</b>(배열 38125–38243, 59586–59673, 중첩 18201→18245 44 bp); "
        "upf31 시작코돈 36 bp 상류의 operator는 18201–18218 <code>ATCGTCAGAAATGGCGAT</code>이고, base 15는 <b>양 가닥 모두 C</b> — plus 방향 게놈 <b>18224 C</b>, minus 방향 <b>18195 C</b>(plus는 G) — 로 창 35번째, "
        "operator 중심(20.5)에서 <b>14.5 bp = 1.38바퀴 ≈ 49 Å</b>. 촉매 <code>DPPY</code> 92–95는 127 동족체에서 완전 불변(D 127/127, P 127/127, P 126/127, Y 127/127), "
        "<b>F185는 방향족 125/127(98.4%)</b>(F 80, Y 45; ≥90% 11/11), <b>R186은 Arg 71/127(55.9%)</b>(≥90% 11/11). AFDB 모델 <code>AF-A0A142JWL6-F1</code> v6(pLDDT 평균 89.78)은 "
        "<b>N6-아데닌 MTase 템플릿 4건</b>(2DPM, 2G1P, 4RTQ, 1YF3)에 기대므로 폴드는 템플릿 순환이다. 운용 메틸화 통계(bisulfite 31%, PacBio 96/99, nanopore 57% vs 12%)와 "
        "824 계통 공변은 재계산하지 못했다(<b>[미확인]</b>). "
        "(2) <b>AF3 15모델.</b> <b>operator 복합체는 셔플 대조와 모든 인터페이스 지표에서 5/5 완전 분리되며, 템플릿 유무 모두에서 그렇다.</b> "
        "템플릿 ON <code>op</code>: ipTM <b>0.35–0.36</b>, pTM 0.76–0.77, chain-pair ipTM A–DNA 0.33–0.35, PAE 최소 A→DNA <b>5.40–5.84 Å</b>, DNA→A <b>9.38–10.61 Å</b>, "
        "A pLDDT all-atom <b>88.74–90.13</b>(Cα 92.18–93.45), DNA pLDDT <b>58.66–62.51</b>, 접촉(&lt;4 Å) <b>119–170 원자쌍</b>. "
        "템플릿-프리 <code>opnt</code>: ipTM <b>0.30–0.42</b>(m0 <b>0.42</b>, 15모델 중 최고), pTM 0.75–0.78, pair ipTM A–B 0.28–0.40 / A–C 0.29–0.41, "
        "PAE 최소 A→DNA <b>5.47–6.56 Å</b>, DNA→A <b>8.31–11.08 Å</b>, A pLDDT <b>88.39–88.78</b>(Cα 91.89–92.26), DNA pLDDT <b>57.89–61.08</b>, 접촉 <b>100–132</b>. "
        "셔플 <code>sc</code>: ipTM <b>0.12–0.14</b>, pTM 0.67–0.68, pair ipTM 0.04–0.08, PAE 최소 A→DNA 23.13–31.23 Å, DNA→A 27.14–31.59 Å, "
        "A pLDDT 86.46–87.70(Cα 90.43–91.57), DNA pLDDT 55.45–57.82, 접촉 100·65(m0–m1)·<b>0</b>(m2–m4). "
        "(3) <b>인터페이스.</b> operator 10모델 모두에서 같은 세 구간(10–14, 155–160, 184–197)이 DNA를 접촉한다. "
        "<b>F185는 operator 12–13번(염기쌍 9–8)을 1.67–2.58 Å(all-atom)/2.45–2.95 Å(base)에 접촉</b>하고, <b>R186은 염기 7(C27 또는 B27; 9/10에서 base-only 2.69–3.61 Å)</b>에 앉는다 — "
        "원문의 Phe185↔base 9, Arg186↔base 7 배치와 일치. <b>base 15 염기(창 35)는 15모델 어디서도 단백질에서 4 Å 안에 오지 않는다</b>(최근접 R157 주사슬 O, 5.11–8.10 Å). "
        "(4) <b>거리.</b> operator 10모델 모두에서 촉매 <b>DPPY 92–95는 base-15 쪽에 있다</b>: DPPY→근접 base-15 뉴클레오타이드 <b>10.55–14.60 Å</b>(당-인산 포함), "
        "DPPY→근접 base-15 염기 <b>16.62–20.49 Å</b>, D92→염기 <b>17.85–21.58 Å</b>; 먼 쪽 base-15 뉴클레오타이드는 84.76–91.41 Å. "
        "이는 <b>직접 메틸 전달 기하(약 3–4 Å)와는 거리가 멀다</b>: 정적 모델에서 AF3는 Upf31 자체 DPPY 포켓에 의한 base 15 메틸화를 지지하지 않는다. "
        "다만 템플릿 ON 작업에서는 R157 주사슬이 인접 base-15 뉴클레오타이드의 인산에 0.61–1.33 Å(2 Å 미만 5–11쌍)로 겹치는데 AF3는 <code>has_clash = 0.0</code>로 보고한다. "
        "(5) <b>방향.</b> operator는 의사-회문 구조라 <b>operator 모델 10개 중 6개는 정방향</b>(DPPY가 plus 가닥 base-15 C, B35를 향함; op m1–m4, opnt m0–m1), "
        "<b>4개는 180° 반전</b>(DPPY가 minus 가닥 base-15 C, C35를 향함; op m0, opnt m2–m4) — 어느 가닥의 base-15 C가 촉매 루프에 가까운지 AF3로는 정해지지 않는다. "
        "(6) <b>템플릿 순환.</b> 템플릿-프리 작업(<code>useStructureTemplate: false</code>, templates 없음)이 operator 도킹 신호를 5/5 재현한다(단일 최고 ipTM 0.42, 최저 DNA→A PAE 8.31 Å 포함) — "
        "Phase 1의 AFDB 폴드 템플릿 순환 우려는 DNA 도킹으로 확장되지 않는다.", "abstract"))
    st.append(P(
        "<b>결론.</b> AF3는 <b>조성 동일 scrambled 40 bp DNA 대비 Upf31의 operator 서열 특이적 도킹 신호</b>(템플릿 ON·FREE 모두 5/5 완전 분리)를 지지하고, "
        "F185/R186을 operator 바깥쪽 염기쌍 9·7에 놓는다. 그러나 <b>결합을 입증하지는 않는다</b>: 절대 ipTM(0.30–0.42)은 중저신뢰 구간이고, 방향성(어느 가닥의 base-15 C인지)은 6:4로 모호하며, "
        "base 15 염기는 촉매 DPPY 루프에서 16.6 Å 이상(염기 기준)으로 직접 메틸 전달 기하가 아니고, 메틸화 화학·SAM 보조인자·파트너 효소는 시험하지 않았다. "
        "정확한 주장은 <b>«조성 동일 무작위 DNA 대비 5/5 서열 특이적 operator 도킹 신호 — operator 모델 10/10에서 일관된 C-말단 헬릭스 염기 접촉, 다만 절대 신뢰도는 중저신뢰이고 방향성 모호»</b>까지다. "
        "습식 검증 없음; 작업당 5모델은 한 seed로 독립 반복이 아니다.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P("<b>키워드:</b> Claude Conjecture #129 · Upf31 · IncP-1 플라스미드 · Dam 메틸전달효소 · DPPY 모티프 · operator DNA · base 15 · AlphaFold 3 · AlphaFold Server · 템플릿-프리 대조 · 구조 감사", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #129 독립 컴퓨테이션 감사 — IncP-1 플라스미드 Upf31: operator·base-15 기하와 3작업(15모델) AF3 operator-vs-scrambled DNA 시험(템플릿-프리 대조 포함), 촉매 DPPY 루프까지의 거리"],
        ["저자 · ORCID", "Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음 · 로컬 git 저장소 <code>publish/upf31-129-audit/</code>"],
        ["상태", "로컬 preprint 빌드 — 단일 로컬 커밋; <b>외부 push·Release·DOI 없음</b> (local build pending release / DOI pending)"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-27 (KST) Phase-1 공개 스냅샷 + AF3 복합체 작업 129001·129002(2026-12-27) 및 129004(2026-12-28)"],
        ["AF3 입력", "복합체 3작업 제출: (i) Upf31(224 aa)+operator 40 bp dsDNA, <code>useStructureTemplate: true</code>, seed <b>129001</b>; (ii) 같은 복합체, <code>useStructureTemplate: false</code>, seed <b>129004</b>; (iii) Upf31+조성 동일 scrambled 40 bp dsDNA, 템플릿 ON, seed <b>129002</b> — 각 5모델 = 15모델. 단량체 템플릿-프리 입력(seed 129003)은 준비만, 미제출"],
        ["AF3 체인 귀속", "<b>A = Upf31(224 aa, MET…AVE; 1797 중원자; 224 tokens) · B = 40 nt plus 가닥 DNA(827 중원자; 40 tokens) · C = 40 nt 상보 가닥 DNA(815 중원자; 40 tokens)</b> — 출력 mmCIF <code>label_asym_id</code> 서열·full-data 토큰 수로 15/15 확인"],
        ["템플릿", "AF3 템플릿 히트(op·sc 동일): <b>2DPM ×2(query 2–84, 51–170), 7M6B ×2(query 1–79, 56–177)</b> — 전부 N6-아데닌 MTase, DNA 템플릿 없음. <code>opnt</code>: <b>templates/ 디렉터리 없음, 히트 0</b>; 15개 mmCIF 모두 <code>_ma_template</code> 행 0"],
        ["라이선스", "코드 MIT · 문서·표·그림 CC BY 4.0 · AF3 파생 데이터는 AlphaFold Server Output Terms of Use"],
        ["정직성 고지", "검색된 공개 인덱스(Zenodo·GitHub·Europe PMC·OpenAlex·웹, 2026-12-27)에서 #129 선행 감사 0팀 — 우선권 주장 아님(X 미검색). 운용 bisulfite/PacBio/nanopore 통계·824 계통 공변 [미확인]. 습식 실험 없음. operator 작업의 절대 ipTM은 중저신뢰(템플릿-프리 0.30–0.42, ON 0.35–0.36)."],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.0.0</b>", f"2026-12-28<br/><b>업데이트: {UPDATE_TS}</b>",
         "초판(로컬 전용 패키지, <code>publish/upf31-129-audit/</code>; 미투고 · DOI pending). "
         "Phase 1 재검증(Upf31 224 aa, operator 16개, base-15 기하 14.5 bp, DPPY 보존, F185/R186 보존, AFDB 템플릿 순환). "
         "<b>AF3 복합체 3작업 × 5모델 = 15모델</b>(operator 템플릿 ON 129001; operator 템플릿-프리 129004; scrambled 129002) 원시 출력 전수 재계산 — "
         "<b>체인 귀속을 출력 mmCIF 서열과 토큰 수로 확인(A=Upf31, B=40 nt plus-가닥 DNA, C=40 nt 상보 DNA)</b>. 템플릿-프리 대조로 DNA 도킹의 템플릿 순환 우려 해소·방향성 6:4 모호·base 15 ≥16.6 Å 간격 보고. "
         "그림 1–4(300 dpi PNG+PDF), 15모델 전체 표(부록 A), 주장별 판정(부록 B), 용어(부록 C)."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 3작업(15모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #129가 주장하는 것"))
    st.append(P(
        "Claude Conjecture #129(Anthropic, 버전 3, 2026-12-17; <code>conjectures.claude.com/genome-gazing/129</code>; status conjecture/Open; <code>content_sha256 157a30a4…b54be8</code>)는 "
        "«플라스미드 억제자 Upf31이 자기 결합 자리 밖 일정한 거리의 DNA를 메틸화할 수 있다»고 제안한다[1]. 카드는 «IncP-1 플라스미드에서 Upf31을 암호화하면, "
        "제안된 결합 자리 중심에서 15번째 염기(아데닌이든 시토신이든)가 자주 변형된다»고 적는다. 근거는 관찰·유전체 통계다: "
        "bisulfite 13,838 reads에서 base 15 저항 C 31% vs 다른 거리 0.3–1.2%, 플라스미드 C 32,766 스캔에서 저항 C 18개 전부 base 15; "
        "PacBio 중합효소 정지 96/99(A/C, base 15) vs G 0/19; nanopore 변형 호출 upf31 온전 57% vs transposon 결손 12%; "
        "824 lineage 정렬에서 C-말단 헬릭스 Phe185·Arg186이 operator 염기 9·7과 공변; ESMFold2 복합체 8개 중 6개 모델링. "
        "Upf31 자체는 DNA 메틸라제(Dam 계열, <b>DPPY</b> 모티프 IV)로 주석되지만, 복제한 Upf31 단독은 <i>E. coli</i>에서 메틸화가 검출되지 않았다[2].", "body"))
    st.extend(h2("1.2 이 감사의 범위와 선행 감사"))
    st.append(P(
        "감사는 두 부분이다. <b>Phase 1</b>은 공개 서열·구조 기록이 정하는 것 — Upf31 서열과 좌표, operator 지도, base 15 기하, 촉매 모티프와 F185/R186 보존, AFDB 모델의 템플릿 출처 — 를 재검증한다. "
        "<b>Phase 2</b>는 AlphaFold 3(AF3, AlphaFold Server)가 구조 가설, 곧 «Upf31이 operator에 특이적으로 도킹하고 촉매 루프가 base 15에 작용할 위치에 오는가»를 지지하는지 묻는다. "
        "<b>operator 40 bp dsDNA + 템플릿 ON</b>(<code>op</code>, seed 129001), <b>같은 복합체 템플릿 없음</b>(<code>opnt</code>, seed 129004), "
        "<b>조성 동일 scrambled 40 bp dsDNA 대조</b>(<code>sc</code>, seed 129002)의 3작업 × 5모델 = 15모델을 돌렸다.", "body"))
    st.append(P(
        "<b>선행 감사(범위 한정).</b> 2026-12-27 공개 인덱스(GitHub 저장소·이슈, Zenodo «Claude Conjectures» 36레코드 전수 포함, Europe PMC, OpenAlex, 웹 검색)에서 "
        "<b>#129 선행 독립 감사 0팀</b>; X는 검색하지 않았다. GitHub «conjecture-129» 히트 2건은 무관한 저장소(Lean 증명, 참고문헌 모음)뿐이다. 우선권 주장이 아니다.", "body"))

    # ================= Ⅱ. 방법 =================
    st.extend(h1("Ⅱ", "방법"))
    st.extend(h2("2.1 Phase 1 — 공개 기록 재검증"))
    st.append(P(
        "Phase 1 감사(2026-12-27 16:05–16:25 KST)는 NCBI GenBank/RefSeq/GenPept(<code>CP014846.1</code>, <code>NZ_OR146256.1</code>, <code>AMR82478.1</code>), "
        "UniProt/UniParc(<code>A0A142JWL6</code>, <code>A0A4D4JHJ0</code>), InterPro/PANTHER/Gene3D, GenPept의 NCBI CDD 주석, AlphaFold DB v6(<code>AF-A0A142JWL6-F1</code>), "
        "UniProt <code>xref:interpro-IPR012327</code> 길이 200–245(387서열 다운로드, 전장 정렬 ≥150잔기·≥40% 동일성으로 127개 유지)를 조회했다. "
        "operator 모티프는 정규식 <code>ATCG.{10}CGAT</code>으로 <code>CP014846.1</code>·<code>NZ_OR146256.1</code> 양 가닥에서 찾았고, base-15 좌표는 18 bp operator 끝에서 6 bp 뒤(중심에서 14.5 bp)로 계산했다. "
        "AFDB 템플릿 행은 mmCIF <code>_ma_template_details</code>/<code>_ma_template_ref_db_details</code>에서 읽었다. 결과는 "
        "<code>results/sequence_verification.json</code>, <code>homolog_conservation.json</code>, <code>novelty_audit.json</code>과 요약 <code>phase1_headline.json</code>에 있다.", "body"))
    st.extend(h2("2.2 Phase 2 — AlphaFold Server 작업, 입력, 체인 귀속"))
    st.append(P(
        "AlphaFold Server(alphafoldserver.com; dialect <code>alphafoldserver</code>, version 3)에 검증한 Upf31 서열(224 aa, <code>AMR82478.1</code>; 서열 문자열 SHA-256 <code>b2ce5a32…d6e9</code>)로 "
        "복합체 3작업을 제출했다. 각 작업은 단백질 체인 1개(<code>count: 1</code>)와 <code>dnaSequence</code> 체인 2개(<code>count: 1</code>씩; duplex 객체가 아님)로 구성된다.", "body"))
    t_jobs = [
        ["작업", "작업 이름 · seed", "템플릿", "DNA 두 가닥 (5′→3′)", "모델"],
        ["<b>op</b>", "<code>UPF31_129_operator_complex_40bp</code> · <b>129001</b>", "ON", "B <code>ACTTGGCCAGCATCGTCAGAAATGGCGATGCTGTCAAGGA</code><br/>C <code>TCCTTGACAGCATCGCCATTTCTGACGATGCTGGCCAAGT</code>", "5"],
        ["<b>opnt</b>", "<code>UPF31_129_operator_40bp_notemplate</code> · <b>129004</b>", "<b>OFF</b>", "같은 operator 40 bp 쌍 (B, C 위와 동일)", "5"],
        ["<b>sc</b>", "<code>UPF31_129_scrambled_complex_40bp</code> · <b>129002</b>", "ON", "B <code>GTACGGGGAGCAGAATCTGAAGGACTATTCCGCTTCCGAA</code><br/>C <code>TTCGGAAGCGGAATAGTCCTTCAGATTCTGCTCCCCGTAC</code>", "5"],
    ]
    st.append(table_block(3, "AF3 복합체 3작업 입력 (5모델씩 = 15모델) · <code>useStructureTemplate</code> = ON/OFF", make_table(t_jobs, [28, 142, 30, 273, 30], font_size=6.2, leading=8.4)))
    st.append(P(
        "operator 40 bp 창은 <code>CP014846.1:18190–18229</code>(plus 가닥; minus는 역상보)이고, operator 18201–18218은 창 12–29번, 두 base-15 후보는 양 가닥 창 35번(둘 다 C)이다. "
        "scrambled 40-mer는 염기 조성을 정확히 맞추고(11 A, 9 C, 12 G, 8 T; GC 52.5%), <code>ATCG-N<sub>10</sub>-CGAT</code> 모티프가 없고, operator 창과 7 nt 이상 substring을 공유하지 않으며, 동일성 16/40이다. "
        "단량체 템플릿-프리 입력(<code>useStructureTemplate: false</code>, seed 129003)은 제출하지 않았다. 패키지 <code>inputs/</code> JSON 3종은 각 실행의 <code>job_request.json</code>과 내용이 같다(파싱 JSON 동등; <code>packaged_input_identical: true</code>).", "body"))
    t_chain = [
        ["체인", "mmCIF <code>label_asym_id</code> 내용", "서열 근거 (15/15 모델)", "중원자 · 토큰", "결론"],
        ["<b>A</b>", "단백질 224 aa", "CA 원자 서열이 Upf31(MET…AVE)과 동일", "1797 · <b>224</b>", "Upf31"],
        ["<b>B</b>", "40 nt DNA", "P 원자 서열이 각 작업 plus 가닥 40-mer와 동일", "827 · <b>40</b>", "plus 가닥 (5′→3′)"],
        ["<b>C</b>", "40 nt DNA", "P 원자 서열이 역상보와 동일", "815 · <b>40</b>", "상보 가닥"],
    ]
    st.append(table_block(4, "체인 귀속 검증 — 출력 mmCIF 서열과 full-data 토큰 수로 확인(15/15 모델)", make_table(t_chain, [22, 92, 214, 76, 99], font_size=6.6, leading=8.9)))
    st.append(P(
        "<code>scripts/01_analyze_af3_10models.py</code>는 모든 모델에서 위 서열·토큰·원자 수를 assert한 뒤에야 지표를 계산한다. "
        "summary의 <code>chain_ids</code>는 <code>[A, B, C]</code>이므로 <code>chain_pair_piptm[0][1]</code>은 A–B, <code>chain_pair_pae_min[0][1]</code>은 A→B이다.", "body"))
    st.extend(h2("2.3 재계산 지표 정의"))
    st.append(P(
        "• <b>신뢰도:</b> summary-confidences JSON의 <code>iptm</code>, <code>ptm</code>, <code>ranking_score</code>, <code>has_clash</code>, <code>chain_iptm</code>, "
        "chain-pair <code>chain_pair_iptm</code>(A–B, A–C, B–C)와 <code>chain_pair_pae_min</code>. «PAE 최소 A→DNA»는 모델별 <code>[A][B]</code>·<code>[A][C]</code>의 최솟값 "
        "(범위는 모델 5 × 가닥 2 = 10개 항목 전체의 최소–최대로도 병기), «DNA→A»는 <code>[B][A]</code>·<code>[C][A]</code>의 최솟값이다. "
        "• <b>pLDDT:</b> mmCIF B-factor 원자 가중 평균 — 단백질 A all-atom(1797 중원자), A Cα(224개), DNA(B+C 전체 원자). 구간 평균(헬릭스 184–199, DPPY 92–95, F185, R186, D92)은 잔기 원자 평균. "
        "• <b>접촉:</b> 중원자 거리; «접촉 &lt;4 Å»는 단백질–DNA 원자쌍 수; 접촉 잔기는 어느 원자라도 DNA에서 4 Å 안인 Upf31 잔기; 염기 접촉은 염기 원자만(골격 P/O5′/C5′/C4′/O4′/C3′/O3′/C2′/O2′/C1′ 제외). "
        "2 Å·1.5 Å 미만 원자쌍 수와 최소 단백질–DNA 원자 거리도 기록. "
        "• <b>F185/R186과 operator 염기쌍:</b> 잔기 185·186에서 각 DNA 뉴클레오타이드·염기까지 최소 원자 거리; operator 염기쌍 껍질 k(k=1 중심 … 9 말단 <code>ATCG…CGAT</code>)는 양 가닥 염기의 최솟값. "
        "• <b>base 15:</b> 창 35번 두 후보 — B35(C; 게놈 18224, plus 방향)와 C35(C; 게놈 18195, minus 방향; plus 짝은 창 6번 G; B35는 C6과 염기쌍). DPPY(92–95)·D92에서 각 후보 뉴클레오타이드(전 원자)와 염기(염기 원자만)까지의 거리, "
        "그리고 각 후보에 가장 가까운 단백질 원자를 보고한다. <b>방향</b>은 F185 뉴클레오타이드 접촉으로 정한다: F185가 C12/C13 접촉 = <i>정방향</i>(DPPY가 plus 가닥 base-15 C, B35 쪽), F185가 B12/B13 접촉 = <i>반전</i>(DPPY가 minus 가닥 base-15 C, C35 쪽). "
        "• <b>템플릿:</b> 각 작업의 <code>templates/</code> 디렉터리 존재 여부, 템플릿 히트 JSON의 질의 범위, 템플릿 mmCIF <code>_entry.id</code>. <code>opnt</code>는 <code>templates/</code>가 없고 CIF에 <code>_ma_template</code> 행이 없다.", "body"))
    st.append(P(
        "모든 계산은 로컬 원자료(<code>research/upf31-129/</code>, <code>--af3-root</code>로 변경)만 읽고 <code>results/af3_10model_table.{json,csv}</code>, <code>af3_summary.json</code>, <code>verified_numbers.json</code>을 쓴다.", "body"))

    # ================= Ⅲ. 결과 =================
    st.extend(h1("Ⅲ", "결과"))
    st.extend(h2("3.1 Phase 1 — 재현되는 것, 안 되는 것, 새로운 것 (그림 2)"))
    st.append(P(
        "• <b>Upf31 서열·좌표.</b> <code>CP014846.1</code>(<i>Cupriavidus nantongensis</i> X1 플라스미드, 60,711 bp) <code>complement(17491..18165)</code>, locus <code>A2G96_31905</code>, "
        "번역이 <code>AMR82478.1</code>과 100% 동일(224 aa; UniProt <code>A0A142JWL6</code> = <code>A0A4D4JHJ0</code>, RefSeq <code>WP_062804243.1</code>, REBASE 143292). "
        "두 번째 참조 플라스미드 <code>NZ_OR146256.1</code>(pBP136, 42,389 bp)은 <code>15812..16486</code>(+)에 224 aa Upf31(<code>WP_011666394.1</code>), AMR82478.1과 89.7% 동일, F185/R186 존재, operator 16개. "
        "• <b>operator 지도.</b> <code>CP014846.1</code>의 <code>ATCG-N<sub>10</sub>-CGAT</code> 16개: 11099, <b>18201</b>, 18245, 30763, 34679, 34711, 34757, 38125, 38153, 38197, 38243, 44945, 44973, 59586, 59635, 59673 — "
        "배열 18201→18245(44 bp), 38125–38243(28·44·46 bp), 59586–59673(49·38 bp). upf31 바로 위 operator는 <b>18201–18218 <code>ATCGTCAGAAATGGCGAT</code></b>, upf31 시작코돈(18165)에서 근단 36 bp 상류; 둘째는 18245–18262 <code>ATCGCCAGGAACGGCGAT</code>. "
        "• <b>base-15 기하.</b> 중심 20.5(게놈 18209.5); operator 3′ 끝 18218 → 5 bp 간격 → <b>base 15 = 창 35번</b>: plus 방향 <b>C(게놈 18224)</b>, minus 방향 <b>C(게놈 18195; plus 가닥은 G)</b>. "
        "중심→base 15 = <b>14.5 bp = 1.38바퀴 ≈ 49 Å</b>(B-DNA 34.3°/bp, 3.4 Å/bp). 양 가닥 모두 C이므로 이 operator에서 «A 또는 C»는 C이다. 플라스미드 전체 base-15 C는 14개(plus 11, minus 3), pBP136은 11개(plus 4, minus 7). "
        "• <b>촉매·특이성 잔기.</b> NCBI CDD <b>Region 2–167 Dam(COG0338)</b>; InterPro IPR012327(MeTrfase_D12)/IPR029063/PANTHER PTHR30481/Gene3D 3.40.50.150; 모티프 IV <b><code>DPPY</code> 92–95</b>. "
        "UniProt IPR012327 동족체 127개(200–245 aa; 정렬 ≥150잔기·≥40% 동일성)에서 D92 127/127, P93 127/127, P94 126/127, Y95 127/127. "
        "<b>F185는 방향족 125/127(98.4%)</b>(F 80, Y 45, R 1, A 1), <b>R186은 Arg 71/127(55.9%)</b>(T 24, I 17, N 14, K 1); 동일성 ≥90% 11개에서는 둘 다 11/11 F/R이다. "
        "• <b>AFDB 모델·템플릿 순환.</b> <code>AF-A0A142JWL6-F1</code> v6: 224 aa, pLDDT 평균 <b>89.78</b>, 중앙 93.38, 70.5% ≥90; 92–95 pLDDT 92.7/89.5/83.3/81.1, F185 84.2, R186 86.7; "
        "C-말단 <b>헬릭스 184–199</b> 안에 F185·R186. <code>_ma_template_details</code>는 <b>N6-아데닌 MTase 템플릿 4건 — 2DPM(DpnM), 2G1P/4RTQ(<i>E. coli</i> Dam–DNA), 1YF3(T4 Dam–DNA)</b> — 이므로 AFDB Dam 폴드는 템플릿에서 왔다. "
        "• <b>AF3 복합체 템플릿.</b> 템플릿 ON 작업(op, sc)은 같은 4 히트 — <b>2DPM ×2(query 2–84, 51–170), 7M6B ×2(query 1–79, 56–177)</b>(7M6B = <i>Caldicellulosiruptor bescii</i> Mcbe1, EC 2.1.1.72, CASP14 표적) — 단백질 전용 N6-아데닌 MTase, <b>DNA 템플릿 없음</b>. 템플릿-프리 작업 <code>opnt</code>는 <b>templates/ 없음</b>. "
        "• <b>재현 못 한 것([미확인]).</b> bisulfite 4,271/13,838(31%) vs 0.3–1.2%; 32,766 C 스캔·저항 C 18; PacBio 96/99, 0/19, 21/21; nanopore 385/671(57%) vs 24/202(12%), 149/7,808; "
        "824 lineage 공변(Phe185↔base 9, Arg186↔base 7; held-out 74/76·77/77; 52/62); ESMFold2 6/8; 숙주 모티프 methylome. 읽기 수준 재분석 또는 비공개 정렬이 필요하다.", "body"))
    t_p1 = [
        ["#", "원문 주장 [1]", "이 감사의 실측(공개 기록)", "판정"],
        ["1", "upf31은 IncP-1 플라스미드 유전자, 예측 메틸라제; 복제 단독은 비활성", "CP014846 complement(17491..18165) = AMR82478.1 224 aa; CDD Dam 2–167; DPPY 92–95; Elg 2025 음성[2]", "<b>지지</b>"],
        ["2", "operator 18 bp <code>ATCG-N<sub>10</sub>-CGAT</code>, 배열 존재", "CP014846 16개(배열 38125–38243, 59586–59673, 18201→18245); pBP136 16개", "<b>지지</b>"],
        ["3", "변형 염기 = operator 중심에서 15번째", "창 35번 양 가닥 C; 14.5 bp = 1.38바퀴 ≈ 49 Å", "<b>지지</b>(기하)"],
        ["4", "bisulfite 31%, 13,838 reads; 32,766 C 스캔", "재분석 안 함", "<b>[미확인]</b>"],
        ["5", "PacBio 96/99 정지", "재분석 안 함", "<b>[미확인]</b>"],
        ["6", "nanopore 57% vs 12%", "재분석 안 함", "<b>[미확인]</b>"],
        ["7", "Phe185↔base 9, Arg186↔base 7 공변(824 lineage)", "보존 방향은 지지(F185 98.4% 방향족, R186 55.9% R; ≥90% 11/11); 정렬 비공개 — AF3는 F185→base 9, R186→base 7", "<b>부분 / [미확인]</b>"],
        ["8", "Upf31 = N6-아데닌 MTase(Dam fold, DPPY)", "CDD Dam 2–167; IPR012327; DPPY 127/127; 템플릿-프리 opnt가 같은 접촉 재현", "<b>지지</b>"],
        ["9", "AFDB 모델 fold", "템플릿 2DPM·2G1P·4RTQ·1YF3 — 전부 Dam MTase(순환); opnt로 DNA 도킹은 검정", "순환 — 이제 검정됨"],
        ["10", "ESMFold2 6/8 복합체, 5/8 통과", "원문 데이터만 있음", "<b>[미확인]</b>"],
    ]
    st.append(table_block(5, "Phase 1 주장별 재검증 요약", make_table(t_p1, [18, 110, 288, 87], font_size=6.3, leading=8.4)))
    st.append(figure_block(2, "fig2_phase1_sequence_geometry.png",
                           "Phase 1 — (A) 40 bp operator 창(operator 12–29, base-15 자리 35) 모식도, (B) 127 동족체 보존(DPPY 92–95, F185, R186), "
                           "(C) AFDB AF-A0A142JWL6-F1 v6 잔기별 pLDDT(평균 89.78; 헬릭스 184–199), (D) CP014846.1 operator 지도(16자리)와 AFDB/AF3 템플릿 히트. "
                           "출처: results/phase1_headline.json, results/af3_10model_table.json.", width=CONTENT_W))

    st.extend(h2("3.2 AF3 15모델 — 전체·인터페이스 신뢰도 (그림 1; 표 6; 부록 A)"))
    t_af3 = [
        ["지표", "op · operator 템플릿 ON (129001)", "opnt · operator 템플릿-프리 (129004)", "sc · scrambled (129002)", "분리"],
        ["ipTM", "<b>0.35–0.36</b>", "<b>0.30–0.42</b> (m0 <b>0.42</b>)", "<b>0.12–0.14</b>", "operator vs sc 완전 5/5 (두 작업 모두)"],
        ["pTM", "0.76–0.77", "0.75–0.78", "0.67–0.68", "완전 5/5"],
        ["<code>ranking_score</code>", "0.46–0.47", "0.42–0.52", "0.26–0.27", "완전 5/5"],
        ["<code>has_clash</code>", "0.0 (5/5)", "0.0 (5/5)", "0.0 (5/5)", "—"],
        ["chain-pair ipTM A–B", "0.34–0.35", "0.28–0.40", "0.04–0.08", "완전 5/5"],
        ["chain-pair ipTM A–C", "0.33–0.35", "0.29–0.41", "0.04–0.08", "완전 5/5"],
        ["chain-pair ipTM B–C (이중가닥)", "0.40–0.44", "0.40–0.44", "0.33–0.39", "(이중가닥 유지)"],
        ["PAE 최소 <b>A→DNA</b> (10개 가닥 항목)", "<b>5.40–5.84 Å</b>", "<b>5.47–6.56 Å</b>", "<b>23.13–31.23 Å</b>", "완전 5/5"],
        ["PAE 최소 <b>DNA→A</b> (10개 가닥 항목)", "<b>9.38–10.61 Å</b>", "<b>8.31–11.08 Å</b>", "<b>27.14–31.59 Å</b>", "완전 5/5"],
        ["PAE 최소 B–C / C–B (이중가닥)", "1.32–1.53 Å", "1.37–1.50 Å", "1.55–1.70 Å", "—"],
        ["pLDDT 단백질 A all-atom", "<b>88.74–90.13</b>", "<b>88.39–88.78</b>", "<b>86.46–87.70</b>", "완전 5/5"],
        ["pLDDT 단백질 A Cα", "92.18–93.45", "91.89–92.26", "90.43–91.57", "완전 5/5"],
        ["pLDDT DNA (B+C)", "<b>58.66–62.51</b>", "<b>57.89–61.08</b>", "<b>55.45–57.82</b>", "완전 5/5"],
        ["pLDDT 헬릭스 184–199", "79.84–81.40", "79.49–80.54", "75.93–78.74", "완전 5/5"],
        ["pLDDT DPPY 92–95", "88.87–92.32", "88.14–89.13", "85.36–90.15", "대부분"],
        ["<b>접촉 &lt;4 Å (원자쌍)</b>", "<b>119–170</b> (5/5)", "<b>100–132</b> (5/5)", "100(m0), 65(m1), <b>0(m2–m4)</b>", "operator 5/5 &gt; sc"],
        ["2 Å 미만 원자쌍", "5–11 (5/5)", "2–4 (5/5)", "8(m0), 0(m1–m4)", "—"],
        ["최소 단백질–DNA 원자 거리", "0.61–1.33 Å", "1.08–1.94 Å", "0.81(m0), 2.06(m1), 10.94–63.95 Å(m2–m4)", "—"],
    ]
    st.append(table_block(6, "AF3 15모델 요약(작업당 5모델 범위; 체인 A=Upf31, B/C=DNA 가닥)", make_table(t_af3, [96, 108, 108, 106, 85], font_size=6.2, leading=8.4)))
    st.append(P(
        "<b>템플릿-프리 대조가 operator 신호를 재현한다.</b> <code>opnt</code>(seed 129004, 템플릿 없음)의 ipTM <b>0.30–0.42</b> — m0(0.42)는 15모델 중 단일 최고 — pTM 0.75–0.78, PAE 최소 A→DNA 5.47–6.56 Å, DNA→A 8.31–11.08 Å(단일 최저 8.31 Å), 접촉 100–132쌍. "
        "모든 <code>opnt</code> 모델이 모든 <code>sc</code> 모델과 ipTM·pTM·pair ipTM·PAE A→DNA/DNA→A·단백질 pLDDT·DNA pLDDT·접촉에서 완전 분리된다. 따라서 Phase 1의 템플릿 순환 우려는 DNA 도킹으로 확장되지 않는다.", "body"))
    st.append(P(
        "<b>템플릿-프리와 ON은 분포 차이가 아니다(서술적).</b> 평균 ipTM 0.346 vs 0.354, PAE A→DNA 평균 5.58 vs 5.63 Å, 접촉 평균 118 vs 150쌍, A pLDDT 평균 88.55 vs 89.79. "
        "템플릿 ON 작업이 평균적으로 약간 더 자신하지만, 템플릿-프리 작업에 단일 최고 모델(m0 ipTM 0.42)이 있다 — 같은 결합 양식이 템플릿 유무에 따라 샘플링된 것과 정합한다.", "body"))
    st.append(P(
        "<b>절대 신뢰도는 중저신뢰다.</b> ipTM 0.30–0.42(템플릿-프리), 0.35–0.36(템플릿 ON)은 AF3 인터페이스 신뢰도의 보통 «중/고» 범위(약 0.6–0.8 이상) 아래다. "
        "높은 pTM(0.75–0.78)은 잘 예측된 단백질 폴드(chain_ptm A ≈ 0.90)와 DNA 이중가닥(B–C ipTM 0.40–0.44)을 반영할 뿐, 고신뢰 단백질–DNA 인터페이스가 아니다. "
        "그럼에도 operator-vs-scrambled 분리는 5/5로 완전하다(양쪽 operator 작업 모두) — 5 대 5 완전 분리의 정확 양측 순열확률은 2/C(10,5) = 0.0079이며, 작업당 5모델은 한 seed를 공유하므로 서술적이다.", "body"))
    st.append(P(
        "<b>셔플 대조.</b> <code>sc</code> m2–m4는 단백질과 전혀 접촉하지 않고(최소 10.94, 63.85, 63.95 Å) ipTM 0.12–0.13, PAE 27–31 Å이다. "
        "<code>sc</code> m0·m1은 같은 C-말단 헬릭스에 부분 접촉을 만들지만(100·65 원자쌍 &lt;4 Å; m0에 2 Å 미만 8쌍; 접촉 잔기 10, 11, 14, 155, 157, 185, 186, 189, 193, 197 + 2/201) "
        "DNA가 scrambled 염기 위로 비켜 있다(F185는 B29–30 / C7–8, R186은 B30–31 / C10 접촉). 신뢰도는 낮다(ipTM 0.13–0.14, pair ipTM 0.07–0.08, PAE 23–28 Å). "
        "즉 단백질 표면은 단독으로 DNA에 달라붙기 쉽지만, 두 가닥이 모두 관여하는 operator 끝 염기 접촉은 operator DNA에서만 operator 모델 10/10에 나타난다.", "body"))
    st.append(figure_block(1, "fig1_af3_10model_benchmark.png",
                           "AF3 #129 — 3 복합체 작업 × 5모델(seed 129001 / 129004 / 129002): operator 40 bp dsDNA(템플릿 ON·FREE) vs 조성 동일 scrambled 40 bp dsDNA. "
                           "(A) 전체 ipTM(●)·pTM(◇ open), (B) chain-pair ipTM A–B·A–C(●)·B–C(◇), (C) chain-pair PAE 최소 A→DNA(●)·DNA→A(◇), "
                           "(D) 체인 pLDDT 단백질 A all-atom(●)·Cα(△ open)·DNA(■). 작업당 5모델은 독립 반복이 아니다.", width=CONTENT_W))

    st.extend(h2("3.3 DNA 인터페이스 — operator 바깥쪽 염기쌍, F185/R186의 base 9·7, base 15는 염기 접촉 없음 (그림 3)"))
    st.append(P(
        "• <b>operator 10모델 모두 같은 세 단백질 구간.</b> 접촉 잔기(≤4 Å)는 <code>op</code> 15–17개, <code>opnt</code> 12–18개; 합집합은 {2, 10, 11, 13, 14, 155–160, 185, 186, 188–190, 192, 193, 197, 198} — "
        "N-말단 10–14, 루프 155–160, C-말단 헬릭스 184–199. 모든 5모델에 공통인 핵심 잔기: <code>op</code> {10, 11, 14, 156, 157, 158, 160, 185, 186, 189, 190, 192, 193, 197}; "
        "<code>opnt</code> {10, 14, 155, 157, 160, 185, 186, 189, 193, 197}. "
        "• <b>operator 염기 접촉은 두 끝에 집중.</b> operator 모든 모델에서 접촉 염기는 창 <b>12–15번(한 가닥)</b>과 <b>25–28번(다른 가닥)</b> — operator 바깥쪽 염기쌍 9·8과 7–6이다. "
        "&lt;4 Å 접촉 중 operator 뉴클레오타이드 12–29번과의 원자쌍은 50–81(<code>op</code>), 65–73(<code>opnt</code>)이고 나머지는 양옆 이중가닥이다. "
        "<b>base-15 위치 35번은 15모델 어디서도 염기 접촉 목록에 없다</b>(그림 3B, 35번 주황 점선). "
        "• <b>F185 → 염기쌍 9(와 8).</b> F185는 operator 12–13번(정방향 C12/C13, 반전 B12/B13)을 직접 접촉한다: 12번(염기쌍 9의 A) <b>1.67–2.58 Å all-atom</b>(염기만 2.45–2.95 Å), 13번(T, 염기쌍 8) 2.06–2.95 Å(operator 10모델 범위; 그림 3C 염기쌍 껍질 스캔). "
        "F185–DNA 최소 거리는 <b>2.23–2.51 Å(<code>op</code>), 1.67–2.50 Å(<code>opnt</code>)</b>; F185/R186 중 최솟값은 <b>10/10 operator 모델에서 1.67–2.51 Å</b>. "
        "• <b>R186 → 염기쌍 7.</b> R186은 염기 7쌍 위에 앉는다: <code>op</code> m1–m4에서 B27(G)까지 base-only 3.24–3.61 Å(B26(C) 3.67–3.88 Å 동반), <code>opnt</code>에서 C27 또는 B27까지 2.69–3.00 Å(옆 염기 6까지 3.53–3.95 Å). "
        "<code>op</code> m0은 C26/C27 뉴클레오타이드 3.58/3.97 Å(전 원자; C27 염기 자체는 4.64 Å) — base-only &lt;4 Å 접촉은 9/10, 뉴클레오타이드 접촉은 10/10. "
        "원문의 <b>Phe185↔base 9, Arg186↔base 7</b> 배치와 잔기 수준에서 일치한다(공변 통계 자체는 여전히 [미확인]). "
        "• <b>base-15 뉴클레오타이드 접촉.</b> 템플릿 ON operator 모델에서 <b>근접 base-15 뉴클레오타이드</b>(정방향 B35, 반전 C35)에 가장 가까운 단백질 원자는 <b>R157(0.61–1.33 Å)</b>로 "
        "당-인산(P, OP1, OP2, O5′, C5′) 쪽이며 염기가 아니다 — R157이 2 Å 미만 원자쌍 5–11개, 1.5 Å 미만 2–5개를 만드는데 AF3는 <code>has_clash = 0.0</code>을 보고한다. "
        "base-15 <b>염기</b> 자체는 훨씬 멀다: 최근접 단백질 원자는 R157 주사슬 O, <b>5.11–8.10 Å</b>(op 5.11–6.40; opnt 정방향 5.92–8.10, 반전 6.43–6.93) — 염기 접촉 없음. "
        "<code>opnt</code>는 2 Å 미만 원자쌍이 2–4개(최소 단백질–DNA 1.08–1.94 Å)로, m0·m3·m4에서는 base-15 뉴클레오타이드의 R157, 그 밖(m1–m3의 F185→operator 염기 12 등)에 있다.", "body"))
    st.append(figure_block(3, "fig3_dna_interface_contacts.png",
                           "AF3 #129 — 15모델의 DNA 인터페이스. (A) 접촉 잔기 히트맵(잔기 × 15모델; 최소 원자 거리 ≤4 Å), (B) 염기 접촉 지도(DNA 위치 × 모델; operator 12–29 금색, base-15 자리 35 주황 — 어느 모델도 35번 염기 접촉 없음), "
                           "(C) F185(●)·R186(○)의 operator 염기쌍 껍질 k 거리(10 operator 모델), (D) 모델별 &lt;4 Å 접촉 수(막대)와 2 Å 미만 원자쌍(라벨). 출처: results/af3_10model_table.json.", width=CONTENT_W))

    st.extend(h2("3.4 base-15 기하와 촉매 DPPY 루프 — ≥16.6 Å 간격 (그림 4; 표 7)"))
    st.append(P(
        "• <b>방향 부류.</b> F185는 항상 operator 12–13번을 접촉하므로 각 operator 모델은 방향이 정해진다: <b>정방향(DPPY가 plus 가닥 base-15 C, B35 쪽) 6/10</b> — <code>op</code> m1–m4, <code>opnt</code> m0–m1 — "
        "그리고 <b>180° 반전(DPPY가 minus 가닥 base-15 C, C35 쪽) 4/10</b> — <code>op</code> m0, <code>opnt</code> m2–m4. "
        "operator <code>ATCGTCAGAAATGGCGAT</code>는 회문은 아니지만 양 끝이 <code>ATCG</code>/<code>CGAT</code>로 같고 두 base-15 자리 모두 C라, 두 배치가 operator 끝에서 같은 염기 접촉을 만든다. "
        "• <b>DPPY→base 15 거리(표 7).</b> operator 10모델 전체에서 DPPY(92–95)는 <b>근접 base-15 뉴클레오타이드</b>에 <b>10.55–14.60 Å</b>(당-인산 포함 전 원자; <code>op</code> 10.55–12.44, <code>opnt</code> 12.59–14.60), "
        "<b>근접 base-15 염기</b>에 <b>16.62–20.49 Å</b>(<code>op</code> 16.62–18.35; <code>opnt</code> 18.25–20.49), 촉매 <b>D92→염기 17.85–21.58 Å</b>. "
        "<b>먼 쪽 base-15 뉴클레오타이드</b>는 <b>84.76–91.41 Å</b>. <code>sc</code>의 같은 양은 25.45–119.43 Å(근접 뉴클레오타이드), 26.29–122.46 Å(근접 염기), 62.28–208.19 Å(먼 쪽)이다. "
        "• <b>의미.</b> AF3는 operator 모든 모델에서 촉매 DPPY 루프를 operator의 <b>base-15 쪽</b>에 놓는다(먼 쪽이 아님) — «고정 거리» 배치의 방향은 재현되지만, "
        "염기 자체는 DPPY에서 16.6 Å 이상, D92에서 17.85 Å 이상 떨어져 있다. 이는 뒤집힌-아데닌 포켓에서의 직접 메틸 전달에 기대되는 약 3–4 Å(그림 4의 도식 기준선)와 거리가 멀다. "
        "따라서 정적 모델은 Upf31 자체의 DPPY 포켓에 의한 base 15 직접 메틸화를 <b>지지하지 않는다</b>; 원문 자신의 유보(«파트너 효소일 수 있다»)[1] 또는 정적 예측에 담기지 않은 DNA 굽힘/루프 재배열 단계와 양립한다. "
        "• <b>R157 루프–인산 겹침</b>(<code>op</code> 0.61–1.33 Å, <code>opnt</code> 근접 base-15 뉴클레오타이드까지 1.08–2.62 Å)은 base-15 뉴클레오타이드의 당-인산에서의 입체 겹침이다 — "
        "AF3가 루프 156–158을 골격에 붙인 인공물일 수 있으며, AF3 <code>has_clash = 0.0</code>과 모순되므로 관찰로만 기록한다.", "body"))
    t_b15 = [
        ["모델", "방향", "DPPY→근접 뉴클레오타이드", "DPPY→근접 염기", "D92→근접 염기", "DPPY→먼 뉴클레오타이드", "근접 염기 최근접 원자", "근접 뉴클레오타이드 최근접"],
        ["op m0", "반전", "10.55", "16.62", "17.85", "85.66", "R157 CG 5.11", "R157 1.27"],
        ["op m1", "정방향", "11.34", "17.35", "18.66", "89.45", "R157 O 5.72", "R157 N 1.33"],
        ["op m2", "정방향", "12.44", "18.35", "20.22", "90.80", "R157 O 5.69", "R157 C 0.61"],
        ["op m3", "정방향", "12.10", "18.19", "19.37", "88.52", "R157 O 6.40", "R157 CA 0.77"],
        ["op m4", "정방향", "11.79", "17.84", "19.06", "90.84", "R157 O 6.01", "R157 CB 0.67"],
        ["opnt m0", "정방향", "12.59", "18.25", "19.83", "84.89", "R157 O 5.92", "R157 CA 1.12"],
        ["opnt m1", "정방향", "14.60", "20.49", "21.58", "84.76", "R157 O 8.10", "R157 CB 2.62"],
        ["opnt m2", "반전", "14.19", "19.92", "21.50", "88.69", "R157 O 6.87", "R157 CB 2.07"],
        ["opnt m3", "반전", "13.50", "19.38", "21.21", "87.00", "R157 O 6.43", "R157 O 1.40"],
        ["opnt m4", "반전", "12.86", "18.83", "19.78", "91.41", "R157 O 6.93", "R157 CG 1.08"],
    ]
    st.append(table_block(7, "operator 모델별 base-15 기하(Å; «근접» = 정방향 B35, 반전 C35)", make_table(t_b15, [40, 34, 62, 56, 54, 62, 92, 103], font_size=6.3, leading=8.5)))
    st.append(figure_block(4, "fig4_base15_geometry.png",
                           "AF3 #129 — base-15 기하. (A) DPPY(92–95)→근접 base-15 뉴클레오타이드(●)·염기(□)·먼 쪽 뉴클레오타이드(×), (B) D92→근접 base-15 염기(점선 = 직접 메틸 전달 도식 기준 3–4 Å), "
                           "(C) base-15 염기(○)·뉴클레오타이드(●)에 가장 가까운 단백질 원자, (D) 방향 분할(정방향 6 / 반전 4). 출처: results/af3_10model_table.json.", width=CONTENT_W))

    st.extend(h2("3.5 템플릿-프리 대조 — 바뀐 것과 안 바뀐 것 (표 8)"))
    t_nt = [
        ["질문", "템플릿 ON <code>op</code>(129001)", "템플릿-프리 <code>opnt</code>(129004)", "해석"],
        ["템플릿 없이 폴드/DNA 도킹?", "템플릿 2DPM×2, 7M6B×2(잔기 1–177)", "<b>템플릿 없음</b>", "operator 도킹이 템플릿 없이 유지"],
        ["ipTM", "0.35–0.36", "<b>0.30–0.42</b>(m0 0.42)", "같은 급; 템플릿-프리에 최고 모델"],
        ["PAE A→DNA / DNA→A", "5.40–5.84 / 9.38–10.61", "5.47–6.56 / 8.31–11.08", "같은 급"],
        ["접촉 &lt;4 Å", "119–170", "100–132", "같은 급"],
        ["F185/R186–DNA 최소", "2.23–2.51", "<b>1.67–2.50</b>", "같은 앵커, 더 조임"],
        ["F185 염기 위치", "12–13(C 또는 B)", "12–13(C 또는 B)", "동일"],
        ["방향(정방향/반전)", "4 / 1", "2 / 3", "양쪽 모두 모호"],
        ["DPPY→근접 염기", "16.62–18.35", "18.25–20.49", "같은 간격"],
    ]
    st.append(table_block(8, "템플릿-프리 대조 비교", make_table(t_nt, [96, 114, 114, 179], font_size=6.4, leading=8.7)))

    st.append(callout("정확한 주장 (정직한 한계 포함)",
                      "AF3가 지지하는 것은 <b>조성 동일 scrambled 40 bp DNA 대비 5/5 서열 특이적 operator 도킹 신호</b>와 operator 바깥쪽 염기쌍 9·7에 대한 F185/R186 배치, 그리고 DPPY가 base-15 쪽에 있다는 방향성까지다. "
                      "그것은 (1) 절대 ipTM 0.30–0.42의 중저신뢰라 단독 결합 입증이 아니고, (2) base 15 염기가 DPPY에서 ≥16.6 Å 떨어진 정적 모델이라 직접 메틸 전달 기하가 아니며, "
                      "(3) 방향성이 정방향 6 : 반전 4로 모호하다. 운용 methylation 통계는 [미확인]이다.", accent=TERRA, bg=PANEL_WARM))

    # ================= Ⅳ. 고찰 =================
    st.extend(h1("Ⅳ", "고찰"))
    st.extend(h2("4.1 이 계산이 지지하는 것"))
    st.append(P(
        "1. <b>서열 특이적 도킹 신호.</b> Upf31은 operator 40 bp dsDNA에 대해 조성 동일 scrambled 40 bp dsDNA와 모든 전체·인터페이스 신뢰도 지표에서 5/5 완전 분리된다 — "
        "ipTM 0.30–0.42 vs 0.12–0.14, PAE A→DNA 5.40–6.56 vs 23.13–31.23 Å, 접촉 100–170 vs 0–100 — 템플릿 ON(<code>op</code>, 129001)과 템플릿-프리(<code>opnt</code>, 129004) 모두에서. "
        "템플릿-프리 작업은 DNA 도킹에 대한 템플릿 순환 우려를 배제한다. "
        "2. <b>원문의 잔기 수준 접촉과 일치.</b> F185는 operator 12–13번(염기쌍 9)을 10/10 operator 모델에서 1.67–2.58 Å(all-atom)에 접촉하고, R186은 염기쌍 7에 앉는다(base-only 2.69–3.61 Å, 9/10). "
        "이는 원문의 Phe185↔base 9, Arg186↔base 7 배치와 맞는다(공변 통계 자체는 미재현). "
        "3. <b>base-15 방향.</b> operator 10/10에서 촉매 DPPY 루프가 operator의 base-15 쪽에 있다(근접 base-15 뉴클레오타이드 10.55–14.60 Å, 먼 쪽 84.76–91.41 Å) — 고정 거리 배치에 구조적 방향은 있으나 염기는 DPPY에서 ≥16.6 Å, D92에서 ≥17.85 Å이다.", "body"))
    st.extend(h2("4.2 증거로서 실패하는 것 — 자기반증"))
    st.append(P(
        "• <b>결합 자체:</b> 절대 ipTM 0.30–0.42(템플릿-프리), 0.35–0.36(템플릿 ON)은 중저신뢰 구간이다. AF3 신뢰도는 친화도 측정이 아니며 작업당 5모델은 한 seed를 공유한다(유사 반복). "
        "• <b>Upf31 자체 DPPY에 의한 base 15 직접 메틸화:</b> 정적 모델에 직접 메틸 전달 기하가 없다(염기까지 ≥16.6 Å). SAM 보조인자·촉매 화학은 모델링하지 않았다(입력에 리간드 없음). "
        "• <b>어느 가닥의 base-15 C가 변형되는가:</b> 방향이 정방향 6 / 반전 4. operator의 의사-회문 끝이 두 등가 배치를 허용한다. 양 가닥 모두 base 15가 C(plus 18224, minus 18195)라 AF3가 어느 C가 기질인지 정하지 못한다. "
        "• <b>파트너 5mC 효소, 숙주 561 aa C5 MTase</b>(CP014844.1:2143763..2145448, AMR78061.1) — 모델링하지 않았다. "
        "• <b>운용 메틸화 데이터</b>(bisulfite 31%, PacBio 96/99, nanopore 57% vs 12%, 824 lineage 공변)는 재현하지 못했다([미확인]).", "body"))
    st.extend(h2("4.3 무엇이 판정을 닫을까"))
    st.append(P(
        "직접 시험은 습식이다: 재구성 Upf31 ± 파트너 ± SAM의 in vitro 메틸화(SMRT/bisulfite), Upf31–operator 복합체 cryo-EM으로 C-말단 헬릭스 레지스터·base-15 끝 방향 확인, "
        "SAM/SAH와 더 긴·굽은 DNA를 포함한 AF3, 작업당 여러 독립 seed로 «5/5»를 분포로 바꾸는 반복. 템플릿-프리(129004)와 템플릿 ON(129001) 모두 추가 seed 반복이 필요하다.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 자기반증"))
    t_lim = [
        ["#", "한계 · 자기반증"],
        ["1", "<b>습식 데이터·메틸화 화학 없음.</b> AF3는 정적 구조 예측이며 ΔΔG·촉매 활성을 보고하지 않는다. DPPY에 의한 base 15 직접 메틸 전달은 기하학적으로 지지되지 않는다(염기까지 ≥16.6 Å)."],
        ["2", "<b>절대 신뢰도 중저신뢰:</b> ipTM 0.30–0.42(opnt) / 0.35–0.36(op) vs 0.12–0.14(sc). 강한 것은 operator-vs-scrambled 상대 대비뿐이다."],
        ["3", "<b>작업당 한 seed</b>(129001, 129002, 129004): 작업 내 5모델은 독립 생물학적 반복이 아니다. 완전 분리의 양측 순열확률 0.0079는 서술적이다."],
        ["4", "<b>방향 모호:</b> operator 10모델 중 정방향 6 / 180° 반전 4. <code>ATCG…CGAT</code> 끝이 등가라 DPPY에 인접한 base-15 C의 가닥이 고정되지 않는다(단, 양 가닥 모두 base 15가 C)."],
        ["5", "<b><code>op</code>·<code>sc</code>는 <code>useStructureTemplate: true</code>:</b> AF3 템플릿 히트 2DPM·7M6B(단백질 잔기 1–177; N6-아데닌 MTase; DNA 템플릿 없음). 템플릿-프리 <code>opnt</code>가 DNA 도킹의 우려를 제거하지만, 템플릿 ON 작업의 폴드 자체는 템플릿에서 온다."],
        ["6", "<b><code>has_clash = 0.0</code>과 2 Å 미만 접촉의 불일치:</b> 템플릿 ON operator에서 R157 주사슬이 base-15 뉴클레오타이드 인산에 0.61–1.33 Å(2 Å 미만 5–11쌍); <code>opnt</code>는 2–4쌍(1.08–1.94 Å). 독립 clash 재계산은 하지 않았다."],
        ["7", "<b>40 bp DNA 한 길이·scrambled 한 서열만</b> 시험. operator 변이체(ATAG 등)·base-15 변이·더 길거나 짧은 창·SAM/SAH 없음."],
        ["8", "<b>Phase 1 미재현 [미확인]:</b> bisulfite 31%(13,838 reads), PacBio 96/99, nanopore 57% vs 12%, 32,766 C 스캔, 824 lineage 공변(Phe185↔base 9, Arg186↔base 7; held-out 74/76·77/77), ESMFold2 6/8. 동족체 보존(127 UniProt IPR012327)은 초집합이지 824 lineage 정렬이 아니다."],
        ["9", "<b>선행 감사 검색은 나열한 공개 인덱스</b>(Zenodo·GitHub 저장소+이슈·Europe PMC·OpenAlex·웹, 2026-12-27) 한정; X 미검색; 우선권 주장 아님."],
        ["10", "<b>단량체 템플릿-프리 작업(129003)은 준비만, 미제출.</b> Phase 1의 단량체 폴드 서술은 MTase 템플릿이 있는 AFDB 모델에 의존한다."],
    ]
    st.append(make_table(t_lim, [18, 485], font_size=6.7, leading=9.15, pad_lr=3.4))
    st.append(Spacer(1, 6))

    # ================= Ⅵ. 데이터·코드 =================
    st.extend(h1("Ⅵ", "데이터·코드 가용성과 재현"))
    st.append(P(
        "◦ 패키지 <code>publish/upf31-129-audit/</code>: <code>MANUSCRIPT.md</code>, <code>MANUSCRIPT_KO.pdf</code>, <code>README.md</code>, <code>CITATION.cff</code>, <code>NOTICE.md</code>, "
        "<code>LICENSE</code>(MIT), <code>LICENSE-DATA</code>(CC BY 4.0), <code>terms_of_use.md</code>, <code>inputs/</code>, <code>scripts/</code>, <code>results/</code>, <code>figures/</code> — "
        "로컬 git 저장소 단일 초기 커밋(외부 push·Release·DOI 없음, local build pending release / DOI pending). "
        "◦ <b>입력</b>: AF3 job-request JSON 4종 — operator 40 bp(129001), scrambled 40 bp(129002), operator 40 bp 템플릿-프리(129004), 단량체 템플릿-프리(129003, 미제출); "
        "<code>UPF31_129_sequences_verified.fasta</code>, <code>UPF31_129_sequence_metadata.json</code>, <code>README_inputs.md</code>. "
        "◦ <b>결과</b>: <code>results/af3_10model_table.csv</code>·<code>.json</code>(15행 + 잔기별 최소 거리·염기 최소 거리·2 Å 미만 원자쌍·템플릿·입력 검사), <code>af3_summary.json</code>(범위·비교·방향 요약), "
        "<code>verified_numbers.json</code>(체인 귀속 증거·범위·SHA-256), <code>phase1_headline.json</code>, <code>sequence_verification.json</code>, <code>homolog_conservation.json</code>, <code>novelty_audit.json</code>, <code>zenodo_cc36_list.json</code>. "
        "◦ <b>원시 AF3 출력은 재배포하지 않는다</b>(AlphaFold Server Output Terms of Use); 스크립트 기본 경로는 <code>../../research/upf31-129</code>(<code>--af3-root</code>로 변경). "
        "선택 폴더 <code>af3_operator_40bp_notemplate/</code>가 있으면 자동 포함되어 표가 10→15행으로 늘어난다.", "body"))
    st.append(P(
        "<b>재현 명령</b><br/>"
        "<font name=\"NotoSansKR\">cd publish/upf31-129-audit<br/>"
        "python3 scripts/00_phase1_headline.py<br/>"
        "python3 scripts/01_analyze_af3_10models.py --af3-root ../../research/upf31-129<br/>"
        "python3 scripts/02_make_fig1_benchmark.py<br/>"
        "python3 scripts/03_make_fig2_phase1.py<br/>"
        "python3 scripts/04_make_fig3_interface.py<br/>"
        "python3 scripts/05_make_fig4_base15.py<br/>"
        "python3 scripts/06_build_ko_pdf.py</font>", "note"))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "Anthropic. <i>Claude Conjectures — Conjecture #129: The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site.</i> Version 3, 17 December 2026, status conjecture/Open. <font color='#2C4360'>https://conjectures.claude.com/genome-gazing/129</font> (content_sha256 157a30a4…b54be8).",
        "Elg, C.A., Mack, E., Rolfsmeier, M. et al. Evolution of a plasmid regulatory circuit ameliorates plasmid fitness cost. <i>Mol. Biol. Evol.</i> <b>42</b>(4), msaf062 (2025). doi:10.1093/molbev/msaf062 (PMC11997246).",
        "NCBI GenBank <code>CP014846.1</code> — <i>Cupriavidus nantongensis</i> strain X1 plasmid, complete sequence (60,711 bp; BioProject PRJNA315593); protein <code>AMR82478.1</code> (A2G96_31905, 224 aa).",
        "UniProt <code>A0A142JWL6</code> (= <code>A0A4D4JHJ0</code>); RefSeq <code>WP_062804243.1</code>; REBASE 143292 M.CnaX1ORF31905P.",
        "NCBI GenBank <code>NZ_OR146256.1</code> — pBP136 (42,389 bp, IncP-1β; Kamachi et al. 2006); protein <code>WP_011666394.1</code>.",
        "UniProt/InterPro <code>IPR012327</code> (MeTrfase_D12), <code>IPR029063</code>; NCBI CDD COG0338 Dam (2–167); Horton et al. (2006) and Bheemanaik et al. (2006) — motif IV DPPY / flipped-adenine pocket (as cited in the Phase-1 audit).",
        "AlphaFold DB v6: <code>AF-A0A142JWL6-F1</code> (https://alphafold.ebi.ac.uk/entry/A0A142JWL6).",
        "RCSB PDB: 2DPM (DpnM), 2G1P and 4RTQ (<i>E. coli</i> Dam–DNA), 1YF3 (T4 Dam–DNA), 7M6B (Mcbe1, <i>Caldicellulosiruptor bescii</i> MTase; CASP14 target, Alexander et al. <i>Proteins</i> 89, 1647–1672, 2021).",
        "Abramson, J. et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. <i>Nature</i> <b>630</b>, 493–500 (2024).",
        "Google DeepMind / Isomorphic Labs. AlphaFold Server Output Terms of Use. <font color='#2C4360'>https://alphafoldserver.com/output-terms</font> (terms_of_use.md).",
    ]
    for i, r in enumerate(refs, 1):
        st.append(Paragraph(f"[{i}]  {r}", S["ref"]))
    st.append(Spacer(1, 8))

    # ================= 부록 A : 15-model table =================
    st.append(PageBreak())
    st.extend(h1("부록 A", "AF3 15모델 전체 표 (3작업 × 5모델)"))
    st.append(P(
        "모든 값은 원시 AF3 출력에서 재계산(<code>results/af3_10model_table.csv</code>). op = operator 40 bp dsDNA, 템플릿 ON(seed 129001); opnt = operator, 템플릿-프리(seed 129004); "
        "sc = scrambled 40 bp dsDNA(seed 129002). 체인 A = Upf31(224 aa), B = 40 nt plus 가닥 DNA, C = 40 nt 상보 가닥 DNA. "
        "pAB/pAC/pBC = chain-pair ipTM A–B/A–C/B–C; PAE-AD / PAE-DA = 모델별 최소 A→DNA / DNA→A; pA = A all-atom pLDDT; pA-CA = A Cα pLDDT; pDNA = DNA pLDDT; "
        "c&lt;4 / &lt;2 = 원자쌍 수; min = 최소 단백질–DNA 원자 거리; F185/R186 = 최소 잔기–DNA 거리; 방향 = 정방향(FWD)/반전(FLIP)/—(sc); "
        "근접-nt / 근접-염기 / D92-염기 / 먼-nt = base-15 거리(§2.3). sc 행의 «근접»은 min(B35, C35), «먼»은 max(B35, C35)이다.", "note"))
    rows = [
        ["job", "m", "ipTM", "pTM", "pAB", "pAC", "pBC", "PAE-AD", "PAE-DA", "pA", "pA-CA", "pDNA", "c<4", "<2", "min", "F185", "R186", "방향", "근접-nt", "근접-염기", "D92-염기", "먼-nt"],
        ["op", "0", "0.36", "0.77", "0.35", "0.35", "0.40", "5.40", "10.40", "88.74", "92.18", "58.66", "165", "8", "1.27", "2.45", "3.58", "FLIP", "10.55", "16.62", "17.85", "85.66"],
        ["op", "1", "0.36", "0.77", "0.34", "0.34", "0.42", "5.72", "9.41", "90.13", "93.45", "61.18", "149", "10", "1.33", "2.51", "3.47", "FWD", "11.34", "17.35", "18.66", "89.45"],
        ["op", "2", "0.35", "0.77", "0.34", "0.34", "0.43", "5.60", "9.53", "90.06", "93.42", "61.71", "149", "7", "0.61", "2.42", "3.24", "FWD", "12.44", "18.35", "20.22", "90.80"],
        ["op", "3", "0.35", "0.77", "0.34", "0.34", "0.43", "5.63", "9.38", "89.92", "93.30", "60.66", "119", "5", "0.77", "2.23", "3.61", "FWD", "12.10", "18.19", "19.37", "88.52"],
        ["op", "4", "0.35", "0.76", "0.34", "0.33", "0.44", "5.79", "9.79", "90.12", "93.44", "62.51", "170", "11", "0.67", "2.38", "3.26", "FWD", "11.79", "17.84", "19.06", "90.84"],
        ["opnt", "0", "0.42", "0.78", "0.40", "0.41", "0.43", "5.47", "8.31", "88.45", "91.89", "61.08", "131", "3", "1.12", "2.50", "2.89", "FWD", "12.59", "18.25", "19.83", "84.89"],
        ["opnt", "1", "0.38", "0.77", "0.36", "0.36", "0.42", "5.53", "9.47", "88.78", "92.26", "59.93", "100", "2", "1.94", "1.94", "2.90", "FWD", "14.60", "20.49", "21.58", "84.76"],
        ["opnt", "2", "0.32", "0.75", "0.31", "0.31", "0.40", "5.73", "10.04", "88.58", "92.05", "58.11", "109", "2", "1.85", "1.85", "2.69", "FLIP", "14.19", "19.92", "21.50", "88.69"],
        ["opnt", "3", "0.31", "0.75", "0.30", "0.30", "0.44", "5.54", "10.68", "88.39", "91.90", "58.32", "119", "4", "1.40", "1.67", "3.00", "FLIP", "13.50", "19.38", "21.21", "87.00"],
        ["opnt", "4", "0.30", "0.75", "0.28", "0.29", "0.41", "5.64", "10.74", "88.56", "92.04", "57.89", "132", "3", "1.08", "2.32", "2.98", "FLIP", "12.86", "18.83", "19.78", "91.41"],
        ["sc", "0", "0.14", "0.68", "0.08", "0.08", "0.35", "26.20", "27.89", "86.46", "90.43", "57.82", "100", "8", "0.81", "2.48", "3.51", "—", "40.89", "41.60", "42.44", "62.28"],
        ["sc", "1", "0.13", "0.68", "0.07", "0.08", "0.33", "23.13", "27.14", "87.70", "91.57", "57.34", "65", "0", "2.06", "2.79", "3.73", "—", "25.45", "26.29", "26.38", "107.75"],
        ["sc", "2", "0.12", "0.67", "0.05", "0.05", "0.39", "27.06", "28.67", "87.58", "91.52", "55.45", "0", "0", "10.94", "21.69", "18.16", "—", "57.16", "57.37", "58.54", "127.31"],
        ["sc", "3", "0.13", "0.67", "0.04", "0.04", "0.39", "31.09", "31.39", "87.65", "91.54", "56.12", "0", "0", "63.85", "98.37", "99.46", "—", "102.85", "104.35", "104.35", "199.82"],
        ["sc", "4", "0.13", "0.67", "0.04", "0.04", "0.39", "31.11", "31.36", "87.41", "91.32", "55.55", "0", "0", "63.95", "93.55", "92.73", "—", "119.43", "122.46", "122.46", "208.19"],
    ]
    st.append(table_block("A1", "AF3 15모델 전체 표 (원시 출력에서 재계산)",
                          make_table(rows, [26, 14, 20, 20, 20, 20, 20, 24, 24, 22, 24, 22, 18, 14, 24, 20, 20, 24, 26, 28, 28, 26],
                                     font_size=5.7, leading=7.8, pad_lr=1.5)))
    st.append(P(
        "<code>has_clash</code> = 15모델 모두 0.0; <code>fraction_disordered</code> 0.00–0.02; <code>ranking_score</code> op 0.46–0.47 · opnt 0.42–0.52 · sc 0.26–0.27. "
        "잔기별 최소 거리, 염기별 최소 거리, 2 Å 미만 원자쌍 상세는 <code>results/af3_10model_table.json</code>(extras)에 있다.", "note"))

    # ================= 부록 B : verdict =================
    st.append(PageBreak())
    st.extend(h1("부록 B", "주장별 판정"))
    t_verdict = [
        ["주장 [1]", "이 패키지가 시험한 것", "결과", "판정"],
        ["Upf31 = IncP-1β 플라스미드 유전자, 예측 DNA 메틸라제", "CP014846 complement(17491..18165) = AMR82478.1; CDD Dam 2–167; IPR012327; DPPY 92–95", "100% 동일; 127 동족체 DPPY 100%; Elg 2025 음성[2]", "<b>지지</b>"],
        ["operator 18 bp <code>ATCG-N<sub>10</sub>-CGAT</code>, 배열 존재", "CP014846.1·NZ_OR146256.1 정규식", "각 16개; 배열; 중첩 18201→18245", "<b>지지</b>"],
        ["base 15 = operator 중심에서 15번째", "14.5 bp = 1.38바퀴 ≈ 49 Å; 창 35번 양 가닥 C", "plus 18224 C, minus 18195 C", "<b>지지</b>(기하)"],
        ["bisulfite 31%(13,838 reads), 32,766 C 스캔", "재분석 안 함", "—", "<b>[미확인]</b>"],
        ["PacBio 96/99 정지", "재분석 안 함", "—", "<b>[미확인]</b>"],
        ["nanopore 57% vs 12%", "재분석 안 함", "—", "<b>[미확인]</b>"],
        ["Phe185↔base 9, Arg186↔base 7 공변(824 lineage)", "127 UniProt 동족체; AF3 기하", "보존 F185 98.4% 방향족·R186 55.9% R; AF3 F185→염기쌍 9, R186→염기쌍 7", "<b>부분</b>(기하 예; 공변 [미확인])"],
        ["Upf31–operator 도킹", "AF3 3작업 × 5모델 (op, opnt, sc)", "ipTM·pTM·pair ipTM·PAE·pLDDT·접촉 완전 5/5 분리; 템플릿-프리 재현", "<b>지지</b>(상대) · 절대 ipTM 0.30–0.42 <b>중저신뢰</b>"],
        ["Upf31에 의한 base 15 메틸화", "AF3 DPPY→base 15 기하", "근접 뉴클레오타이드 10.55–14.60 Å; 염기 16.62–20.49 Å; D92–염기 17.85–21.58 Å; 직접 전달 기하 없음", "정적 모델에서 <b>미지지</b>"],
        ["어느 가닥(plus 18224 C vs minus 18195 C)", "F185 접촉 방향", "정방향 6 / 반전 4", "<b>모호</b>"],
        ["AFDB fold를 독립 증거로", "AFDB 템플릿 2DPM·2G1P·4RTQ·1YF3; AF3 템플릿 2DPM·7M6B; 템플릿-프리 129004", "fold는 순환; DNA 도킹은 템플릿-프리", "fold <b>순환</b> · 도킹은 아님"],
        ["ESMFold2 6/8 복합체", "—", "재분석 안 함", "<b>[미확인]</b>"],
        ["선행 독립 감사", "Zenodo·GitHub 저장소+이슈·Europe PMC·OpenAlex·웹(2026-12-27)", "0팀(X 미검색)", "<b>0팀</b>(우선권 주장 아님)"],
    ]
    st.append(table_block("B1", "주장별 판정 요약", make_table(t_verdict, [100, 92, 228, 83], font_size=6.4, leading=8.7)))

    # ================= 부록 C : glossary =================
    st.extend(h1("부록 C", "용어"))
    gloss = [
        ["용어", "정의"],
        ["Operator", "18 bp 모티프 <code>ATCG-N<sub>10</sub>-CGAT</code>(<code>ATCG.{10}CGAT</code>); CP014846.1에 16개; 선택 operator는 18201–18218 <code>ATCGTCAGAAATGGCGAT</code>, upf31 시작코돈 36 bp 상류."],
        ["창(window)", "40 bp dsDNA <code>CP014846.1:18190–18229</code>; plus 가닥 B와 역상보 가닥 C(각 1–40번, 5′→3′). operator = 창 12–29."],
        ["base 15", "operator 중심에서 15번째(14.5 bp, 1.38바퀴 ≈ 49 Å); 양 가닥 창 35번: B35 = plus 방향 C(18224), C35 = minus 방향 C(18195). B35는 C6(G)과, C35는 B6(G)과 염기쌍."],
        ["염기쌍 껍질 k", "k=1 중심 쌍 … 9 말단 <code>A–T</code> 쌍; 껍질 k는 B의 (20−k, 20+k)와 C의 짝 염기."],
        ["DPPY", "N6-아데닌 MTase 모티프 IV, Upf31 92–95(D92, P93, P94, Y95); 촉매 Asp는 D92."],
        ["방향", "<i>정방향</i>: F185가 C12/C13 접촉 → DPPY가 plus 가닥 base-15 C(B35) 쪽. <i>반전</i>: F185가 B12/B13 접촉 → DPPY가 minus 가닥 base-15 C(C35) 쪽."],
        ["체인 귀속(검증)", "A = Upf31(224 aa, 224 tokens) · B = 40 nt plus 가닥 DNA(40 tokens) · C = 40 nt 상보 가닥 DNA(40 tokens) — 출력 mmCIF 서열·토큰 수, 15모델 전부."],
        ["ipTM / pTM", "AF3 인터페이스 / 예측 TM-score; chain-pair ipTM·chain-pair PAE 최소는 <code>summary_confidences</code>에서."],
        ["<code>has_clash</code>", "AF3 요약 플래그(15모델 모두 0.0) — 여기서 센 2 Å 미만 접촉을 반영하지 않는다."],
        ["템플릿-프리 작업(opnt)", "AF3 작업 129004, <code>useStructureTemplate: false</code>; <code>templates/</code> 없음, 템플릿 히트 0."],
        ["[지지] / [미확인]", "이 감사에서 확인·재계산 / 재현하지 못함(데이터 비공개 또는 읽기 수준 재분석 미수행)."],
    ]
    st.append(make_table(gloss, [88, 415], font_size=6.5, leading=8.8))

    st.append(Spacer(1, 6))
    st.append(P(
        f"<b>문서 최종 업데이트: {UPDATE_TS}.</b> 본 보고서의 모든 수치는 2026-12-27/28(KST) 공개 데이터 응답과 AlphaFold Server 실측 3작업"
        "(operator 40 bp + 템플릿 ON, seed 129001; operator 40 bp 템플릿-프리, seed 129004; scrambled 40 bp, seed 129002; 각 5모델 = 15모델)에 한정된다. "
        "습식 실험 검증 전 단계의 계산 프리프린트(로컬 패키지, 미투고 · DOI pending)이며, 모든 수치는 <code>scripts/01_analyze_af3_10models.py</code>로 재계산 가능하다. "
        "AF3 Server 출력은 AlphaFold Server Output Terms of Use 적용을 받는다. 의료·임상 조언이 아니다.", "note"))

    return st


def main():
    story = build_story()
    doc = PaperDoc(OUT_PDF)
    doc.multiBuild(story)
    try:
        import fitz
        d = fitz.open(OUT_PDF)
        n = d.page_count
        d.close()
    except Exception:
        n = -1
    print("built", OUT_PDF, os.path.getsize(OUT_PDF), "pages", n, "updated", UPDATE_TS)


if __name__ == "__main__":
    main()
