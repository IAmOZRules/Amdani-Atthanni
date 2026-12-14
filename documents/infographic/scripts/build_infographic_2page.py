"""Build the two-page version of the project infographic (superseded by the one-pager) as HTML (inline SVG charts) and print it to PDF.

Every number below is taken from the Power BI report (C_G33_AamdaniAtthanni), default settings,
or is a simple sum/rounding of figures it shows. Sources are noted next to each block.

Run:  python build_infographic_2page.py
Out:  ../C_G33_AamdaniAtthanni_Infographic_2page.pdf, ../html/*.html, ../images/preview_2page.png
"""
import os
import subprocess
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # documents/infographic
OUT_HTML = os.path.join(ROOT, "html", "C_G33_AamdaniAtthanni_Infographic_2page.html")
OUT_PDF = os.path.join(ROOT, "C_G33_AamdaniAtthanni_Infographic_2page.pdf")
OUT_PNG = os.path.join(ROOT, "images", "preview_2page.png")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

# ---------- palette (report theme) ----------
NAVY, INK, GREY, GREY2 = "#201F32", "#1D1D1D", "#71716F", "#8C8A99"
RED, AMBER, AMBER_TXT, GREEN = "#D94551", "#F0A73A", "#C27C0E", "#2F9E6B"
LGREEN, BEIGE, TEAL, ORANGE = "#A8D8C0", "#D9D2C7", "#2F6F73", "#E96933"
LIME, POTATO, POTATO_EDGE, CANVAS = "#DAF376", "#C9E265", "#8FA33A", "#E2DBD2"
VEG = {"Onion": NAVY, "Potato": POTATO, "Tomato": ORANGE}

FONT = "'Segoe UI', 'Segoe UI Variable Text', Arial, sans-serif"


def t(x, y, s, size=9, fill=GREY, anchor="start", weight=400, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" font-family="{FONT}" {extra}>{escape(str(s))}</text>')


def rbar(x, y, w, h, fill, r=3):
    """Column with rounded top only."""
    if h <= 0:
        return ""
    r = min(r, w / 2, h)
    return (f'<path d="M{x:.1f},{y + h:.1f} V{y + r:.1f} Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f} '
            f'H{x + w - r:.1f} Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f} V{y + h:.1f} Z" fill="{fill}"/>')


def svg(w, h, body):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


# ---------- charts ----------
def cost_by_year():
    # Cost of Shocks: extra cost of shocks by year, ₹ cr (2018-2025), 150 kitchens
    years = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
    vals = [0.26, 1.10, 2.00, 0.46, 0.23, 0.79, 2.22, 0.36]
    W, H, top, base = 380, 138, 30, 118
    step = W / len(years)
    bw = step * 0.62
    scale = (base - top) / 2.4
    b = []
    for i, (yr, v) in enumerate(zip(years, vals)):
        x = i * step + (step - bw) / 2
        h = v * scale
        hot = yr in (2020, 2024)
        b.append(rbar(x, base - h, bw, h, RED if hot else BEIGE))
        b.append(t(x + bw / 2, base - h - 5, f"{v:.1f}", 10, INK if hot else GREY, "middle", 600 if hot else 400))
        b.append(t(x + bw / 2, base + 15, yr, 9, GREY, "middle"))
    for yr, note in ((2020, "Covid lockdown; rain on onion"), (2024, "Extreme heat")):
        i = years.index(yr)
        x = i * step + step / 2
        b.append(t(x, 12, note, 8.5, GREY, "middle"))
    return svg(W, 136, "".join(b))


def slope_volatility():
    # Risk Trend: price volatility (CV) 2015-17 vs 2022-24
    data = [("Tomato", 40, 51), ("Onion", 34, 34), ("Potato", 15, 23)]
    W, H = 196, 132
    x1, x2, top, bot = 34, 150, 12, 104
    y = lambda v: bot - (v - 10) / (55 - 10) * (bot - top)
    b = [f'<line x1="{x1}" y1="{top - 6}" x2="{x1}" y2="{bot + 4}" stroke="#E6E1DA" stroke-width="1"/>',
         f'<line x1="{x2}" y1="{top - 6}" x2="{x2}" y2="{bot + 4}" stroke="#E6E1DA" stroke-width="1"/>']
    for name, a, c in data:
        col = VEG[name]
        stroke = POTATO_EDGE if name == "Potato" else col
        b.append(f'<line x1="{x1}" y1="{y(a):.1f}" x2="{x2}" y2="{y(c):.1f}" stroke="{stroke}" stroke-width="2.5"/>')
        for xx, v in ((x1, a), (x2, c)):
            b.append(f'<circle cx="{xx}" cy="{y(v):.1f}" r="4.5" fill="{col}" stroke="{stroke}" stroke-width="1"/>')
        dy = -7 if name == "Tomato" else (12 if name == "Onion" else 4)
        b.append(t(x1 - 9, y(a) + 4, f"{a}%", 10, INK, "end", 600))
        b.append(t(x2 + 9, y(c) + 4, f"{c}%", 10, INK, "start", 600))
        b.append(t((x1 + x2) / 2, (y(a) + y(c)) / 2 + dy - (2 if name == "Tomato" else 0), name, 8.5,
                   GREY, "middle"))
    b.append(t(x1, bot + 20, "2015–17", 9, GREY, "middle"))
    b.append(t(x2, bot + 20, "2022–24", 9, GREY, "middle"))
    return svg(W, H, "".join(b))


def onion_year():
    # When to Buy: onion typical-year index, 2015-2024 (1.00 = that year's average)
    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    vals = [1.13, 0.97, 0.81, 0.68, 0.65, 0.73, 0.85, 1.04, 1.13, 1.29, 1.45, 1.31]
    W, top, base = 500, 16, 120
    step = W / 12
    bw = step * 0.66
    scale = (base - top) / 1.6
    b = []
    yavg = base - 1.0 * scale
    for i, (m, v) in enumerate(zip(months, vals)):
        x = i * step + (step - bw) / 2
        h = v * scale
        col = GREEN if v <= 0.9 else (RED if v >= 1.1 else BEIGE)
        b.append(rbar(x, base - h, bw, h, col))
        strong = v in (0.65, 1.45)
        b.append(t(x + bw / 2, base - h - 5, f"{v:.2f}", 10 if strong else 9, INK if strong else GREY,
                   "middle", 700 if strong else 400))
        b.append(t(x + bw / 2, base + 15, m, 9, GREY, "middle"))
    b.append(f'<line x1="0" y1="{yavg:.1f}" x2="{W}" y2="{yavg:.1f}" stroke="{GREY}" stroke-width="1" '
             f'stroke-dasharray="4 3"/>')
    return svg(W, 138, "".join(b))


def amber_bars():
    # Early Warning: AMBER alerts that became a shock within 8 weeks (onion 6/8, potato 3/8, tomato 11/25)
    rows = [("Onion", 6, 8, "about 3 weeks"), ("Potato", 3, 8, "about 4 weeks"), ("Tomato", 11, 25, "about 1 week")]
    W, bx, bw = 262, 50, 120
    b = []
    for i, (name, k, n, lead) in enumerate(rows):
        y = 6 + i * 40
        share = k / n
        col = VEG[name]
        b.append(t(0, y + 17, name, 10, INK, "start", 600))
        b.append(f'<rect x="{bx}" y="{y + 4}" width="{bw}" height="20" rx="4" fill="#EFEBE5"/>')
        b.append(f'<rect x="{bx}" y="{y + 4}" width="{bw * share:.1f}" height="20" rx="4" fill="{col}"'
                 + (f' stroke="{POTATO_EDGE}" stroke-width="1"' if name == "Potato" else "") + "/>")
        txt_col = INK if name == "Potato" else "#FFFFFF"
        label = f"{k} of {n} ({share:.0%})"
        if bw * share > 76:
            b.append(t(bx + 7, y + 18, label, 9.5, txt_col, "start", 600))
        else:
            b.append(t(bx + bw * share + 6, y + 18, label, 9.5, INK, "start", 600))
        b.append(t(bx + bw + 8, y + 18, lead, 9, GREY, "start"))
    return svg(W, 122, "".join(b))


def tomato_2023():
    # July 2023 Case: tomato weekly price vs normal (₹/qtl), May-Oct 2023 (fact_weekly_signal, as plotted)
    weeks = ["05-01", "05-08", "05-15", "05-22", "05-29", "06-05", "06-12", "06-19", "06-26", "07-03", "07-10",
             "07-17", "07-24", "07-31", "08-07", "08-14", "08-21", "08-28", "09-04", "09-11", "09-18", "09-25",
             "10-02", "10-09", "10-16", "10-23", "10-30"]
    price = [1261, 1285, 1322, 1361, 1317, 1498, 1671, 1989, 2757, 5173, 6660, 7658, 7485, 8095, 10785, 9252,
             7191, 4115, 3015, 2284, 1803, 1600, 1567, 1524, 1505, 1544, 1762]
    norm = [1454, 1558, 1598, 1689, 1751, 1866, 1910, 2001, 2122, 2248, 2304, 2355, 2445, 2410, 2338, 2288,
            2252, 2243, 2363, 2499, 2650, 2712, 2813, 2933, 3028, 3168, 3129]
    W, H, left, top, bot = 236, 150, 28, 16, 122
    n = len(price)
    x = lambda i: left + i * (W - left - 6) / (n - 1)
    y = lambda v: bot - v / 12000 * (bot - top)
    b = []
    for v in (0, 4000, 8000, 12000):
        b.append(f'<line x1="{left}" y1="{y(v):.1f}" x2="{W - 4}" y2="{y(v):.1f}" stroke="#EFEBE5"/>')
        b.append(t(left - 5, y(v) + 3, f"{v // 1000}K" if v else "0", 8, GREY, "end"))
    red = " ".join(f"{x(i):.1f},{y(v * 1.5):.1f}" for i, v in enumerate(norm))
    nor = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(norm))
    pr = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(price))
    b.append(f'<polyline points="{red}" fill="none" stroke="{RED}" stroke-width="1.2" stroke-dasharray="4 3"/>')
    b.append(f'<polyline points="{nor}" fill="none" stroke="{GREY2}" stroke-width="1.5"/>')
    b.append(f'<polyline points="{pr}" fill="none" stroke="{NAVY}" stroke-width="2.6" stroke-linejoin="round"/>')
    for i, lab, col, dx, dy, anc in ((8, "26 Jun AMBER", AMBER_TXT, -6, -8, "end"),
                                     (9, "3 Jul RED", RED, -6, -6, "end"),
                                     (14, "7 Aug: ₹108/kg, 4.6x", RED, 0, -7, "middle")):
        b.append(f'<circle cx="{x(i):.1f}" cy="{y(price[i]):.1f}" r="3.8" fill="{col}"/>')
        b.append(t(x(i) + dx, y(price[i]) + dy, lab, 8.5, col, anc, 700))
    for i, m in ((0, "May"), (5, "Jun"), (9, "Jul"), (13, "Aug"), (18, "Sep"), (22, "Oct")):
        b.append(t(x(i), bot + 14, m, 8.5, GREY, "middle"))
    b.append(t(W - 4, y(norm[-1]) + 12, "normal", 8, GREY2, "end"))
    b.append(t(W - 4, y(norm[-1] * 1.5) - 4, "RED line", 8, RED, "end"))
    return svg(W, 140, "".join(b))


def state_bars():
    # Wider Impact: onion mandi price vs national average, states with 1%+ of supply, 2015-2025
    rows = [("Madhya Pradesh", -45), ("Maharashtra", -27), ("Gujarat", -26), ("Rajasthan", -23),
            ("Telangana", -23), ("Uttar Pradesh", -16), ("Punjab", -10), ("West Bengal", 13)]
    W, lab, zero, sc = 238, 86, 176, 2.0
    b = [f'<line x1="{zero}" y1="0" x2="{zero}" y2="{len(rows) * 16 + 2}" stroke="#CFC8BF" stroke-width="1"/>']
    for i, (s, v) in enumerate(rows):
        yy = 2 + i * 16
        b.append(t(lab - 4, yy + 11, s, 9, INK, "end"))
        if v < 0:
            w = -v * sc
            b.append(f'<rect x="{zero - w:.1f}" y="{yy + 2}" width="{w:.1f}" height="11" rx="2" fill="{GREEN}"/>')
            b.append(t(zero - 4, yy + 11, f"{v}%", 9, "#FFFFFF", "end", 700) if w > 30 else t(zero - w - 4, yy + 11, f"{v}%", 9, INK, "end", 600))
        else:
            w = v * sc
            b.append(f'<rect x="{zero}" y="{yy + 2}" width="{w:.1f}" height="11" rx="2" fill="{RED}"/>')
            b.append(t(zero + w + 4, yy + 12, f"+{v}%", 9, INK, "start", 600))
    return svg(W, len(rows) * 16 + 4, "".join(b))


# ---------- HTML ----------
CSS = f"""
@page {{ size: 1024px 1536px; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: {CANVAS}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: {FONT}; color: {INK}; }}
.page {{ width: 1024px; height: 1536px; position: relative; overflow: hidden; background: {CANVAS};
         page-break-after: always; break-after: page; }}
.page:last-child {{ page-break-after: auto; break-after: auto; }}
.side {{ position: absolute; left: 8px; top: 8px; width: 160px; height: 1520px; background: {NAVY};
         border-radius: 16px; padding: 26px 18px 24px; color: #fff; display: flex; flex-direction: column; }}
.side .brand {{ font-size: 27px; line-height: 1.08; font-weight: 700; letter-spacing: -0.3px; }}
.side .tag {{ color: {LIME}; font-weight: 700; font-size: 15px; margin-top: 8px; }}
.side .desc {{ font-size: 12.5px; line-height: 1.35; margin-top: 12px; color: #EDEBF2; }}
.side .rule {{ height: 2px; background: {LIME}; margin: 24px 0 20px; opacity: .85; }}
.side .group {{ display: inline-block; background: {LIME}; color: {NAVY}; font-weight: 700; font-size: 16px;
               padding: 5px 12px; border-radius: 8px; }}
.side .div {{ font-size: 12px; margin-top: 8px; color: #EDEBF2; }}
.side .names {{ margin-top: 22px; font-size: 14px; line-height: 1.25; }}
.side .names div {{ margin-bottom: 15px; }}
.side .course {{ margin-top: auto; font-size: 12.5px; line-height: 1.35; color: #CFCDD8; }}
.side .pg {{ margin-top: 26px; font-size: 14px; font-weight: 700; }}
.side .pgname {{ color: {LIME}; font-weight: 700; font-size: 16px; line-height: 1.2; margin-top: 3px; }}
.main {{ position: absolute; left: 180px; top: 8px; width: 836px; height: 1520px; display: flex;
         flex-direction: column; gap: 9px; }}
.hdr {{ display: flex; align-items: flex-end; gap: 16px; padding: 2px 4px 0; height: 46px; }}
.hdr h1 {{ font-size: 37px; font-weight: 800; letter-spacing: -0.6px; line-height: 1; white-space: nowrap; }}
.hdr .sub {{ font-size: 13px; color: #4A4946; line-height: 1.25; padding-bottom: 3px; }}
.card {{ background: #fff; border-radius: 14px; padding: 11px 16px; }}
.lab {{ font-size: 10px; font-weight: 700; letter-spacing: 1.4px; color: {GREY}; text-transform: uppercase; }}
.ttl {{ font-size: 17px; font-weight: 700; line-height: 1.22; margin-top: 3px; letter-spacing: -0.2px; }}
.body {{ font-size: 12.5px; line-height: 1.38; margin-top: 5px; }}
.small {{ font-size: 11px; color: {GREY}; line-height: 1.35; }}
.sowhat {{ font-size: 12px; line-height: 1.36; margin-top: 5px; }}
.sowhat b {{ color: {NAVY}; }}
.row {{ display: flex; gap: 10px; }}
.take {{ display: flex; gap: 16px; align-items: stretch; position: relative; padding-left: 26px; }}
.take::before {{ content: ""; position: absolute; left: 12px; top: 14px; bottom: 14px; width: 6px;
                 background: {LIME}; border-radius: 3px; }}
.chip .n {{ white-space: nowrap; font-size: 30px; font-weight: 700; line-height: 1.05; letter-spacing: -0.5px; }}
.chip .l {{ font-size: 11.5px; color: {GREY}; line-height: 1.3; margin-top: 4px; }}
.chips {{ display: flex; gap: 0; }}
.chips .chip {{ padding: 2px 14px; border-left: 1px solid #E6E1DA; width: 128px; }}
.q {{ display: flex; gap: 12px; font-size: 13px; line-height: 1.25; margin-top: 6px; }}
.q b {{ color: {NAVY}; width: 22px; flex: none; }}
.steps {{ display: flex; align-items: stretch; margin-top: 8px; }}
.step {{ flex: 1; padding-right: 8px; }}
.step .h {{ font-size: 12.5px; font-weight: 700; }}
.step .n {{ white-space: nowrap; font-size: 22px; font-weight: 700; color: {NAVY}; line-height: 1.15; margin-top: 2px; }}
.step .d {{ font-size: 11px; color: {GREY}; line-height: 1.3; margin-top: 2px; }}
.chev {{ width: 18px; flex: none; display: flex; align-items: center; justify-content: center; color: #B9B3AA;
         font-size: 22px; }}
.mini {{ display: flex; align-items: center; gap: 10px; margin-top: 7px; }}
.mini .n {{ font-size: 20px; font-weight: 700; width: 66px; text-align: center; padding: 3px 0; border-radius: 6px; }}
.mini .l {{ font-size: 12px; }}
table.t {{ border-collapse: collapse; font-size: 11.5px; width: 100%; }}
table.t th {{ text-align: left; font-weight: 700; color: {INK}; border-bottom: 1.5px solid {INK}; padding: 3px 5px; }}
table.t td {{ padding: 3px 5px; border-bottom: 1px solid #ECE7E0; vertical-align: top; }}
.vk {{ display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 5px; vertical-align: 0; }}
.split {{ display: flex; height: 22px; border-radius: 5px; overflow: hidden; font-size: 11px; font-weight: 700;
          margin-top: 2px; }}
.split div {{ display: flex; align-items: center; justify-content: center; }}
.bgrid {{ display: grid; grid-template-columns: 1.12fr 1.2fr 1fr 1fr .9fr; gap: 0 11px; margin-top: 6px; }}
.bcol:last-child {{ border-left: none !important; padding-left: 0 !important; }}
.bcol + .bcol {{ border-left: 1px solid #ECE7E0; padding-left: 12px; }}
.bh {{ font-size: 13px; font-weight: 700; color: {NAVY}; margin-bottom: 4px; }}
.ms {{ font-size: 11px; line-height: 1.3; margin-bottom: 3px; }}
.cl {{ display: flex; gap: 6px; font-size: 11px; line-height: 1.3; margin-bottom: 2px; }}
.cl b {{ width: 36px; flex: none; text-align: right; }}
.ms b, .cl b {{ color: {NAVY}; }}
.foot {{ font-size: 10px; color: {GREY}; line-height: 1.4; padding: 0 6px; }}
.rules {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; }}
.rulec {{ background: #fff; border-radius: 14px; padding: 0 13px 13px; display: flex; flex-direction: column;
          overflow: hidden; }}
.rulec .edge {{ height: 5px; margin: 0 -13px 11px; }}
.rulec .a {{ font-size: 15px; font-weight: 700; line-height: 1.28; margin-top: 5px; }}
.rulec .b {{ font-size: 12.5px; line-height: 1.35; margin-top: auto; padding-top: 10px; }}
.rulec .o {{ font-size: 12.5px; line-height: 1.35; margin-top: 7px; color: {GREY}; }}
.rulec .b b, .rulec .o b {{ color: {INK}; }}
table.cal {{ border-collapse: separate; border-spacing: 3px; width: 100%; margin-top: 6px; table-layout: fixed; }}
table.cal th {{ font-size: 12px; font-weight: 700; background: #EFEBE5; border-radius: 4px; padding: 5px 0; }}
table.cal td {{ font-size: 10px; font-weight: 600; text-align: center; height: 44px; border-radius: 4px;
               line-height: 1.15; }}
table.cal td.v {{ font-size: 13px; font-weight: 700; text-align: left; padding-left: 4px; }}
.list .it {{ display: flex; gap: 10px; padding: 5px 0; border-bottom: 1px solid #ECE7E0; font-size: 13.5px;
             line-height: 1.38; }}
.list .it:last-child {{ border-bottom: 0; }}
.list .it b {{ color: {NAVY}; flex: none; width: 108px; }}
.para {{ font-size: 13px; line-height: 1.4; padding: 5px 0; border-bottom: 1px solid #ECE7E0; }}
.para:last-child {{ border-bottom: 0; }}
.para b {{ color: {NAVY}; }}
.lims {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 24px; margin-top: 4px; }}
.lims div {{ font-size: 12.5px; line-height: 1.35; padding: 4px 0; border-bottom: 1px solid #ECE7E0; }}
"""


def sidebar(page_no, page_name):
    names = ["Shreyaans Nahata", "Pratyasha Panigrahi", "Aarav Jagatramka", "Rasmi Bhukta", "Kanav Kukar",
             "Chittash K"]
    return f"""
<div class="side">
  <div class="brand">Aamdani<br>Atthanni</div>
  <div class="tag">TOP price risk</div>
  <div class="desc">Managing onion, potato and tomato price shocks for a contract caterer</div>
  <div class="rule"></div>
  <div><span class="group">Group C33</span></div>
  <div class="div">Division C · PGDM 2026–28</div>
  <div class="names">{''.join(f'<div>{n}</div>' for n in names)}</div>
  <div class="course">Data Visualization for Decision Making</div>
  <div class="pg">Page {page_no} of 2</div>
  <div class="pgname">{page_name}</div>
</div>"""


def page1():
    split = (f'<div class="split">'
             f'<div style="flex:3.29;background:{NAVY};color:#fff">Onion ₹3.3 cr</div>'
             f'<div style="flex:2.41;background:{POTATO};color:{INK}">Potato ₹2.4 cr</div>'
             f'<div style="flex:1.71;background:{ORANGE};color:#fff">Tomato ₹1.7 cr</div></div>')
    return f"""
<section class="page">
{sidebar(1, "The problem and what we found")}
<div class="main">
  <div class="hdr"><h1>Aamdani Atthanni, Kharcha Rupaiya</h1>
    <div class="sub">Earning half a rupee,<br>spending a whole one</div></div>

  <div class="card take">
    <div style="flex:1">
      <div class="lab">Summary</div>
      <div style="font-size:15px;font-weight:700;line-height:1.3;margin-top:3px">Price spikes added ₹7.4 cr to a
      150-kitchen caterer's vegetable bill in 2018–2025, 13% of what it spent. After inflation, onion and tomato
      cost about what they did in 2015–17. A buying plan agreed before each season limits the damage.</div>
    </div>
    <div class="chips" style="align-items:center">
      <div class="chip"><div class="n" style="color:{RED}">₹7.4 cr</div><div class="l">extra cost of shocks, 2018–25</div></div>
      <div class="chip"><div class="n" style="color:{RED}">28%</div><div class="l">of vegetable spend in 2024, the worst year</div></div>
      <div class="chip"><div class="n" style="color:{AMBER_TXT}">₹123</div><div class="l">buffer per kitchen a day</div></div>
    </div>
  </div>

  <div class="row">
    <div class="card" style="flex:1.05">
      <div class="lab">The problem</div>
      <div class="ttl">Fees are set for a year; vegetable prices move every week</div>
      <div class="body">Caterers run campus, office and hospital kitchens on per-plate fees fixed for a semester or
      a year. Onion, potato and tomato (TOP) go into almost every meal, and their mandi prices can double within
      weeks. The fee stays the same, so the caterer absorbs every shock in its margin.</div>
      <div class="body" style="margin-top:8px"><b>Who decides:</b> Head of Procurement (primary); the CFO, who
      prices client contracts; site and mess managers, who change menus.</div>
    </div>
    <div class="card" style="flex:1">
      <div class="lab">Decision questions</div>
      <div class="ttl">Five questions the analysis answers</div>
      <div class="q"><b>Q1</b>When should we buy, store or contract?</div>
      <div class="q"><b>Q2</b>Where should we buy, after freight?</div>
      <div class="q"><b>Q3</b>Can we see a shock coming?</div>
      <div class="q"><b>Q4</b>How big is the risk, and does storage help?</div>
      <div class="q"><b>Q5</b>Is the risk rising after inflation?</div>
    </div>
  </div>

  <div class="card">
    <div class="lab">Data and preparation</div>
    <div class="ttl">282,579 daily mandi records, cleaned and modelled <span style="font-size:12px;font-weight:400;color:#71716F">(full method on page 2)</span></div>
    <div class="steps">
      <div class="step"><div class="h">Source</div><div class="n">2015–2025</div>
        <div class="d">Agmarknet daily prices and arrivals in 31 states and UTs, via CEDA (Ashoka University)</div></div>
      <div class="chev">›</div>
      <div class="step"><div class="h">Clean</div><div class="n">1,331 rows</div>
        <div class="d">194 price and 130 arrival outliers blanked; 1,007 prices fixed; gaps never filled</div></div>
      <div class="chev">›</div>
      <div class="step"><div class="h">Verify</div><div class="n">0.82–0.94</div>
        <div class="d">correlation with prices on agmarknet.gov.in, 2021–25</div></div>
      <div class="chev">›</div>
      <div class="step" style="flex:1.45"><div class="h">Model</div><div class="n">vs a 3-year normal</div>
        <div class="d">same month, previous 3 years. AMBER = 20% above, shock (RED) = 50% above. Inflation: World Bank CPI (FP.CPI.TOTL)</div></div>
    </div>
  </div>

  <div class="row">
    <div class="card" style="flex:1">
      <div class="lab">Insight 1 · Q4</div>
      <div class="ttl">More than half of the ₹7.4 cr came in 2020 and 2024</div>
      <div class="small" style="margin-top:3px">Extra cost of shocks for 150 kitchens, ₹ cr</div>
      <div style="margin-top:4px">{cost_by_year()}</div>
      {split}
      <div class="sowhat">No one can schedule a bad year, so the buffer has to be in the client price before
      one arrives.</div>
    </div>
    <div class="card" style="flex:1">
      <div class="lab">Insight 2 · Q5</div>
      <div class="ttl">After inflation only potato got dearer, and the swings have not eased</div>
      <div style="display:flex;gap:14px;margin-top:8px">
        <div style="width:138px">
          <div class="small">Real price change,<br>2022–24 vs 2015–17</div>
          <div class="mini"><div class="n" style="color:{GREEN};background:#E7F4EC">-5%</div><div class="l">Onion</div></div>
          <div class="mini"><div class="n" style="color:{INK};background:#F1EEE9">+1%</div><div class="l">Tomato</div></div>
          <div class="mini"><div class="n" style="color:{RED};background:#FBE7E8">+33%</div><div class="l">Potato</div></div>
        </div>
        <div style="flex:1;border-left:1px solid #ECE7E0;padding-left:12px">
          <div class="small">Price swings in a year (volatility)</div>
          {slope_volatility()}
        </div>
      </div>
      <div class="small" style="margin-top:4px">Months 20%+ above normal: onion 37%, potato 43%, tomato 28%.</div>
      <div class="sowhat">Contracts and storage handle the swings. Potato is the one vegetable whose base budget
      also needs to rise.</div>
    </div>
  </div>

  <div class="card">
    <div class="lab">Insight 3 · Q1</div>
    <div class="ttl">Every vegetable has a cheap season and a dear one</div>
    <div style="display:flex;gap:22px;margin-top:4px">
      <div style="flex:none;width:500px">
        <div class="small">Onion in a typical year: each month's price vs that year's average (dashed line = 1.00), 2015–2024</div>
        {onion_year()}
      </div>
      <div style="flex:1;padding-top:6px">
        <div style="font-size:12.5px;font-weight:700;margin-bottom:4px">Cheapest and dearest month</div>
        <table class="t">
          <tr><th>Vegetable</th><th>Cheapest</th><th>Dearest</th></tr>
          <tr><td><span class="vk" style="background:{NAVY}"></span>Onion</td><td>May</td><td>Nov</td></tr>
          <tr><td><span class="vk" style="background:{POTATO};outline:1px solid {POTATO_EDGE}"></span>Potato</td><td>Feb</td><td>Nov</td></tr>
          <tr><td><span class="vk" style="background:{ORANGE}"></span>Tomato</td><td>Mar</td><td>Jul</td></tr>
        </table>
        <div style="display:flex;align-items:center;gap:10px;margin-top:12px">
          <div style="white-space:nowrap;font-size:20px;font-weight:700;color:{GREEN};background:#E7F4EC;border-radius:7px;padding:4px 10px">7 of 10 years</div>
          <div class="small" style="color:{INK}">onion's cheapest month fell in Mar–Jun</div>
        </div>
      </div>
    </div>
    <div class="sowhat">Buy onion and potato for storage in their cheap months. Tomato does not keep, so fix its
    price before July.</div>
  </div>

  <div class="row">
    <div class="card" style="flex:none;width:552px">
      <div class="lab">Insight 4 · Q3</div>
      <div class="ttl">An AMBER alert gives one to four weeks' notice, too little time to negotiate</div>
      <div style="display:flex;gap:10px;margin-top:6px">
        <div style="flex:none;width:262px">
          <div class="small" style="margin-bottom:4px">AMBER alerts followed by a shock within 8 weeks</div>
          {amber_bars()}
          <div class="small">For onion, a shock followed 15% of normal weeks; after AMBER it was 5.2x as likely.</div>
        </div>
        <div style="flex:1;border-left:1px solid #ECE7E0;padding-left:10px">
          <div style="font-size:12px;font-weight:700">Tomato, July 2023: one week from AMBER to RED</div>
          <div class="small">Weekly price, ₹/qtl</div>
          {tomato_2023()}
        </div>
      </div>
      <div class="sowhat">Agree the response before the season, so AMBER starts a plan already signed off.</div>
    </div>
    <div class="card" style="flex:1">
      <div class="lab">Insight 5 · Q2</div>
      <div class="ttl">Producing states sell up to 45% below the national price</div>
      <div style="display:flex;gap:10px;margin-top:6px">
        <div style="flex:none;width:240px">
          <div class="small" style="margin-bottom:4px">Onion price vs national average, 2015–25</div>
          {state_bars()}
        </div>
      </div>
      <div style="font-size:12px;font-weight:700;margin-top:6px">Best source for West Bengal, after freight</div>
      <table class="t" style="margin-top:3px">
        <tr><td style="width:50px"><b>Onion</b></td><td>Madhya Pradesh, 22% below local</td></tr>
        <tr><td><b>Potato</b></td><td>West Bengal (buy local)</td></tr>
        <tr><td><b>Tomato</b></td><td>Madhya Pradesh</td></tr>
      </table>
      <div class="sowhat">Compare suppliers on landed cost, meaning price plus freight.</div>
    </div>
  </div>

  <div class="foot" style="margin-top:auto">Source: Agmarknet (DMI, Ministry of Agriculture) via CEDA, Ashoka University;
  agmarknet.gov.in; World Bank CPI. The 150-kitchen caterer is illustrative. Volatility = coefficient of variation of the
  monthly price. Page 2: what to do.</div>
</div>
</section>"""


CAL = {
    "Onion": ["BUY SPOT", "BUY SPOT", "BUY + STORE", "BUY + STORE", "BUY + STORE", "BUY + STORE", "BUY SPOT",
              "BUY SPOT", "BUY SPOT", "USE STOCK", "USE STOCK", "USE STOCK"],
    "Potato": ["BUY + STORE", "BUY + STORE", "BUY + STORE", "BUY + STORE", "BUY SPOT", "BUY SPOT", "BUY SPOT",
               "BUY SPOT", "BUY SPOT", "BUY SPOT", "USE STOCK", "BUY SPOT"],
    "Tomato": ["LOCK CONTRACT", "LOCK CONTRACT", "LOCK CONTRACT", "LOCK CONTRACT", "LOCK CONTRACT", "BUY SPOT",
               "SUBSTITUTE", "SUBSTITUTE", "BUY SPOT", "SUBSTITUTE", "SUBSTITUTE", "BUY SPOT"],
}  # Action Plan: buying calendar
CAL_COL = {"BUY + STORE": (GREEN, "#fff"), "LOCK CONTRACT": (TEAL, "#fff"), "BUY SPOT": ("#F4EFE8", INK),
           "USE STOCK": (ORANGE, "#fff"), "SUBSTITUTE": (RED, "#fff")}


def calendar():
    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    head = '<tr><th style="background:none;width:70px"></th>' + "".join(f"<th>{m}</th>" for m in months) + "</tr>"
    rows = ""
    for veg, acts in CAL.items():
        cells = ""
        for a in acts:
            bg, fg = CAL_COL[a]
            label = a.replace("SUBSTITUTE", '<span style="font-size:8.5px;letter-spacing:-0.2px">SUBSTITUTE</span>').replace(" + ", "&nbsp;+<br>").replace("LOCK ", "LOCK<br>").replace("BUY SPOT", "BUY<br>SPOT") \
                     .replace("USE STOCK", "USE<br>STOCK")
            cells += f'<td style="background:{bg};color:{fg}">{label}</td>'
        rows += f'<tr><td class="v">{veg}</td>{cells}</tr>'
    return f'<table class="cal">{head}{rows}</table>'


def page2():
    rules = [
        (RED, "Rule 1", "BUDGET: add ₹123 per kitchen a day to client prices to cover shocks.",
         "shocks cost ₹7.4 cr in 2018–25 (Insight 1).", "CFO, client contracts"),
        (TEAL, "Rule 2", "CONTRACTS: fix the price on 30–40% of potato and tomato; buy the rest at market price.",
         "the swings have not eased since 2015–17 (Insight 2).", "Head of Procurement, CFO"),
        (GREEN, "Rule 3", "TIMING: buy onion to store in Mar–Jun and potato in Jan–Apr; sign tomato contracts in Jan–Apr.",
         "storing onion from Apr to Oct paid off in 9 of 11 years (Insight 3).", "Head of Procurement"),
        (NAVY, "Rule 4", "SOURCING: for West Bengal kitchens, buy onion and tomato from Madhya Pradesh and potato locally.",
         "Madhya Pradesh onion is 22% below local after freight (Insight 5).", "Head of Procurement"),
        (AMBER, "Rule 5", "SIGNALS: at AMBER, start the agreed response (contracts, stored stock, recipe swaps).",
         "20 of 41 AMBER alerts led to a shock within 8 weeks (Insight 4).", "Site and mess managers"),
    ]
    rc = "".join(f'<div class="rulec"><div class="edge" style="background:{c}"></div><div class="lab">{n}</div>'
                 f'<div class="a">{escape(a)}</div><div class="b"><b>Because:</b> {escape(b)}</div>'
                 f'<div class="o"><b>Owner:</b> {escape(o)}</div></div>' for c, n, a, b, o in rules)
    legend = " · ".join(f'<b style="color:{INK}">{k}:</b> {v}' for k, v in (
        ("BUY + STORE", "cheap, buy extra and store"), ("LOCK CONTRACT", "cheap but perishable, fix the price"),
        ("BUY SPOT", "normal, buy as needed"), ("USE STOCK", "dear, use stored stock"),
        ("SUBSTITUTE", "dear, change recipes")))
    lims = ["150 kitchens using 20 kg each of onion and potato and 15 kg of tomato a day are an illustrative example.",
            "The early-warning results rest on small samples (8 onion, 8 potato, 25 tomato alerts) and show a past pattern only.",
            "The most common daily mandi price stands in for the purchase price; APMC markets only.",
            "Arrivals are missing for Jun–Jul 2024 and part of Dec 2023 and were left blank.",
            "Freight (₹30/qtl per 100 km, higher on long trips), storage cost and spoilage are assumptions.",
            "This is an exploratory look at past prices and makes no price forecast."]
    return f"""
<section class="page">
{sidebar(2, "What to do")}
<div class="main">
  <div class="hdr"><h1 style="font-size:44px">What to do</h1>
    <div class="sub" style="font-size:15px">Five rules, each traced to an insight on page 1</div></div>

  <div class="card take" style="padding-top:16px;padding-bottom:16px">
    <div>
      <div class="lab">The plan</div>
      <div style="font-size:27px;font-weight:700;line-height:1.28;margin-top:5px;letter-spacing:-0.3px">Buy in the
      cheap season, source from producing states, act at AMBER, and price a shock buffer into client contracts.</div>
    </div>
  </div>

  <div class="rules" style="height:300px">{rc}</div>

  <div class="card">
    <div class="lab">The calendar</div>
    <div class="ttl" style="font-size:22px">What to do each month</div>
    <div class="small" style="margin-top:4px">{legend}</div>
    {calendar()}
  </div>

  <div class="row">
    <div class="card" style="flex:1">
      <div class="lab">Making it work</div>
      <div class="ttl" style="font-size:20px">A simple operating rhythm</div>
      <div class="list" style="margin-top:4px">
        <div class="it"><b>Weekly</b><span>Check each vegetable's price vs normal; start the agreed response at AMBER.</span></div>
        <div class="it"><b>Each order</b><span>Follow the calendar and the cheapest landed source.</span></div>
        <div class="it"><b>Each contract</b><span>Build in the ₹123 buffer or a price-escalation clause.</span></div>
        <div class="it"><b>Each quarter</b><span>Review storage, contract cover and supplier quotes against freight.</span></div>
      </div>
    </div>
    <div class="card" style="flex:1">
      <div class="lab">Beyond the kitchen</div>
      <div class="ttl" style="font-size:20px">The same data helps others</div>
      <div style="margin-top:4px">
        <div class="para"><b>Farmers and FPOs:</b> the buyer's cheapest month is the seller's worst. Storing onion
        for a Nov sale pays when the price swing beats the storage cost; forward contracts with caterers split it.</div>
        <div class="para"><b>Policymakers:</b> 6 of 8 onion AMBER alerts became shocks, about 3 weeks later.
        Releasing buffer stock at AMBER gets supply into markets before the spike.</div>
      </div>
    </div>
  </div>

  <div class="card">
    <div class="lab">How the numbers were built</div>
    <div class="bgrid">
      <div class="bcol">
        <div class="bh">1 · Sources</div>
        <div class="ms">Agmarknet (DMI) daily prices and arrivals via CEDA, Ashoka University, Jan 2015 to Oct 2025,
        India and 31 states: <b>282,579</b> records, in line with agmarknet.gov.in (r 0.82–0.94).</div>
        <div class="ms">World Bank CPI for India (FP.CPI.TOTL, all items, annual, via its API), rebased to 2015 = 100.</div>
      </div>
      <div class="bcol">
        <div class="bh">2 · Cleaning (Python)</div>
        <div class="cl"><b>194</b><span>price outliers blanked (over 3x or under 1/3 of 15-day median)</span></div>
        <div class="cl"><b>1,007</b><span>modal prices clipped to the day's min–max</span></div>
        <div class="cl"><b>130</b><span>arrival outliers blanked (over 10x median)</span></div>
        <div class="cl"><b>346</b><span>broken arrivals blanked and flagged</span></div>
        <div class="ms"><b>1,331</b> rows fixed. Gaps left blank; no rows dropped.</div>
      </div>
      <div class="bcol">
        <div class="bh">3 · Model (Power BI)</div>
        <div class="ms">Star schema: 3 fact tables (national, state, weekly), 4 dimensions (date and season, vegetable, state, CPI).</div>
        <div class="ms">Days rolled up to weeks, shock runs counted in DAX, CPI matched by year.</div>
      </div>
      <div class="bcol">
        <div class="bh">4 · Main measures</div>
        <div class="ms"><b>Seasonal Norm:</b> same month, past 3 years</div>
        <div class="ms"><b>Price vs Norm:</b> AMBER +20%, RED +50%</div>
        <div class="ms"><b>Extra Cost:</b> (price − norm) × kg × kitchens</div>
        <div class="ms"><b>Seasonal Index:</b> month ÷ yearly average</div>
        <div class="ms"><b>Hit Rate:</b> AMBER weeks reaching RED in 8 weeks</div>
      </div>
      <div class="bcol">
        <div class="bh" style="visibility:hidden">.</div>
        <div class="ms"><b>Landed Price:</b> price + freight by distance</div>
        <div class="ms"><b>Real Price:</b> price × 100 ÷ CPI</div>
        <div class="ms"><b>Volatility:</b> std. dev. ÷ mean</div>
        <div class="ms"><b>Weekly normal:</b> same week, up to 3 past years</div>
      </div>
    </div>
  </div>

  <div class="card">
    <div class="lab">Assumptions and limits</div>
    <div class="lims">{''.join(f'<div>{escape(x)}</div>' for x in lims)}</div>
  </div>

  <div class="foot" style="margin-top:auto">Sources: Agmarknet (DMI) via CEDA, Ashoka University; agmarknet.gov.in;
  World Bank CPI (FP.CPI.TOTL, via the World Bank API). Events: Bloomberg (Oct 2019), PIB (Oct 2020), USDA FAS (Sep 2020), NBC (Jul 2023), Business Today
  (Jul 2024). Interactive report: C_G33_AamdaniAtthanni_PBIX.pbix</div>
</div>
</section>"""


def main():
    html = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<title>Aamdani Atthanni · Group C33 · Infographic</title><style>{CSS}</style></head>'
            f'<body>{page1()}{page2()}</body></html>')
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    url = "file:///" + OUT_HTML.replace("\\", "/")
    common = [EDGE, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars"]
    subprocess.run(common + ["--no-pdf-header-footer", f"--print-to-pdf={OUT_PDF}", url], check=True,
                   capture_output=True)
    subprocess.run(common + ["--window-size=1024,3072", f"--screenshot={OUT_PNG}", url], check=True,
                   capture_output=True)
    print("wrote", OUT_HTML, OUT_PDF, OUT_PNG, sep="\n")


if __name__ == "__main__":
    main()
