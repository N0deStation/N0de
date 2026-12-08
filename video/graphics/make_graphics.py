"""Build the PDR video graphics as HTML and render each to a 1920x1080 PNG with headless Chrome or Edge.

Run:  python video/graphics/make_graphics.py
Edit the text in CARDS below and rerun to regenerate. Full screen cards have a solid background.
Overlays (lower thirds, captions, panels) have a transparent background so they sit on top of footage.
"""
import datetime as dt
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "src"
OUT = HERE

BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

LOGO = """<svg viewBox="0 0 64 64" class="logo" aria-hidden="true">
<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#3b82f6"/></linearGradient></defs>
<path d="M32 3 57 17.5v29L32 61 7 46.5v-29z" fill="none" stroke="url(#lg)" stroke-width="4" stroke-linejoin="round"/>
<rect x="22" y="26" width="18" height="12" rx="2" fill="none" stroke="url(#lg)" stroke-width="3"/>
<rect x="40" y="29" width="3" height="6" rx="1" fill="url(#lg)"/>
<rect x="25" y="29" width="7" height="6" rx="1" fill="url(#lg)"/>
</svg>"""

BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300..800&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 1920px; height: 1080px; overflow: hidden; }
body { font-family: 'Outfit', 'Segoe UI', sans-serif; color: #f1f5f9; background: transparent; }
.solid { background:
    radial-gradient(900px 600px at 15% 20%, rgba(34,211,238,.16), transparent 70%),
    radial-gradient(1000px 700px at 90% 90%, rgba(59,130,246,.20), transparent 70%),
    #060a14; }
.solid::before { content: ""; position: absolute; inset: 0;
    background-image: linear-gradient(rgba(148,163,184,.06) 1px, transparent 1px),
                      linear-gradient(90deg, rgba(148,163,184,.06) 1px, transparent 1px);
    background-size: 64px 64px; }
.frame { position: relative; width: 1920px; height: 1080px; }
.grad { background: linear-gradient(90deg, #22d3ee, #3b82f6); -webkit-background-clip: text; background-clip: text; color: transparent; }
.muted { color: #94a3b8; }
.eyebrow { font-size: 26px; letter-spacing: .32em; text-transform: uppercase; font-weight: 600; color: #67e8f9; }
.panel { background: rgba(6,10,20,.82); border: 1px solid rgba(103,232,249,.28); border-radius: 28px;
    box-shadow: 0 30px 80px rgba(0,0,0,.45); backdrop-filter: blur(6px); }
.bar-accent { width: 120px; height: 6px; border-radius: 3px; background: linear-gradient(90deg, #22d3ee, #3b82f6); }
"""


def page(body, css="", solid=False):
    cls = "frame solid" if solid else "frame"
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}{css}</style></head>
<body><div class="{cls}">{body}</div></body></html>"""


# ---------- full screen cards ----------

def title_card():
    css = """
    .center { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 36px; }
    .logo { width: 260px; height: 260px; filter: drop-shadow(0 0 40px rgba(34,211,238,.45)); }
    h1 { font-size: 180px; font-weight: 700; letter-spacing: -.02em; line-height: 1; }
    .tag { font-size: 44px; font-weight: 300; }
    """
    body = f"""<div class="center">{LOGO}<h1 class="grad">NodeStations</h1>
    <div class="tag muted">Battery swap stations that keep drones flying</div></div>"""
    return page(body, css, solid=True)


def roster_card():
    css = """
    .wrap { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; }
    .head { display: flex; align-items: center; gap: 28px; margin-bottom: 70px; }
    .logo { width: 110px; height: 110px; }
    h1 { font-size: 104px; font-weight: 700; }
    .names { display: grid; grid-template-columns: repeat(4, 360px); gap: 28px; margin-bottom: 70px; }
    .name { text-align: center; padding: 40px 0; border-radius: 24px; background: rgba(15,23,42,.7);
            border: 1px solid rgba(103,232,249,.25); font-size: 46px; font-weight: 600; }
    .meta { font-size: 38px; text-align: center; line-height: 1.6; }
    .meta b { color: #f1f5f9; font-weight: 600; }
    """
    names = "".join(f'<div class="name">{n}</div>' for n in ["Andy Lian", "Orion Wang", "Jeffrey Ober", "Billy Ye"])
    body = f"""<div class="wrap"><div class="head">{LOGO}<h1 class="grad">NodeStations</h1></div>
    <div class="eyebrow" style="margin-bottom:34px">Team</div>
    <div class="names">{names}</div>
    <div class="meta muted">Advisor <b>Dr. Ying Wang</b><br>CPE 423 Senior Design, Stevens Institute of Technology<br>Fall 2026 to Spring 2027</div></div>"""
    return page(body, css, solid=True)


def section_card(num, title, sub):
    css = """
    .wrap { position: absolute; left: 200px; top: 0; bottom: 0; display: flex; flex-direction: column; justify-content: center; }
    .num { font-size: 220px; font-weight: 800; line-height: .9; }
    h1 { font-size: 150px; font-weight: 700; line-height: 1.05; margin: 20px 0 34px; }
    .sub { font-size: 46px; font-weight: 300; margin-top: 34px; }
    .corner { position: absolute; right: 120px; bottom: 90px; display: flex; align-items: center; gap: 18px; font-size: 34px; font-weight: 600; }
    .corner .logo { width: 56px; height: 56px; }
    """
    body = f"""<div class="wrap"><div class="num grad">{num}</div><h1>{title}</h1>
    <div class="bar-accent"></div><div class="sub muted">{sub}</div></div>
    <div class="corner muted">{LOGO}NodeStations</div>"""
    return page(body, css, solid=True)


def end_card():
    css = """
    .center { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 30px; }
    .logo { width: 180px; height: 180px; filter: drop-shadow(0 0 36px rgba(34,211,238,.45)); }
    h1 { font-size: 140px; font-weight: 700; line-height: 1; }
    .tag { font-size: 52px; font-weight: 300; }
    .credits { position: absolute; bottom: 70px; left: 0; right: 0; text-align: center; font-size: 26px; line-height: 1.6; }
    """
    body = f"""<div class="center">{LOGO}<h1 class="grad">NodeStations</h1>
    <div class="tag">Every station extends the reach.</div></div>
    <div class="credits muted">Andy Lian, Orion Wang, Jeffrey Ober, Billy Ye. Advisor Dr. Ying Wang. Stevens Institute of Technology<br>
    Footage courtesy of DVIDS, Pexels, and Pixabay. Appearance of U.S. military imagery does not imply endorsement.</div>"""
    return page(body, css, solid=True)


# ---------- transparent overlays ----------

def lower_third(label, text):
    css = """
    .lt { position: absolute; left: 110px; bottom: 120px; padding: 30px 46px 34px; display: flex; flex-direction: column; gap: 10px; }
    .lt .eyebrow { font-size: 24px; }
    .lt .text { font-size: 58px; font-weight: 600; }
    """
    body = f"""<div class="lt panel"><div class="eyebrow">{label}</div><div class="text">{text}</div></div>"""
    return page(body, css)


def caption(lines):
    css = """
    .cap { position: absolute; left: 50%; transform: translateX(-50%); bottom: 110px; padding: 26px 56px;
           text-align: center; white-space: nowrap; border-radius: 22px; background: rgba(0,0,0,.72); }
    .cap div { font-size: 54px; font-weight: 500; line-height: 1.3; }
    .cap div + div { font-size: 44px; font-weight: 300; color: #cbd5e1; }
    """
    inner = "".join(f"<div>{l}</div>" for l in lines)
    return page(f'<div class="cap">{inner}</div>', css)


def design_panel():
    parts = [
        ("Landing pad", "At least 180 x 180 mm"),
        ("Raspberry Pi 4 + camera", "Tracks where the drone lands"),
        ("STM32 board", "Real time motor control and sensors"),
        ("Servo robotic arm", "Open source design, swaps the battery"),
        ("Pressure sensor", "Confirms the arm is holding the pack"),
        ("24 V supply", "Every part on its own fuse"),
        ("NEMA 4X steel enclosure", "Sealed against water and dust"),
        ("Breaker + current sensor", "Cuts power on any fault"),
    ]
    targets = [("&lt; 3 min", "turnaround"), ("95%", "seating, 20+ swaps"), ("1 s", "emergency stop")]
    css = """
    .side { position: absolute; right: 60px; top: 50px; bottom: 50px; width: 700px; padding: 36px 44px 30px; display: flex; flex-direction: column; }
    h2 { font-size: 42px; font-weight: 700; margin: 4px 0 14px; }
    .row { display: flex; gap: 20px; padding: 8px 0; border-top: 1px solid rgba(148,163,184,.16); }
    .dot { width: 14px; height: 14px; border-radius: 50%; margin-top: 12px; flex: none; background: linear-gradient(135deg, #22d3ee, #3b82f6); }
    .row b { display: block; font-size: 28px; font-weight: 600; line-height: 1.2; }
    .row span { font-size: 21px; color: #94a3b8; }
    .targets { margin-top: 18px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
    .t { text-align: center; padding: 16px 6px; border-radius: 18px; background: rgba(34,211,238,.08); border: 1px solid rgba(103,232,249,.3); }
    .t b { display: block; font-size: 40px; font-weight: 700; }
    .t span { font-size: 20px; color: #94a3b8; }
    .note { margin-top: 10px; font-size: 19px; color: #64748b; text-align: center; }
    """
    rows = "".join(f'<div class="row"><div class="dot"></div><div><b>{a}</b><span>{b}</span></div></div>' for a, b in parts)
    tiles = "".join(f'<div class="t"><b class="grad">{a}</b><span>{b}</span></div>' for a, b in targets)
    body = f"""<div class="side panel"><div class="eyebrow">Detailed Design</div><h2>Inside the station</h2>
    {rows}<div class="targets">{tiles}</div><div class="note">Targets to measure on the prototype</div></div>"""
    return page(body, css)


def schedule_panel():
    D = dt.date
    start, end = D(2026, 9, 1), D(2027, 5, 31)
    today = D(2026, 12, 9)
    rows = [
        ("Requirements and feasibility", D(2026, 9, 3), D(2026, 10, 29), 1.0),
        ("Architecture and subsystem design", D(2026, 10, 3), D(2026, 12, 15), 0.6),
        ("Design review and funding search", D(2026, 10, 1), D(2026, 12, 20), 0.5),
        ("Firmware and manual flight tests", D(2026, 10, 27), D(2026, 11, 17), 0.25),
        ("Hardware ordering and assembly", D(2026, 10, 17), D(2027, 2, 26), 0.05),
        ("Sensor, bench, and software integration", D(2026, 12, 1), D(2027, 3, 15), 0),
        ("Controlled environment tests", D(2026, 12, 1), D(2027, 3, 29), 0),
        ("Field tests", D(2026, 12, 1), D(2027, 4, 17), 0),
        ("Edge case tests and refinement", D(2026, 12, 1), D(2027, 5, 7), 0),
    ]
    W = 1080  # chart width in px
    span = (end - start).days

    def x(d):
        return round((d - start).days / span * W)

    months = []
    m = start
    while m <= end:
        nxt = D(m.year + (m.month == 12), m.month % 12 + 1, 1)
        months.append((m.strftime("%b"), x(m), x(min(nxt, end + dt.timedelta(days=1))) - x(m)))
        m = nxt
    css = f"""
    .box {{ position: absolute; left: 70px; right: 70px; bottom: 60px; padding: 36px 48px 64px; }}
    .top {{ display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 22px; }}
    h2 {{ font-size: 44px; font-weight: 700; }}
    .legend {{ display: flex; gap: 28px; font-size: 22px; color: #94a3b8; align-items: center; }}
    .sw {{ display: inline-block; width: 26px; height: 14px; border-radius: 4px; vertical-align: middle; margin-right: 8px; }}
    .grid {{ display: grid; grid-template-columns: 600px {W}px; align-items: center; }}
    .lab {{ font-size: 25px; height: 46px; line-height: 46px; white-space: nowrap; }}
    .track {{ position: relative; height: 46px; }}
    .bar {{ position: absolute; top: 11px; height: 24px; border-radius: 12px; background: rgba(59,130,246,.28); border: 1px solid rgba(96,165,250,.55); overflow: hidden; }}
    .fill {{ position: absolute; inset: 0 auto 0 0; background: linear-gradient(90deg, #22d3ee, #3b82f6); }}
    .months {{ position: relative; height: 36px; }}
    .mo {{ position: absolute; top: 0; font-size: 22px; color: #94a3b8; text-align: center; border-left: 1px solid rgba(148,163,184,.25); }}
    .chart {{ position: relative; }}
    .vline {{ position: absolute; top: 36px; bottom: 0; width: 1px; background: rgba(148,163,184,.14); }}
    .today {{ position: absolute; top: 30px; bottom: -6px; width: 3px; background: #fbbf24; border-radius: 2px; }}
    .today span {{ position: absolute; bottom: -34px; left: 50%; transform: translateX(-50%); font-size: 20px; color: #fbbf24; white-space: nowrap; font-weight: 600; }}
    .ms {{ position: absolute; width: 26px; height: 26px; transform: translate(-50%, 0) rotate(45deg); background: #fbbf24; }}
    .msl {{ font-size: 24px; color: #fbbf24; font-weight: 600; padding-left: 24px; white-space: nowrap; }}
    """
    mo_html = "".join(f'<div class="mo" style="left:{l}px;width:{w}px">{n}</div>' for n, l, w in months)
    vlines = "".join(f'<div class="vline" style="left:{l}px"></div>' for _, l, _w in months)
    labels, tracks = [], []
    for name, s, e, p in rows:
        labels.append(f'<div class="lab">{name}</div>')
        tracks.append(f'<div class="track"><div class="bar" style="left:{x(s)}px;width:{x(e) - x(s)}px">'
                      f'<div class="fill" style="width:{p * 100:.0f}%"></div></div></div>')
    deliver = D(2027, 5, 7)
    body = f"""<div class="box panel">
      <div class="top"><div><div class="eyebrow">Schedule</div><h2>Prototype schedule, September 2026 to May 2027</h2></div>
        <div class="legend"><span><i class="sw" style="background:linear-gradient(90deg,#22d3ee,#3b82f6)"></i>Done</span>
        <span><i class="sw" style="background:rgba(59,130,246,.28);border:1px solid rgba(96,165,250,.55)"></i>Planned</span>
        <span><i class="sw" style="background:#fbbf24;width:14px"></i>Today and delivery</span></div></div>
      <div class="grid">
        <div><div style="height:36px"></div>{''.join(labels)}<div class="lab msl" style="padding-left:0">Proof of concept delivery, May 7</div></div>
        <div class="chart"><div class="months">{mo_html}</div>{vlines}
          <div class="today" style="left:{x(today)}px"><span>Today, PDR</span></div>
          {''.join(tracks)}
          <div class="track"><div class="ms" style="left:{x(deliver)}px;top:10px"></div></div></div>
      </div></div>"""
    return page(body, css)


def cost_panel():
    rows = [
        ("Power and safety", "24 V supply, breaker, fuses, wiring, enclosure", 487.89),
        ("Control and sensing", "Raspberry Pi 4, STM32, camera, current and pressure sensors", 213.77),
        ("Robotic arm", "Servos, cables, Bluetooth, Arduino, school filament", 78.06),
    ]
    css = """
    .box { position: absolute; right: 70px; top: 70px; width: 980px; padding: 44px 52px 46px; }
    h2 { font-size: 46px; font-weight: 700; margin: 8px 0 24px; }
    .r { display: flex; justify-content: space-between; align-items: center; padding: 16px 0; border-top: 1px solid rgba(148,163,184,.16); gap: 30px; }
    .r b { font-size: 32px; font-weight: 600; display: block; }
    .r span { font-size: 22px; color: #94a3b8; }
    .amt { font-size: 36px; font-weight: 600; font-variant-numeric: tabular-nums; white-space: nowrap; }
    .sub b, .sub .amt { font-size: 36px; font-weight: 700; }
    .sub { border-top: 2px solid rgba(103,232,249,.5); }
    .tot .amt { font-size: 54px; font-weight: 800; }
    .tot b { font-size: 38px; }
    .cmp { margin-top: 22px; padding: 22px 28px; border-radius: 18px; background: rgba(251,191,36,.08); border: 1px solid rgba(251,191,36,.4);
           display: flex; justify-content: space-between; align-items: center; }
    .cmp b { font-size: 28px; font-weight: 600; }
    .cmp span { font-size: 20px; color: #94a3b8; display: block; }
    .cmp .amt { color: #fbbf24; }
    """
    body_rows = "".join(f'<div class="r"><div><b>{a}</b><span>{b}</span></div><div class="amt">${c:,.2f}</div></div>' for a, b, c in rows)
    body = f"""<div class="box panel"><div class="eyebrow">Cost</div><h2>Prototype bill of materials</h2>
    {body_rows}
    <div class="r sub"><div><b>Station subtotal</b></div><div class="amt grad">$779.72</div></div>
    <div class="r"><div><b>Two DJI Tello test drones</b><span>With batteries and charger</span></div><div class="amt">$223.70</div></div>
    <div class="r tot"><div><b>Total with tax</b><span>$1,003.42 before tax</span></div><div class="amt grad">$1,069.90</div></div>
    <div class="cmp"><div><b>DJI Dock 4 with drone, for comparison</b><span>Sold only as a package (KrASIA, Oct. 2026)</span></div><div class="amt">~$25,100</div></div>
    </div>"""
    return page(body, css)


CARDS = {
    "01-title": title_card(),
    "02-roster": roster_card(),
    "03-section-scope": section_card("01", "Project Scope", "What we are building this year"),
    "04-section-design": section_card("02", "Detailed Design", "How the station lands, swaps, and stays safe"),
    "05-section-schedule": section_card("03", "Schedule", "September 2026 to May 2027"),
    "06-section-cost": section_card("04", "Cost", "Prototype bill of materials"),
    "07-end-card": end_card(),
    "overlay-skit-1-offshore": caption(["Aircraft carrier, 400 miles offshore"]),
    "overlay-skit-2-no-donor": caption(["Kidney transplant needed.", "No matching donor aboard."]),
    "overlay-skit-3-hospital": caption(["Shore hospital. Donor kidney ready."]),
    "overlay-skit-4-grounded": caption(["Helicopter grounded.", "Next flight in 6 hours."]),
    "overlay-scope-vision": lower_third("Vision", "A chain of stations at sea"),
    "overlay-scope-this-year": lower_third("This year", "One station on land, proof of concept"),
    "overlay-design-panel": design_panel(),
    "overlay-schedule-timeline": schedule_panel(),
    "overlay-cost-table": cost_panel(),
}


def find_browser():
    for b in BROWSERS:
        if pathlib.Path(b).exists():
            return b
    sys.exit("Chrome or Edge not found. Open the HTML files in video/graphics/src and screenshot them instead.")


def main():
    SRC.mkdir(exist_ok=True)
    browser = find_browser()
    only = set(sys.argv[1:])
    for name, html in CARDS.items():
        if only and name not in only:
            continue
        src = SRC / f"{name}.html"
        src.write_text(html, encoding="utf-8")
        png = OUT / f"{name}.png"
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--window-size=1920,1080", "--default-background-color=00000000",
                        "--virtual-time-budget=5000", f"--screenshot={png}", src.as_uri()],
                       check=True, capture_output=True)
        print("rendered", png.name)


if __name__ == "__main__":
    main()
