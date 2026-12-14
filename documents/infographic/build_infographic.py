"""Build the one-page project infographic (HTML with inline SVG charts) and print it to PDF.

Five pictures tell the story; text is kept to a title and one "So what" line each.
Every number is taken from the Power BI report (C_G33_AamdaniAtthanni) at default settings,
or is a simple sum/rounding of figures it shows. Sources are noted next to each block.

Run:  python build_infographic.py
Out:  C_G33_AamdaniAtthanni_Infographic.pdf (+ .html and preview.png, regenerated each run)
"""
import os
import subprocess
from html import escape

from build_infographic_2page import (AMBER, AMBER_TXT, BEIGE, CAL, CAL_COL, CANVAS, EDGE, FONT, GREEN, GREY,
                                     GREY2, INK, LIME, NAVY, ORANGE, POTATO, POTATO_EDGE, RED, TEAL, VEG, rbar,
                                     svg, t)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_HTML = os.path.join(HERE, "C_G33_AamdaniAtthanni_Infographic.html")
OUT_PDF = os.path.join(HERE, "C_G33_AamdaniAtthanni_Infographic.pdf")
OUT_PNG = os.path.join(HERE, "preview.png")


# ---------- pictures ----------
def cost_by_year(W=390, H=124):
    # Cost of Shocks: extra cost of shocks by year, ₹ cr, 150 kitchens
    years = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
    vals = [0.26, 1.10, 2.00, 0.46, 0.23, 0.79, 2.22, 0.36]
    top, base = 34, H - 20
    step = W / len(years)
    bw = step * 0.64
    scale = (base - top) / 2.3
    b = []
    for i, (yr, v) in enumerate(zip(years, vals)):
        x = i * step + (step - bw) / 2
        h = v * scale
        hot = yr in (2020, 2024)
        b.append(rbar(x, base - h, bw, h, RED if hot else BEIGE, 4))
        b.append(t(x + bw / 2, base - h - 6, f"₹{v:.1f}", 11 if hot else 10, INK if hot else GREY, "middle",
                   700 if hot else 400))
        b.append(t(x + bw / 2, base + 15, yr, 10, GREY, "middle"))
    for yr, note in ((2020, "Covid + rain"), (2024, "Extreme heat")):
        x = years.index(yr) * step + step / 2
        b.append(t(x, 12, note, 9.5, RED, "middle", 600))
    return svg(W, H, "".join(b))


def slope_volatility(W=230, H=126):
    # Risk Trend: price volatility (CV), 2015-17 vs 2022-24
    data = [("Tomato", 40, 51), ("Onion", 34, 34), ("Potato", 15, 23)]
    x1, x2, top, bot = 40, 172, 14, H - 30
    y = lambda v: bot - (v - 10) / (55 - 10) * (bot - top)
    b = []
    for xx in (x1, x2):
        b.append(f'<line x1="{xx}" y1="{top - 6}" x2="{xx}" y2="{bot + 4}" stroke="#E6E1DA"/>')
    for name, a, c in data:
        col = VEG[name]
        stroke = POTATO_EDGE if name == "Potato" else col
        b.append(f'<line x1="{x1}" y1="{y(a):.1f}" x2="{x2}" y2="{y(c):.1f}" stroke="{stroke}" stroke-width="3"/>')
        for xx, v in ((x1, a), (x2, c)):
            b.append(f'<circle cx="{xx}" cy="{y(v):.1f}" r="5" fill="{col}" stroke="{stroke}"/>')
        b.append(t(x1 - 10, y(a) + 4, f"{a}%", 11, INK, "end", 600))
        b.append(t(x2 + 10, y(c) + 4, f"{c}%", 11, INK, "start", 700 if c > a else 600))
        dy = {"Tomato": -9, "Onion": 14, "Potato": 15}[name]
        b.append(t((x1 + x2) / 2, (y(a) + y(c)) / 2 + dy, name, 9.5, GREY, "middle"))
    b.append(t(x1, bot + 20, "2015–17", 10, GREY, "middle"))
    b.append(t(x2, bot + 20, "2022–24", 10, GREY, "middle"))
    return svg(W, H, "".join(b))


def amber_bars(W=206):
    # Early Warning: AMBER alerts followed by a shock within 8 weeks, and the usual lead time
    rows = [("Onion", 6, 8, "~3 weeks"), ("Potato", 3, 8, "~4 weeks"), ("Tomato", 11, 25, "~1 week")]
    bx, bw = 48, 96
    b = []
    for i, (name, k, n, lead) in enumerate(rows):
        y = 4 + i * 36
        share = k / n
        col = VEG[name]
        b.append(t(0, y + 16, name, 10.5, INK, "start", 600))
        b.append(f'<rect x="{bx}" y="{y + 3}" width="{bw}" height="20" rx="4" fill="#EFEBE5"/>')
        b.append(f'<rect x="{bx}" y="{y + 3}" width="{bw * share:.1f}" height="20" rx="4" fill="{col}"'
                 + (f' stroke="{POTATO_EDGE}"' if name == "Potato" else "") + "/>")
        lab = f"{k} of {n}"
        inside = bw * share > 44
        b.append(t(bx + 6 if inside else bx + bw * share + 5, y + 17, lab, 10,
                   ("#fff" if name != "Potato" else INK) if inside else INK, "start", 700))
        b.append(t(bx + bw + 8, y + 17, lead, 10, GREY, "start"))
    return svg(W, 112, "".join(b))


def tomato_2023(W=300, H=170):
    # July 2023 Case: tomato weekly price and normal, ₹/qtl, May-Oct 2023 (as plotted in the report)
    price = [1261, 1285, 1322, 1361, 1317, 1498, 1671, 1989, 2757, 5173, 6660, 7658, 7485, 8095, 10785, 9252,
             7191, 4115, 3015, 2284, 1803, 1600, 1567, 1524, 1505, 1544, 1762]
    norm = [1454, 1558, 1598, 1689, 1751, 1866, 1910, 2001, 2122, 2248, 2304, 2355, 2445, 2410, 2338, 2288,
            2252, 2243, 2363, 2499, 2650, 2712, 2813, 2933, 3028, 3168, 3129]
    left, top, bot = 30, 18, H - 22
    n = len(price)
    x = lambda i: left + i * (W - left - 8) / (n - 1)
    y = lambda v: bot - v / 12000 * (bot - top)
    b = []
    for v in (0, 4000, 8000, 12000):
        b.append(f'<line x1="{left}" y1="{y(v):.1f}" x2="{W - 6}" y2="{y(v):.1f}" stroke="#EFEBE5"/>')
        b.append(t(left - 5, y(v) + 3, f"₹{v // 1000}K" if v else "0", 8.5, GREY, "end"))
    pts = lambda arr, k=1: " ".join(f"{x(i):.1f},{y(v * k):.1f}" for i, v in enumerate(arr))
    b.append(f'<polyline points="{pts(norm, 1.5)}" fill="none" stroke="{RED}" stroke-width="1.3" stroke-dasharray="4 3"/>')
    b.append(f'<polyline points="{pts(norm)}" fill="none" stroke="{GREY2}" stroke-width="1.6"/>')
    b.append(f'<polyline points="{pts(price)}" fill="none" stroke="{NAVY}" stroke-width="3" stroke-linejoin="round"/>')
    for i, col in ((8, AMBER), (9, RED), (14, RED)):
        b.append(f'<circle cx="{x(i):.1f}" cy="{y(price[i]):.1f}" r="4.2" fill="{col}" stroke="#fff"/>')
    b.append(t(x(14), y(price[14]) - 9, "7 Aug: ₹108/kg, 4.6x normal", 9.5, RED, "middle", 700))
    for i, m in ((0, "May"), (5, "Jun"), (9, "Jul"), (13, "Aug"), (18, "Sep"), (22, "Oct")):
        b.append(t(x(i), bot + 15, m, 9, GREY, "middle"))
    b.append(t(W - 6, y(norm[-1]) - 4, "normal", 8.5, GREY2, "end"))
    return svg(W, H, "".join(b))


def state_bars(W=262):
    # Wider Impact: onion mandi price vs national average, states with 1%+ of supply, 2015-2025
    rows = [("Madhya Pradesh", -45), ("Maharashtra", -27), ("Gujarat", -26), ("Rajasthan", -23),
            ("Telangana", -23), ("Uttar Pradesh", -16), ("Punjab", -10), ("West Bengal", 13)]
    lab, zero, sc, rh = 92, 192, 2.2, 16.5
    b = [f'<line x1="{zero}" y1="0" x2="{zero}" y2="{len(rows) * rh}" stroke="#CFC8BF"/>']
    for i, (s, v) in enumerate(rows):
        yy = i * rh
        b.append(t(lab - 4, yy + 13, s, 10, INK if s in ("Madhya Pradesh", "West Bengal") else GREY, "end",
                   700 if s in ("Madhya Pradesh", "West Bengal") else 400))
        w = abs(v) * sc
        if v < 0:
            b.append(f'<rect x="{zero - w:.1f}" y="{yy + 3}" width="{w:.1f}" height="13" rx="2" fill="{GREEN}"/>')
            b.append(t(zero - 4, yy + 13.5, f"{v}%", 9.5, "#fff", "end", 700) if w > 32
                     else t(zero - w - 4, yy + 13.5, f"{v}%", 9.5, INK, "end", 600))
        else:
            b.append(f'<rect x="{zero}" y="{yy + 3}" width="{w:.1f}" height="13" rx="2" fill="{RED}"/>')
            b.append(t(zero + w + 4, yy + 13.5, f"+{v}%", 9.5, INK, "start", 700))
    return svg(W, len(rows) * rh + 2, "".join(b))


def calendar():
    # Action Plan: buying calendar; cheapest/dearest month from the Action Plan insight
    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    lows = {"Onion": ("May", "Nov"), "Potato": ("Feb", "Nov"), "Tomato": ("Mar", "Jul")}
    head = '<tr><th class="vh"></th>' + "".join(f"<th>{m}</th>" for m in months) + "</tr>"
    rows = ""
    for veg, acts in CAL.items():
        lo, hi = lows[veg]
        cells = ""
        for m, a in zip(months, acts):
            bg, fg = CAL_COL[a]
            label = (a.replace("SUBSTITUTE", '<span style="font-size:8.5px;letter-spacing:-.2px">SUBSTITUTE</span>')
                     .replace(" + ", "&nbsp;+<br>").replace("LOCK ", "LOCK<br>").replace("BUY SPOT", "BUY<br>SPOT")
                     .replace("USE STOCK", "USE<br>STOCK"))
            mark = ""
            if m == lo:
                mark = '<i class="mk" style="background:#fff;color:%s">cheapest</i>' % GREEN
            elif m == hi:
                mark = '<i class="mk" style="background:#fff;color:%s">dearest</i>' % RED
            cells += f'<td style="background:{bg};color:{fg}">{mark}{label}</td>'
        rows += f'<tr><td class="v"><span class="vk" style="background:{VEG[veg]}"></span>{veg}</td>{cells}</tr>'
    return f'<table class="cal">{head}{rows}</table>'


# ---------- page ----------
CSS = f"""
@page {{ size: 1024px 1536px; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: {CANVAS}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: {FONT}; color: {INK}; }}
.page {{ width: 1024px; height: 1536px; position: relative; overflow: hidden; background: {CANVAS}; }}
.side {{ position: absolute; left: 8px; top: 8px; width: 150px; height: 1520px; background: {NAVY};
         border-radius: 16px; padding: 24px 16px 22px; color: #fff; display: flex; flex-direction: column; }}
.side .brand {{ font-size: 25px; line-height: 1.08; font-weight: 700; }}
.side .tag {{ color: {LIME}; font-weight: 700; font-size: 14px; margin-top: 8px; }}
.side .desc {{ font-size: 12px; line-height: 1.35; margin-top: 10px; color: #EDEBF2; }}
.side .rule {{ height: 2px; background: {LIME}; margin: 22px 0 18px; opacity: .85; }}
.side .group {{ display: inline-block; background: {LIME}; color: {NAVY}; font-weight: 700; font-size: 15px;
               padding: 4px 11px; border-radius: 8px; }}
.side .div {{ font-size: 11.5px; margin-top: 8px; color: #EDEBF2; }}
.side .names {{ margin-top: 20px; font-size: 13.5px; line-height: 1.25; }}
.side .names div {{ margin-bottom: 14px; }}
.side .course {{ margin-top: auto; font-size: 12px; line-height: 1.35; color: #CFCDD8; }}
.main {{ position: absolute; left: 168px; top: 8px; width: 848px; height: 1520px; display: flex;
         flex-direction: column; gap: 9px; }}
.hdr {{ display: flex; align-items: flex-end; gap: 14px; padding: 2px 4px 0; height: 44px; }}
.hdr h1 {{ font-size: 36px; font-weight: 800; letter-spacing: -0.6px; line-height: 1; white-space: nowrap; }}
.hdr .sub {{ font-size: 13px; color: #4A4946; line-height: 1.25; padding-bottom: 2px; }}
.card {{ background: #fff; border-radius: 14px; padding: 11px 15px; min-width: 0; }}
.lab {{ font-size: 10px; font-weight: 700; letter-spacing: 1.4px; color: {GREY}; text-transform: uppercase; }}
.lab .q {{ color: {NAVY}; }}
.ttl {{ font-size: 16.5px; font-weight: 700; line-height: 1.22; margin-top: 3px; letter-spacing: -0.2px; }}
.small {{ font-size: 11px; color: {GREY}; line-height: 1.3; }}
.sw {{ font-size: 12.5px; line-height: 1.35; margin-top: 6px; padding-top: 6px; border-top: 1px solid #EFEBE5; }}
.sw b {{ color: {NAVY}; }}
.row {{ display: flex; gap: 9px; }}
.take {{ display: flex; gap: 14px; align-items: center; position: relative; padding-left: 26px; }}
.take::before {{ content: ""; position: absolute; left: 12px; top: 12px; bottom: 12px; width: 6px;
                 background: {LIME}; border-radius: 3px; }}
.chip {{ padding: 0 11px; border-left: 1px solid #E6E1DA; flex: none; }}
.chip .n {{ font-size: 28px; font-weight: 700; line-height: 1.05; white-space: nowrap; }}
.chip .l {{ font-size: 11px; color: {GREY}; line-height: 1.25; margin-top: 3px; width: 96px; }}
.ctx .line {{ font-size: 12.5px; line-height: 1.3; padding: 2px 0 2px 12px; position: relative; }}
.ctx .line::before {{ content: ""; position: absolute; left: 0; top: 8px; width: 5px; height: 5px;
                      border-radius: 50%; background: {RED}; }}
.qs {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 12px; margin-top: 5px; }}
.qs div {{ font-size: 12px; line-height: 1.3; padding: 2px 0; white-space: nowrap; }}
.qs b {{ color: {NAVY}; margin-right: 5px; }}
.mini {{ display: flex; align-items: center; gap: 9px; margin-top: 8px; }}
.mini .n {{ font-size: 21px; font-weight: 700; width: 70px; text-align: center; padding: 3px 0; border-radius: 6px; }}
.mini .l {{ font-size: 12px; }}
table.cal {{ border-collapse: separate; border-spacing: 3px; width: 100%; margin-top: 5px; table-layout: fixed; }}
table.cal th {{ font-size: 11.5px; font-weight: 700; background: #EFEBE5; border-radius: 4px; padding: 4px 0; }}
table.cal th.vh {{ background: none; width: 76px; }}
table.cal td {{ font-size: 9.5px; font-weight: 600; text-align: center; height: 34px; border-radius: 4px;
               line-height: 1.12; position: relative; }}
table.cal td.v {{ font-size: 13px; font-weight: 700; text-align: left; padding-left: 2px; }}
.mk {{ position: absolute; left: 50%; top: -7px; transform: translateX(-50%); font-style: normal; font-size: 8px;
       font-weight: 700; padding: 0 4px; border-radius: 6px; line-height: 12px; white-space: nowrap;
       box-shadow: 0 0 0 1px #E2DBD2; }}
.vk {{ display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 5px; }}
.legend {{ font-size: 10.5px; color: {GREY}; margin-top: 3px; }}
.legend span {{ display: inline-block; width: 10px; height: 10px; border-radius: 2px; vertical-align: -1px;
                margin: 0 4px 0 10px; }}
.split {{ display: flex; height: 22px; border-radius: 5px; overflow: hidden; font-size: 11px; font-weight: 700; }}
.split div {{ display: flex; align-items: center; justify-content: center; }}
.plan {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; margin-top: 7px; }}
.tile {{ border-radius: 10px; padding: 9px 10px; background: #F6F3EE; border-top: 4px solid; }}
.tile .k {{ font-size: 11.5px; font-weight: 800; letter-spacing: .6px; }}
.tile .a {{ font-size: 12.5px; font-weight: 600; line-height: 1.28; margin-top: 3px; }}
.tile .f {{ font-size: 10.5px; color: {GREY}; margin-top: 3px; line-height: 1.25; }}
.facts {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2px 14px; margin-top: 5px; }}
.facts div {{ font-size: 11.5px; line-height: 1.35; white-space: nowrap; }}
.facts b {{ color: {NAVY}; }}
.lim .li {{ font-size: 11.5px; line-height: 1.35; padding: 1px 0 1px 11px; position: relative; white-space: nowrap; }}
.lim .li::before {{ content: "–"; position: absolute; left: 0; color: {GREY}; }}
table.src {{ border-collapse: collapse; width: 100%; font-size: 11.5px; margin-top: 3px; }}
table.src td {{ padding: 3px 4px; border-bottom: 1px solid #EFEBE5; }}
.key {{ font-size: 10px; color: {GREY}; margin-top: 1px; }}
.key span {{ display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin: 0 3px 0 6px; }}
.key span.ln {{ width: 14px; height: 0; border-radius: 0; border-top: 1.5px dashed {RED}; vertical-align: 3px; }}
.best {{ font-size: 12px; line-height: 1.4; margin-top: 6px; background: #F6F3EE; border-radius: 8px; padding: 5px 9px; }}
.best b {{ color: {NAVY}; }}
.bgrid {{ display: grid; grid-template-columns: 1.12fr 1.2fr 1fr 1fr .88fr; gap: 0 11px; margin-top: 5px; }}
.bcol + .bcol {{ border-left: 1px solid #EFEBE5; padding-left: 10px; }}
.bcol:last-child {{ border-left: none; padding-left: 0; }}
.bh {{ font-size: 12px; font-weight: 700; color: {NAVY}; margin-bottom: 3px; }}
.bl {{ font-size: 10.8px; line-height: 1.32; margin-bottom: 4px; }}
.bl b, .cl b, .ms b, .limrow b {{ color: {NAVY}; }}
.cl {{ display: flex; gap: 5px; font-size: 10.5px; line-height: 1.26; margin-bottom: 2px; }}
.cl b {{ width: 34px; flex: none; text-align: right; }}
.ms {{ font-size: 10.5px; line-height: 1.26; margin-bottom: 2px; }}
.limrow {{ font-size: 11px; line-height: 1.35; margin-top: 6px; padding-top: 6px; border-top: 1px solid #EFEBE5; }}
.foot {{ font-size: 9.5px; color: {GREY}; line-height: 1.35; padding: 0 6px; }}
"""


def page():
    names = ["Shreyaans Nahata", "Pratyasha Panigrahi", "Aarav Jagatramka", "Rasmi Bhukta", "Kanav Kukar",
             "Chittash K"]
    split = (f'<div class="split" style="margin-top:4px">'
             f'<div style="flex:3.29;background:{NAVY};color:#fff">Onion ₹3.3 cr</div>'
             f'<div style="flex:2.41;background:{POTATO};color:{INK}">Potato ₹2.4 cr</div>'
             f'<div style="flex:1.71;background:{ORANGE};color:#fff">Tomato ₹1.7 cr</div></div>')
    legend = "".join(f'<span style="background:{CAL_COL[k][0]}{";outline:1px solid #DDD5CB" if k == "BUY SPOT" else ""}"></span>{v}'
                     for k, v in (("BUY + STORE", "cheap: buy extra and store"),
                                  ("LOCK CONTRACT", "cheap but perishable: fix the price"),
                                  ("BUY SPOT", "normal: buy as needed"), ("USE STOCK", "dear: use stored stock"),
                                  ("SUBSTITUTE", "dear: change recipes")))
    plan = [
        (RED, "BUDGET", "Add ₹123 per kitchen a day to client prices", "Picture 1 · CFO"),
        (TEAL, "CONTRACTS", "Fix the price on 30–40% of potato and tomato", "Picture 2 · Procurement"),
        (GREEN, "TIMING", "Store when cheap; lock tomato before July", "Picture 3 · Procurement"),
        (AMBER, "SIGNALS", "Act at AMBER, not RED: contracts, stock, recipes", "Picture 4 · Site managers"),
        (NAVY, "SOURCING", "Onion, tomato from Madhya Pradesh, on landed cost", "Picture 5 · Procurement"),
    ]
    tiles = "".join(f'<div class="tile" style="border-top-color:{c}"><div class="k" style="color:{c if c != AMBER else AMBER_TXT}">'
                    f'{k}</div><div class="a">{escape(a)}</div><div class="f">{escape(f)}</div></div>'
                    for c, k, a, f in plan)
    return f"""
<section class="page">
<div class="side">
  <div class="brand">Aamdani<br>Atthanni</div>
  <div class="tag">TOP price risk</div>
  <div class="desc">Managing onion, potato and tomato price shocks for a contract caterer</div>
  <div class="rule"></div>
  <div><span class="group">Group C33</span></div>
  <div class="div">Division C · PGDM 2026–28</div>
  <div class="names">{''.join(f'<div>{n}</div>' for n in names)}</div>
  <div class="course">Data Visualization for Decision Making</div>
</div>
<div class="main">
  <div class="hdr"><h1>Aamdani Atthanni, Kharcha Rupaiya</h1>
    <div class="sub">Earning half a rupee,<br>spending a whole one</div></div>

  <div class="card take">
    <div style="flex:1">
      <div class="lab">Key takeaway</div>
      <div style="font-size:15.5px;font-weight:700;line-height:1.3;margin-top:3px">Price shocks cost a 150-kitchen
      caterer ₹7.4 cr extra in 2018–25. The risk is sudden spikes, not inflation, and a buying plan agreed in
      advance protects the margin.</div>
    </div>
    <div class="chip"><div class="n" style="color:{RED}">₹7.4 cr</div><div class="l">extra cost of shocks</div></div>
    <div class="chip"><div class="n" style="color:{RED}">28%</div><div class="l">of veg spend in 2024 (worst year)</div></div>
    <div class="chip"><div class="n" style="color:{AMBER_TXT}">₹123</div><div class="l">buffer per kitchen a day</div></div>
  </div>

  <div class="row">
    <div class="card ctx" style="flex:1">
      <div class="lab">The problem</div>
      <div class="line">Per-plate fees are fixed for a year</div>
      <div class="line">TOP vegetables go into every meal</div>
      <div class="line">Their prices can double in weeks</div>
    </div>
    <div class="card" style="flex:.72">
      <div class="lab">Who decides</div>
      <div style="font-size:17px;font-weight:700;margin-top:5px">Head of Procurement</div>
      <div style="font-size:12px;line-height:1.35;margin-top:4px">with the CFO (client prices) and site managers
      (menus)</div>
    </div>
    <div class="card" style="flex:1.38">
      <div class="lab">Five questions</div>
      <div class="qs">
        <div><b>Q1</b>When to buy, store, contract?</div><div><b>Q4</b>How big is the risk?</div>
        <div><b>Q2</b>Where to buy, after freight?</div><div><b>Q5</b>Rising after inflation?</div>
        <div><b>Q3</b>Can we see a shock coming?</div>
      </div>
    </div>
  </div>

  <div class="row">
    <div class="card" style="flex:1.12">
      <div class="lab">1 · How big is the risk <span class="q">(Q4)</span></div>
      <div class="ttl">Shocks cost ₹7.4 cr; two bad years did most of it</div>
      <div class="small" style="margin-top:2px">Extra cost of shocks for 150 kitchens, ₹ cr</div>
      {cost_by_year()}
      {split}
      <div class="sw"><b>So what:</b> 2020 and 2024 alone cost ₹4.2 cr. Price a buffer in every year.</div>
    </div>
    <div class="card" style="flex:1">
      <div class="lab">2 · Is it rising <span class="q">(Q5)</span></div>
      <div class="ttl">Not inflation: the swings are the risk</div>
      <div style="display:flex;gap:10px;margin-top:6px">
        <div style="width:122px;flex:none">
          <div class="small">Real price change, 2022–24 vs 2015–17</div>
          <div class="mini"><div class="n" style="color:{GREEN};background:#E7F4EC">-5%</div><div class="l">Onion</div></div>
          <div class="mini"><div class="n" style="color:{INK};background:#F1EEE9">+1%</div><div class="l">Tomato</div></div>
          <div class="mini"><div class="n" style="color:{RED};background:#FBE7E8">+33%</div><div class="l">Potato</div></div>
        </div>
        <div style="flex:1;border-left:1px solid #EFEBE5;padding-left:8px">
          <div class="small">Price swings in a year</div>
          {slope_volatility()}
        </div>
      </div>
      <div class="sw"><b>So what:</b> swings did not shrink, so plan for them.</div>
    </div>
  </div>

  <div class="card">
    <div class="lab">3 · When to buy <span class="q">(Q1)</span></div>
    <div class="ttl">Every vegetable has a cheap season and a dear one: plan the year around them</div>
    <div class="legend">{legend}</div>
    {calendar()}
    <div class="sw"><b>So what:</b> buying onion in Apr and storing it to Oct paid off in 9 of 11 years. Tomato
    cannot be stored, so lock its price before July.</div>
  </div>

  <div class="row">
    <div class="card" style="flex:1.5">
      <div class="lab">4 · Can we see it coming <span class="q">(Q3)</span></div>
      <div class="ttl">AMBER warns weeks ahead, but only a response agreed in advance can use it</div>
      <div style="display:flex;gap:10px;margin-top:6px">
        <div style="width:206px;flex:none">
          <div class="small" style="margin-bottom:5px">AMBER alerts followed by a shock within 8 weeks, and the lead time</div>
          {amber_bars()}
        </div>
        <div style="flex:1;border-left:1px solid #EFEBE5;padding-left:8px">
          <div style="font-size:12px;font-weight:700">Tomato, July 2023: one week from AMBER to RED</div>
          {tomato_2023(W=244, H=142)}
          <div class="key"><span style="background:{AMBER}"></span>26 Jun AMBER
          <span style="background:{RED}"></span>3 Jul RED <span class="ln"></span>normal +50%</div>
        </div>
      </div>
      <div class="sw"><b>So what:</b> a week is too short to negotiate. Agree the response before the season.</div>
    </div>
    <div class="card" style="flex:1">
      <div class="lab">5 · Where to buy <span class="q">(Q2)</span></div>
      <div class="ttl">Producing states sell up to 45% below the national price</div>
      <div class="small" style="margin:2px 0 4px">Onion price vs national average, 2015–25</div>
      {state_bars()}
      <div class="sw"><b>So what:</b> buy on landed cost. For a West Bengal kitchen: <b>onion</b> from Madhya
      Pradesh (22% below local, after freight), <b>potato</b> local, <b>tomato</b> from Madhya Pradesh.</div>
    </div>
  </div>

  <div class="card">
    <div class="lab">The plan: five rules, one per picture</div>
    <div class="plan">{tiles}</div>
  </div>

  <div class="card">
    <div class="lab">How the numbers were built <span style="font-weight:400;letter-spacing:0;text-transform:none">· every figure above comes from the Power BI report, C_G33_AamdaniAtthanni_PBIX.pbix</span></div>
    <div class="bgrid">
      <div class="bcol">
        <div class="bh">1 · Sources</div>
        <div class="ms"><b>Prices, arrivals:</b> Agmarknet (DMI) via CEDA, Ashoka University; daily, Jan 2015 to
        Oct 2025, All-India and 31 states; <b>282,579</b> records; matches agmarknet.gov.in (r 0.82–0.94)</div>
        <div class="ms"><b>CPI:</b> World Bank API, FP.CPI.TOTL (India, annual), rebased 2015 = 100</div>
        <div class="ms"><b>Events:</b> Bloomberg, PIB, USDA FAS, NBC, Business Today</div>
      </div>
      <div class="bcol">
        <div class="bh">2 · Cleaning (Python)</div>
        <div class="cl"><b>194</b><span>price outliers blanked (over 3x or under 1/3 of 15-day median)</span></div>
        <div class="cl"><b>1,007</b><span>modal prices clipped to the day's min–max</span></div>
        <div class="cl"><b>130</b><span>arrival outliers blanked (over 10x median)</span></div>
        <div class="cl"><b>346</b><span>broken arrivals blanked and flagged</span></div>
        <div class="ms"><b>1,331</b> rows fixed; gaps never filled, no rows dropped</div>
      </div>
      <div class="bcol">
        <div class="bh">3 · Model (Power BI)</div>
        <div class="ms"><b>Star schema:</b> 3 fact tables (national, state, weekly) and 4 dimensions</div>
        <div class="ms"><b>Key dimensions:</b> date and season, vegetable, state, week</div>
        <div class="ms"><b>Built:</b> days rolled up to weeks; shock runs as DAX columns; CPI matched by year</div>
      </div>
      <div class="bcol">
        <div class="bh">4 · Key measures</div>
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
    <div class="limrow"><b>Assumptions and limits:</b> 150 kitchens and their volumes are illustrative · mandi price
    stands in for purchase price · freight and storage costs are assumed · CPI is national and all-items, not food ·
    small samples: a pattern, not a forecast</div>
  </div>

</div>
</section>"""


def main():
    html = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<title>Aamdani Atthanni · Group C33 · Infographic</title><style>{CSS}</style></head>'
            f'<body>{page()}</body></html>')
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    url = "file:///" + OUT_HTML.replace("\\", "/")
    common = [EDGE, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars"]
    subprocess.run(common + ["--no-pdf-header-footer", f"--print-to-pdf={OUT_PDF}", url], check=True,
                   capture_output=True)
    subprocess.run(common + ["--window-size=1024,1536", f"--screenshot={OUT_PNG}", url], check=True,
                   capture_output=True)
    print("wrote", OUT_HTML, OUT_PDF, OUT_PNG, sep="\n")


if __name__ == "__main__":
    main()
