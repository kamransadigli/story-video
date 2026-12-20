"""JURY #14 The Dumpster (real case, California 2026): scenes + story.
Made-up cartoon characters that don't look like the real people. No real names, no company name or logo.
The video never says who is lying: the bill is shown as the company's claim and the payment as her claim."""
import json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
# same face/eye/mouth/bust helpers as Jury #4 (The $0 Tip)
src = (HERE.parent / "jury-04-tip/make_scenes.py").read_text()
exec(src[src.index("def face("):src.index("# her: 25")])
exec(src[src.index("def bust("):src.index("JACKET =")])
MOUTH["firm"] = '<path d="M180 210 L220 206" stroke="#8a3a3a" stroke-width="6" stroke-linecap="round"/>'

# her: 40s, brown skin, curly shoulder-length dark hair, coral cardigan
W_SK, W_SKD = "#b07850", "#946040"
W_B = '<path d="M100 150 C70 60 150 24 204 26 C266 28 334 64 304 150 C330 200 320 260 290 290 L110 290 C80 260 72 200 100 150 Z" fill="#3a2418" stroke="#15141f" stroke-width="5"/>'
W_F = ('<path d="M118 136 C108 60 164 38 206 40 C254 42 294 66 284 136 C276 102 250 86 222 88 C200 100 170 102 150 96 C134 106 122 118 118 136 Z" fill="#3a2418" stroke="#15141f" stroke-width="4"/>'
       + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="#3a2418" stroke="#15141f" stroke-width="3"/>' for x, y in ((120, 110), (140, 70), (176, 48), (222, 46), (262, 66), (284, 106))))
def woman(mood, mouth, look=(0, 0)): return face(W_SK, W_SKD, W_B, W_F, eyes("#2a1a10", mood, "#2a1810", look), MOUTH[mouth],
                                               '<circle cx="121" cy="180" r="7" fill="#ffd640" stroke="#15141f" stroke-width="2"/><circle cx="279" cy="180" r="7" fill="#ffd640" stroke="#15141f" stroke-width="2"/>')
CORAL, CORAL_D = "#f07a5a", "#d05e40"
CARDI = '<path d="M160 246 L200 330 L240 246 Z" fill="#fff4dc" stroke="#15141f" stroke-width="3"/><path d="M200 330 L200 900" stroke="#15141f" stroke-width="4"/>'
# driver: 30s, light skin, red-brown beard, plain gray cap, orange work vest
D_CAP = ('<path d="M116 120 C116 50 160 30 204 30 C250 30 286 52 286 120 Z" fill="#7a7e88" stroke="#15141f" stroke-width="5"/>'
         '<path d="M110 120 L300 120 C300 134 280 142 250 140 L110 132 Z" fill="#62666e" stroke="#15141f" stroke-width="4"/>')
D_BEARD = '<path d="M128 168 C130 252 270 252 272 168 C262 204 238 218 200 218 C162 218 138 204 128 168 Z" fill="#a85a30" stroke="#15141f" stroke-width="3"/>'
def driver(mood, mouth, look=(0, 0)): return face("#f0c4a0", "#d8a882", "", D_CAP, eyes("#3a5a3a", mood, "#8a4a24", look), MOUTH[mouth], D_BEARD)
VEST = '<path d="M90 280 L160 250 L200 330 L240 250 L310 280 L320 900 L80 900 Z" fill="#ff8a1a" stroke="#15141f" stroke-width="5"/><path d="M96 420 L304 420 M92 470 L308 470" stroke="#e8eef4" stroke-width="16"/>'
syms = (bust("wShock", woman("shocked", "open"), CORAL, CARDI) + bust("wFirm", woman("annoyed", "firm"), CORAL, CARDI)
        + bust("drvCalm", driver("bored", "flat", (-6, 0)), "#5a6a7a", VEST))

def box(x, y, w, h, r=0, c="#c89a5a"):
    return (f'<g transform="rotate({r} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x} {y + 14} L{x + w} {y + 14} M{x + w / 2} {y} L{x + w / 2} {y + h * 0.45}" stroke="#a87a40" stroke-width="5"/></g>')
def plank(x, y, w, r, c="#d8a060"): return f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="4" fill="{c}" stroke="{INK}" stroke-width="4" transform="rotate({r} {x} {y})"/>'
MATTRESS = lambda x, y, r: (f'<g transform="rotate({r} {x + 160} {y + 45})"><rect x="{x}" y="{y}" width="320" height="90" rx="22" fill="#e8eef8" stroke="{INK}" stroke-width="5"/>'
                            + "".join(f'<path d="M{x + 30 + i * 52} {y + 8} L{x + 30 + i * 52} {y + 82}" stroke="#8ab0e0" stroke-width="8"/>' for i in range(6)) + '</g>')
CHAIR = lambda x, y, r: (f'<g transform="rotate({r} {x + 60} {y + 80})"><rect x="{x}" y="{y}" width="120" height="70" rx="14" fill="#6a9a4a" stroke="{INK}" stroke-width="5"/>'
                         f'<rect x="{x}" y="{y + 64}" width="140" height="44" rx="12" fill="#5a8a3a" stroke="{INK}" stroke-width="5"/>'
                         f'<path d="M{x + 10} {y + 108} L{x + 4} {y + 160} M{x + 130} {y + 108} L{x + 136} {y + 160}" stroke="#5a3a24" stroke-width="10" stroke-linecap="round"/></g>')
TIRE = lambda x, y: f'<circle cx="{x}" cy="{y}" r="54" fill="#2a2a32" stroke="{INK}" stroke-width="5"/><circle cx="{x}" cy="{y}" r="22" fill="#e2d6c4" stroke="{INK}" stroke-width="4"/>'
BAG = lambda x, y: f'<path d="M{x} {y} C{x - 30} {y - 80} {x + 130} {y - 80} {x + 100} {y} Z" fill="#2a2a36" stroke="{INK}" stroke-width="4"/><path d="M{x + 40} {y - 64} L{x + 50} {y - 86} L{x + 62} {y - 64}" fill="#2a2a36" stroke="{INK}" stroke-width="4"/>'
def pile(dx=0, dy=0, s=1.0):
    return (f'<g transform="translate({dx} {dy}) scale({s})">'
            '<path d="M60 1330 C120 1150 260 1060 400 1040 C520 1030 620 1100 680 1180 C720 1240 740 1300 750 1330 Z" fill="#9a8a72" stroke="#15141f" stroke-width="6"/>'
            + box(110, 1190, 150, 120, -8) + TIRE(300, 1270) + plank(380, 1120, 260, -18) + box(470, 1180, 130, 110, 10, "#d8b070")
            + MATTRESS(150, 1080, -14) + CHAIR(420, 1010, 18) + BAG(600, 1290) + box(250, 1000, 110, 90, 14) + plank(160, 1250, 200, 12, "#b87a48")
            + BAG(90, 1320) + box(330, 1290, 120, 70, -4, "#e0c088") + '</g>')
HOUSE = f'''<symbol id="house" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#bfe6ff"/>
    <circle cx="960" cy="520" r="70" fill="#ffe680"/>
    <ellipse cx="760" cy="760" rx="170" ry="150" fill="#7ac070" stroke="#4a8a4a" stroke-width="6"/><rect x="742" y="840" width="36" height="200" fill="#8a5a3a"/>
    <path d="M-20 640 L250 470 L520 640 Z" fill="#c8584a" stroke="{INK}" stroke-width="7"/>
    <rect x="0" y="630" width="500" height="520" fill="#fff0c8" stroke="{INK}" stroke-width="7"/>
    <rect x="370" y="700" width="100" height="110" fill="#cfeeff" stroke="{INK}" stroke-width="5"/><path d="M420 700 L420 810 M370 755 L470 755" stroke="{INK}" stroke-width="4"/>
    <rect x="30" y="690" width="300" height="460" fill="#8a5a3a" stroke="{INK}" stroke-width="6"/>
    <rect x="44" y="704" width="272" height="446" fill="#f6dcb0"/>
    <rect x="500" y="1000" width="580" height="160" fill="#7ac070"/>
    <rect x="0" y="1150" width="1080" height="770" fill="#d8d2c8"/><path d="M0 1150 L1080 1150" stroke="#b8b0a4" stroke-width="8"/>
    <g stroke="#c4bcb0" stroke-width="5">{"".join(f'<path d="M{x} 1160 L{x - 120} 1920"/>' for x in range(160, 1300, 300))}</g>
    <ellipse cx="540" cy="900" rx="700" ry="600" fill="#fff8d8" opacity="0.3" filter="url(#blur)"/>
  </symbol>'''
STAMP = lambda x, y, s=1.0, r=-14: (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><rect x="-200" y="-74" width="400" height="148" rx="16" fill="none" stroke="#d22832" stroke-width="14"/>'
                                     '<text x="0" y="46" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="124" fill="#d22832">UNPAID</text></g>')
INVOICE = lambda x, y, r=-4: (f'<g transform="rotate({r} {x + 230} {y + 330})"><rect x="{x}" y="{y}" width="460" height="660" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
                              f'<text x="{x + 40}" y="{y + 84}" font-family="Oswald" font-weight="700" font-size="64" fill="#14141a">INVOICE</text>'
                              f'<path d="M{x + 40} {y + 112} L{x + 420} {y + 112}" stroke="#cfd2da" stroke-width="4"/>'
                              f'<text x="{x + 40}" y="{y + 170}" font-family="Inter" font-weight="700" font-size="32" fill="#5a5e6a">Dumpster rental</text>'
                              + "".join(f'<rect x="{x + 40}" y="{y + 200 + i * 40}" width="{300 - i * 60}" height="16" rx="8" fill="#e2e4ea"/>' for i in range(3))
                              + f'<text x="{x + 40}" y="{y + 380}" font-family="Inter" font-weight="800" font-size="34" fill="#14141a">TOTAL</text>'
                              f'<text x="{x + 230}" y="{y + 540}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="190" fill="#14141a">$700</text></g>')
(HERE / "scenes").mkdir(exist_ok=True)
(HERE / "scenes/_defs.svg").write_text(base + syms + HOUSE + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
EXT = lambda x0, x1, y0, c: (f'<rect x="{x0}" y="{y0 - 20}" width="{x1 - x0}" height="{1940 - y0}" fill="{c}"/>'
                            f'<path d="M{x0} {y0 - 20} L{x0} 1940 M{x1} {y0 - 20} L{x1} 1940" stroke="{INK}" stroke-width="4.5"/>')
RAYS = lambda c, cx=470, cy=900: f'<g opacity="0.45" stroke="{c}" stroke-width="60">{"".join(f"<path d=\'M{cx} {cy} L{cx + 1500 * math.cos(a / 10):.0f} {cy + 1500 * math.sin(a / 10):.0f}\'/>" for a in range(0, 63, 4))}</g>'
S = HERE / "scenes"
TRUCK_C, TRUCK_D = "#e8c030", "#c8a020"
DUMPSTER = (f'<g transform="rotate(-28 470 1060)"><path d="M470 860 L820 860 L820 1060 L500 1060 Z" fill="#3a7ac8" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M540 880 L540 1050 M620 880 L620 1050 M700 880 L700 1050 M780 880 L780 1050" stroke="#2a5a9a" stroke-width="8"/></g>')
FALLING = (MATTRESS(330, 880, -40) + box(420, 960, 110, 90, 24) + plank(300, 1000, 200, 60) + box(360, 1040, 90, 80, -20, "#d8b070")
           + '<g fill="#9a8a72" stroke="#15141f" stroke-width="3">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((380, 960, 12), (330, 1060, 10), (450, 1050, 9), (300, 940, 8))) + '</g>')
TRUCK = f'''<g>
  <rect x="460" y="1060" width="560" height="60" fill="#3a3a44" stroke="{INK}" stroke-width="6"/>
  <path d="M470 1060 L470 1000 L540 960" stroke="#8a8a96" stroke-width="18" stroke-linecap="round" fill="none"/>
  {DUMPSTER}
  <path d="M700 1100 L700 760 C700 730 720 712 750 712 L900 712 C960 712 1000 760 1010 820 L1030 940 L1030 1100 Z" fill="{TRUCK_C}" stroke="{INK}" stroke-width="7"/>
  <path d="M726 760 L880 760 C920 760 950 790 960 830 L970 900 L726 900 Z" fill="#cfeeff" stroke="{INK}" stroke-width="5"/>
  <clipPath id="win"><path d="M726 760 L880 760 C920 760 950 790 960 830 L970 900 L726 900 Z"/></clipPath>
  <g clip-path="url(#win)"><use href="#drvCalm" x="700" y="728" width="240" height="420"/></g>
  <path d="M700 900 L1030 900" stroke="{TRUCK_D}" stroke-width="8"/>
  <path d="M736 922 C770 900 860 900 900 922" fill="none" stroke="#ff8a1a" stroke-width="40" stroke-linecap="round"/>
  <path d="M760 940 C800 916 860 916 896 940" fill="none" stroke="#e8761a" stroke-width="36" stroke-linecap="round"/>
  <ellipse cx="900" cy="924" rx="22" ry="18" fill="#f0c4a0" stroke="{INK}" stroke-width="3"/><ellipse cx="748" cy="938" rx="22" ry="18" fill="#f0c4a0" stroke="{INK}" stroke-width="3"/>
  <circle cx="580" cy="1130" r="66" fill="#2a2a32" stroke="{INK}" stroke-width="6"/><circle cx="580" cy="1130" r="26" fill="#c8ccd6"/>
  <circle cx="900" cy="1130" r="66" fill="#2a2a32" stroke="{INK}" stroke-width="6"/><circle cx="900" cy="1130" r="26" fill="#c8ccd6"/></g>'''
HANDS_HEAD = (f'<path d="M84 990 C20 920 40 840 96 790" fill="none" stroke="{CORAL_D}" stroke-width="44" stroke-linecap="round"/>'
              f'<ellipse cx="104" cy="786" rx="26" ry="30" fill="{W_SK}" stroke="{INK}" stroke-width="4"/>'
              f'<path d="M286 990 C350 920 330 840 274 790" fill="none" stroke="{CORAL_D}" stroke-width="44" stroke-linecap="round"/>'
              f'<ellipse cx="266" cy="786" rx="26" ry="30" fill="{W_SK}" stroke="{INK}" stroke-width="4"/>')
FRAME0 = f'''  <use href="#house" width="1080" height="1920"/>
  <clipPath id="door"><rect x="0" y="0" width="1080" height="1150"/></clipPath><g clip-path="url(#door)"><use href="#wShock" x="20" y="700" width="330" height="578"/></g>
  {HANDS_HEAD}
  {TRUCK}
  {FALLING}
  {pile()}'''
S.joinpath("01-driveway.svg").write_text(svg(FRAME0))

S.joinpath("02-invoice.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe8c4"/>
  {RAYS("#ffc890")}
  {INVOICE(90, 560)}
  {STAMP(320, 790, 0.9)}
  <g transform="rotate(6 700 1100)">
    <rect x="560" y="880" width="320" height="460" rx="40" fill="#2a2a36" stroke="{INK}" stroke-width="7"/>
    <rect x="586" y="910" width="268" height="150" rx="14" fill="#ffe2e2" stroke="{INK}" stroke-width="4"/>
    <text x="720" y="1012" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="62" fill="#d22832">DECLINED</text>
    <g fill="#5a5a66">{"".join(f'<rect x="{600 + c * 82}" y="{1090 + r * 60}" width="64" height="44" rx="10"/>' for c in range(3) for r in range(3))}</g>
    <rect x="520" y="1250" width="200" height="130" rx="14" fill="#4a7ac0" stroke="{INK}" stroke-width="5" transform="rotate(-20 620 1315)"/>
  </g>
  <rect x="0" y="1420" width="1080" height="500" fill="#f6d2a0"/>'''))

S.joinpath("03-phone.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe0b0"/>
  {RAYS("#ffb870", 420)}
  <use href="#wFirm" x="540" y="580" width="400" height="700"/>{EXT(600, 880, 1480, CORAL)}
  <path d="M620 960 C560 940 520 900 500 860" fill="none" stroke="{CORAL_D}" stroke-width="44" stroke-linecap="round"/>
  <g transform="rotate(-5 300 930)"><rect x="80" y="600" width="440" height="680" rx="56" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
    <rect x="100" y="626" width="400" height="628" rx="38" fill="#ffffff"/>
    <text x="300" y="710" text-anchor="middle" font-family="Inter" font-weight="800" font-size="34" fill="#5a5e6a">PAYMENT</text>
    <text x="300" y="880" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="170" fill="#14141a">$700</text>
    <text x="240" y="1040" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="96" fill="#2aa84a">PAID</text>
    <circle cx="420" cy="1006" r="66" fill="#ffd640" stroke="{INK}" stroke-width="6"/>
    <text x="420" y="1046" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#14141a">?</text>
    <rect x="140" y="1110" width="320" height="22" rx="11" fill="#e2e4ea"/><rect x="140" y="1150" width="220" height="22" rx="11" fill="#e2e4ea"/></g>
  <ellipse cx="500" cy="850" rx="34" ry="42" fill="{W_SK}" stroke="{INK}" stroke-width="4"/>
  <rect x="0" y="1420" width="1080" height="500" fill="#f2c88a"/>'''))

S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="320" width="440" height="880" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="320" width="440" height="880" rx="30"/></clipPath>
  <rect x="20" y="320" width="440" height="880" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="320" width="440" height="880" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><g transform="translate(240 870) scale(0.78) translate(-320 -890)">{INVOICE(90, 560, 0)}{STAMP(320, 790, 0.9, -14)}</g></g>
  <g clip-path="url(#cr)"><svg x="478" y="520" width="440" height="680" viewBox="0 560 700 1082" preserveAspectRatio="xMidYMid slice"><use href="#house" width="1080" height="1920"/>{pile(-20, -40, 1.0)}</svg></g>
  <text x="469" y="560" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))

S.joinpath("story-verdict.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="340" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #14: WHAT REALLY HAPPENED ⚖️</text>
  <text x="540" y="470" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="44" fill="#e6d8c4">You voted:</text>
  <rect x="100" y="510" width="880" height="140" rx="70" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="610" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="84" fill="#ffffff">GUILTY __%</text>
  <rect x="100" y="680" width="880" height="140" rx="70" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="780" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff">NOT GUILTY __%</text>
  <text x="540" y="930" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="44" fill="#ffffff">Police made him move the trash onto her property.</text>
  <text x="540" y="992" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="44" fill="#ffffff">The city opened a case.</text>
  <text x="540" y="1180" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="116" fill="#ffd640" stroke="#15141f" stroke-width="10" paint-order="stroke">NOBODY KNOWS</text>
  <text x="540" y="1310" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="116" fill="#ffd640" stroke="#15141f" stroke-width="10" paint-order="stroke">WHO'S LYING</text>
  <text x="540" y="1480" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="52" fill="#e6d8c4">Who do you believe? 👇</text>
</svg>
''')

# ---------------------------------------------------------------- story
Y = [255, 214, 64]
RED = [255, 90, 90]
GRN = [110, 220, 120]
top = [{"text": "JURY #14 · REAL CASE", "x": 470, "y": 190, "size": 40, "color": Y, "pop": False}]
T = lambda text, y, size=80, color=None, **k: dict({"text": text, "y": y, "size": size, "max_w": 880, "pop": False}, **({"color": color} if color else {}), **k)
hook = [T("THIS YEAR · CALIFORNIA 2026", 262, 46, [255, 160, 70]), T("HE DUMPED A WHOLE", 334, 66), T("DUMPSTER ON", 410, 72), T("HER DRIVEWAY", 494, 86, Y)]
PUSH = lambda z0, z1, c=(0.45, 0.5), c1=None: {"z0": z0, "z1": z1, "c0": list(c), "c1": list(c1 or c), "ease": "linear"}
HEAD = [T("WAS HE WRONG?", 196, 64), T("GUILTY or NOT GUILTY? 👇", 266, 50, Y)]
B1, B2, B3, SPL, BTN = 3.9, 3.7, 1.6, 2.1, 1.8          # faster cut (user asked: less slow)
L2, L3 = B1 + 0.1, B1 + B2 + 0.05
L4 = B1 + B2 + B3 + 0.15
DEC, HIT = 1.7, 0.15
FALL = [{"text": e, "x": x, "y": 900, "size": 110, "vy": 420, "start": st, "end": st + 0.9} for x, st, e in
        ((420, 0.1, "📦"), (480, 0.5, "🪑"), (390, 0.9, "📦"), (460, 1.4, "📦"), (420, 1.9, "🛏️"), (480, 2.5, "📦"), (400, 3.0, "🪑"))]
story = {
 "title": "Jury #14: The Dumpster", "voice": "am_michael", "speed": 1.0,
 "captions": False, "fade": False, "vignette": 30, "layout": {"cx": 470, "max_w": 880},
 "music_sections": [{"track": "drone", "from": 0.0, "to": 16.9, "fade_in": 0.05, "fade_out": 0.05, "gain": 0.5}],
 "music_volume": 0.5, "ambience": "suburb", "ambience_volume": 0.12,
 "lines": [
  {"at": 0.2, "text": "This year, a driver dumped a whole dumpster on her driveway."},
  {"at": L2, "text": "His company says she never paid seven hundred dollars."},
  {"at": L3, "text": "She says she did."},
  {"at": L4, "text": "Guilty, or not guilty?"}],
 "shots": [
  {"id": "01", "duration": B1, "svg": "scenes/01-driveway.svg", "motion": PUSH(1.0, 1.10, (0.45, 0.5)), "punch": False,
   "overlays": top + hook + FALL, "sfx": [{"name": "hydraulic", "at": 0.0}, {"name": "crash", "at": 0.15}]},
  {"id": "02", "duration": B2, "svg": "scenes/02-invoice.svg", "motion": PUSH(1.0, 1.10, (0.45, 0.5)), "punch": False,
   "overlays": top + [T("HIS COMPANY SAYS", 285, 74), T("SHE NEVER PAID $700", 392, 68, RED)],
   "sfx": [{"name": "decline", "at": DEC}]},
  {"id": "03", "duration": B3, "svg": "scenes/03-phone.svg", "motion": PUSH(1.0, 1.10, (0.45, 0.5)), "punch": False,
   "overlays": top + [T("SHE SAYS", 290, 110), T("SHE DID", 410, 120, GRN)],
   "sfx": [{"name": "scratch", "at": 0.05}]},
  {"id": "04", "duration": SPL, "svg": "scenes/04-split.svg", "motion": PUSH(1.0, 1.03, (0.45, 0.45)), "punch": False,
   "overlays": HEAD + [T("HE WANTED", 400, 54, GRN, x=240, max_w=420), T("HIS MONEY", 468, 60, GRN, x=240, max_w=420),
                       T("IT'S HER", 400, 54, RED, x=698, max_w=420), T("HOME", 468, 64, RED, x=698, max_w=420)],
   "sfx": [{"name": "hit", "at": HIT}]},
  {"id": "05", "duration": BTN, "image_of": "01", "motion": PUSH(1.03, 1.0, (0.45, 0.5)), "punch": False,
   "overlays": [{"type": "dim", "alpha": 105, "end": BTN - 0.3}] + [dict(h, end=BTN - 0.3) for h in HEAD] + [
        {"type": "button", "text": "GUILTY", "x": 245, "y": 370, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": BTN - 0.3, "pop": False},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 370, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "end": BTN - 0.3, "pop": False},
        T("Real outcome tomorrow 👀 · Follow ⚖️", 470, 38, end=BTN - 0.3)]
     + [dict(h, start=BTN - 0.3) for h in top + hook]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
