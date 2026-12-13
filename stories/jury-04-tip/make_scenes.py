"""JURY #4 The $0 Tip: scenes + story. Made-up characters only."""
import json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]

def face(skin, skin_d, hair_back, hair_front, eyes, mouth, extra=""):
    return f'''{hair_back}
    <rect x="178" y="200" width="44" height="50" fill="{skin_d}"/>
    <ellipse cx="200" cy="140" rx="80" ry="94" fill="{skin}" stroke="{INK}" stroke-width="5"/>
    <ellipse cx="121" cy="150" rx="13" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="279" cy="150" rx="13" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/>
    {hair_front}{eyes}
    <path d="M200 146 C194 170 193 180 202 183" fill="none" stroke="{skin_d}" stroke-width="4" stroke-linecap="round"/>
    {mouth}{extra}'''
BROWS = {"calm": '<path d="M150 124 L190 122 M210 122 L250 124" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "confident": '<path d="M150 124 L190 118 M210 122 L250 120" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "shocked": '<path d="M148 110 C162 100 180 100 190 108 M210 108 C220 100 238 100 252 110" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "bored": '<path d="M150 128 L190 128 M210 128 L250 128" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "sad": '<path d="M150 116 L190 126 M210 126 L250 116" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "annoyed": '<path d="M148 118 L192 130 M208 130 L252 118" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'}
def eyes(iris, mood, brow="#2a1a12", look=(0, 0)):
    dx, dy = look
    lid = '<path d="M154 141 L186 141 M214 141 L246 141" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>' if mood in ("bored", "annoyed") else ""
    r = 9 if mood == "shocked" else 7
    big = 14 if mood == "shocked" else 12
    return (f'<ellipse cx="170" cy="148" rx="16" ry="{big}" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="16" ry="{big}" fill="#fff" stroke="#15141f" stroke-width="3"/>'
            f'<circle cx="{170 + dx}" cy="{150 + dy}" r="{r if mood != "shocked" else 6}" fill="{iris}"/><circle cx="{230 + dx}" cy="{150 + dy}" r="{r if mood != "shocked" else 6}" fill="{iris}"/>'
            f'<circle cx="{173 + dx}" cy="{146 + dy}" r="2.5" fill="#fff"/><circle cx="{233 + dx}" cy="{146 + dy}" r="2.5" fill="#fff"/>' + lid + BROWS[mood].format(c=brow))
MOUTH = {"smirk": '<path d="M180 204 C194 210 210 206 224 196" fill="none" stroke="#a8465a" stroke-width="5" stroke-linecap="round"/>',
         "open": '<ellipse cx="200" cy="208" rx="18" ry="22" fill="#5a1a24" stroke="#15141f" stroke-width="4"/>',
         "flat": '<path d="M182 206 L218 206" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>',
         "frown": '<path d="M178 212 C190 202 210 202 222 212" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>',
         "pursed": '<path d="M176 206 C186 200 196 210 206 204 C214 200 220 206 224 204" fill="none" stroke="#a8465a" stroke-width="5" stroke-linecap="round"/>'}
# her: 25, honey-blonde wavy hair, gold studs, denim jacket over white top
HER_B = '<path d="M108 160 C92 64 148 30 204 30 C264 32 312 66 296 160 C312 240 304 300 290 320 L110 320 C96 300 88 240 108 160 Z" fill="#d8a648" stroke="#15141f" stroke-width="5"/>'
HER_F = '<path d="M120 134 C112 58 168 40 214 42 C258 44 288 70 282 134 C270 96 236 80 210 80 C206 104 170 120 120 134 Z" fill="#d8a648" stroke="#15141f" stroke-width="4"/><path d="M150 76 C170 70 190 72 206 82" stroke="#e8c070" stroke-width="6" fill="none" stroke-linecap="round"/>'
STUDS = '<circle cx="121" cy="176" r="6" fill="#ffd640" stroke="#15141f" stroke-width="2"/><circle cx="279" cy="176" r="6" fill="#ffd640" stroke="#15141f" stroke-width="2"/>'
def her(mood="confident", mouth="smirk", look=(0, 0)): return face("#f0c8a4", "#d8a882", HER_B, HER_F, eyes("#3a6a4a", mood, "#a87a30", look), MOUTH[mouth], STUDS)
# waiter: 30s, short dark hair, stubble, white shirt, black vest, bow tie
W_F = '<path d="M122 122 C116 58 166 40 206 42 C250 44 288 66 280 124 C268 98 244 84 206 84 C170 84 138 98 122 122 Z" fill="#2a1e18" stroke="#15141f" stroke-width="4"/>'
STUB = '<path d="M140 190 C150 236 250 236 260 190 C250 216 150 216 140 190 Z" fill="#6a5a50" opacity="0.35"/>'
def waiter(mood, mouth, look=(0, 0)): return face("#d8a07a", "#c08660", "", W_F, eyes("#3a2a1a", mood, "#2a1e18", look), MOUTH[mouth], STUB)
def bust(id_, fc, top, under="", over=""):
    return f'''<symbol id="{id_}" viewBox="0 0 400 700" overflow="visible">
    <path d="M60 900 L60 330 C60 270 120 244 168 240 L232 240 C280 244 340 270 340 330 L340 900 Z" fill="{top}" stroke="{INK}" stroke-width="5"/>
    <path d="M168 240 C180 280 220 280 232 240" fill="none" stroke="{INK}" stroke-width="4"/>{under}{fc}{over}</symbol>'''
JACKET = '<path d="M150 250 L200 360 L250 250 L300 262 L330 330 L330 900 L70 900 L70 330 L100 262 Z" fill="#4a7ac0" stroke="#15141f" stroke-width="5"/><path d="M168 246 L200 360 L232 246 Z" fill="#ffffff" stroke="#15141f" stroke-width="3"/>'
VEST = ('<path d="M160 246 L200 340 L240 246 Z" fill="#ffffff" stroke="#15141f" stroke-width="3"/>'
        '<path d="M110 270 L170 250 L200 340 L230 250 L290 270 L310 900 L90 900 Z" fill="#22222a" stroke="#15141f" stroke-width="5"/><path d="M200 340 L200 900" stroke="#ffffff" stroke-width="6"/>'
        '<path d="M176 250 L200 262 L224 250 L224 276 L200 264 L176 276 Z" fill="#c02838" stroke="#15141f" stroke-width="3"/>')
syms = (bust("herSign", her(), "#4a7ac0", JACKET) + bust("herAnnoy", her("annoyed", "pursed"), "#4a7ac0", JACKET)
        + bust("wShock", waiter("shocked", "open"), "#ffffff", VEST) + bust("wBored", waiter("bored", "flat", (0, 5)), "#ffffff", VEST)
        + bust("wFocus", waiter("annoyed", "flat", (-3, 5)), "#ffffff", VEST) + bust("wSad", waiter("sad", "frown", (0, 5)), "#ffffff", VEST))
def clock(h, m):
    ha, ma = math.radians((h % 12 + m / 60) * 30), math.radians(m * 6)
    return (f'<circle cx="0" cy="0" r="120" fill="#fffaf0" stroke="{INK}" stroke-width="10"/>'
            + "".join(f'<path d="M{100 * math.sin(math.radians(a)):.1f} {-100 * math.cos(math.radians(a)):.1f} L{110 * math.sin(math.radians(a)):.1f} {-110 * math.cos(math.radians(a)):.1f}" stroke="{INK}" stroke-width="6"/>' for a in range(0, 360, 30))
            + f'<path d="M0 0 L{60 * math.sin(ha):.1f} {-60 * math.cos(ha):.1f}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M0 0 L{92 * math.sin(ma):.1f} {-92 * math.cos(ma):.1f}" stroke="#c02838" stroke-width="7" stroke-linecap="round"/><circle r="10" fill="{INK}"/>')
extra = f'''
  <filter id="bgBlur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="8"/></filter>
  <symbol id="resto" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#f6dcb0"/>
    <rect x="0" y="760" width="1080" height="420" fill="#c9764a"/>
    <path d="M0 760 L1080 760" stroke="#a85a34" stroke-width="12"/>
    <rect x="620" y="250" width="380" height="440" rx="14" fill="#cfeefc" stroke="#b07a40" stroke-width="14"/><path d="M810 250 L810 690 M620 470 L1000 470" stroke="#b07a40" stroke-width="10"/>
    <g fill="#5aa860"><circle cx="70" cy="560" r="60"/><circle cx="120" cy="620" r="50"/><rect x="60" y="660" width="80" height="100" fill="#b0603a"/></g>
    {"".join(f'<g transform="translate({x} 0)"><path d="M0 0 L0 170" stroke="#3a2a20" stroke-width="4"/><path d="M-60 230 C-60 180 60 180 60 230 Z" fill="#e8a830" stroke="{INK}" stroke-width="4"/><circle cy="250" r="40" fill="#fff4c0" opacity="0.6" filter="url(#blur)"/></g>' for x in (260, 540))}
    <ellipse cx="540" cy="700" rx="700" ry="600" fill="#fff4d8" opacity="0.35" filter="url(#blur)"/>
  </symbol>
  <symbol id="receipt" viewBox="0 0 380 520" overflow="visible">
    <path d="M0 0 L380 0 L380 500 L360 520 L340 500 L320 520 L300 500 L280 520 L260 500 L240 520 L220 500 L200 520 L180 500 L160 520 L140 500 L120 520 L100 500 L80 520 L60 500 L40 520 L20 500 L0 520 Z" fill="#ffffff" stroke="{INK}" stroke-width="5"/>
    <text x="190" y="54" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" fill="#14141a">THE GOLDEN FORK</text>
    <g font-family="Inter" font-weight="600" font-size="26" fill="#5a5a66"><text x="30" y="110">Pasta</text><text x="350" y="110" text-anchor="end">$38</text>
      <text x="30" y="148">Steak</text><text x="350" y="148" text-anchor="end">$62</text><text x="30" y="186">Drinks</text><text x="350" y="186" text-anchor="end">$20</text></g>
    <path d="M30 210 L350 210" stroke="#cfd2da" stroke-width="3" stroke-dasharray="10 8"/>
    <text x="30" y="258" font-family="Oswald" font-weight="700" font-size="44" fill="#14141a">TOTAL</text><text x="350" y="258" text-anchor="end" font-family="Oswald" font-weight="700" font-size="44" fill="#14141a">$120</text>
    <rect x="20" y="284" width="340" height="104" rx="14" fill="#ffe6e6" stroke="#d22832" stroke-width="5"/>
    <text x="190" y="362" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="76" fill="#d22832">TIP: $0</text>
    <path d="M40 450 C70 410 90 470 120 430 C150 400 160 470 200 440 C230 420 250 450 290 430" fill="none" stroke="#2a3e9a" stroke-width="5" stroke-linecap="round"/>
  </symbol>
  <symbol id="plate" viewBox="0 0 400 300" overflow="visible">
    <ellipse cx="200" cy="170" rx="190" ry="120" fill="#ffffff" stroke="{INK}" stroke-width="6"/><ellipse cx="200" cy="170" rx="130" ry="80" fill="#f2f2f6" stroke="#cfd2da" stroke-width="4"/>
    <path d="M110 170 C140 120 250 120 300 160 L330 140 L330 200 L300 180 C250 220 140 220 110 170 Z" fill="#9aa8b8" stroke="{INK}" stroke-width="5"/><circle cx="140" cy="164" r="7" fill="{INK}"/>
  </symbol>
  <symbol id="miniReceipt" viewBox="0 0 380 520"><use href="#receipt" width="380" height="520"/></symbol>'''
for nm, (h, m) in (("clock700", (7, 0)), ("clock740", (7, 40))):
    extra += f'<symbol id="{nm}" viewBox="-130 -130 260 260" overflow="visible">{clock(h, m)}</symbol>'
(HERE / "scenes/_defs.svg").write_text(base + syms + extra + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
TABLE = f'<rect x="0" y="1120" width="1080" height="800" fill="#f8f2e6"/><path d="M0 1120 L1080 1120" stroke="{INK}" stroke-width="6"/><path d="M0 1160 L1080 1160" stroke="#e0d4c0" stroke-width="4"/>'
S.joinpath("01-table.svg").write_text(svg(f'''  <use href="#resto" width="1080" height="1920"/>
  <use href="#wShock" x="590" y="430" width="360" height="630"/>
  <path d="M640 980 C620 940 610 900 620 860" stroke="#ffffff" stroke-width="48" stroke-linecap="round" fill="none"/><circle cx="620" cy="852" r="24" fill="#d8a07a" stroke="{INK}" stroke-width="4"/>
  <use href="#herSign" x="150" y="440" width="440" height="770"/>
  {TABLE}
  <g transform="translate(100 790) rotate(-5) scale(0.8)"><use href="#receipt" width="380" height="520"/></g>
  <path d="M600 1200 C560 1150 520 1120 470 1110" stroke="#4a7ac0" stroke-width="54" stroke-linecap="round" fill="none"/>
  <path d="M452 1104 L390 1146" stroke="#22222a" stroke-width="10" stroke-linecap="round"/>
  <circle cx="462" cy="1106" r="28" fill="#f0c8a4" stroke="{INK}" stroke-width="4"/>
  <path d="M800 1220 C800 1180 880 1180 880 1220 L870 1290 L810 1290 Z" fill="#ffffff" opacity="0.7" stroke="{INK}" stroke-width="4"/>'''))
for nm in ("700", "740"):
    S.joinpath(f"02a{nm}-clock.svg").write_text(svg(f'''  <use href="#resto" width="1080" height="1920"/>
  <rect x="0" y="0" width="1080" height="1920" fill="#f6dcb0" opacity="0.5"/>
  <use href="#clock{nm}" x="210" y="500" width="520" height="520"/>
  <g filter="url(#bgBlur)" opacity="0.8"><use href="#herAnnoy" x="560" y="900" width="320" height="560"/></g>'''))
S.joinpath("02b-phone.svg").write_text(svg(f'''  <use href="#resto" width="1080" height="1920"/>
  <g filter="url(#bgBlur)"><use href="#herAnnoy" x="80" y="620" width="300" height="525"/><path d="M110 820 L80 640" stroke="#4a7ac0" stroke-width="40" stroke-linecap="round"/><circle cx="78" cy="630" r="24" fill="#f0c8a4"/></g>
  <use href="#wBored" x="420" y="480" width="460" height="805"/>
  <rect x="480" y="1080" width="560" height="60" fill="#8a5a34" stroke="{INK}" stroke-width="5"/>
  <g transform="rotate(-12 600 960)"><rect x="540" y="880" width="130" height="220" rx="20" fill="#22222a" stroke="{INK}" stroke-width="5"/><rect x="552" y="896" width="106" height="188" rx="10" fill="#8fd0ff"/></g>
  <ellipse cx="580" cy="1040" rx="34" ry="26" fill="#d8a07a" stroke="{INK}" stroke-width="4"/>
  <text x="250" y="560" text-anchor="middle" font-family="Inter" font-weight="700" font-size="54" fill="#14141a">excuse me?</text>
  {TABLE.replace("1120", "1180").replace("1160", "1220")}'''))
S.joinpath("02c-wrong.svg").write_text(svg(f'''  <use href="#resto" width="1080" height="1920"/>
  {TABLE.replace('y="1120"', 'y="900"').replace("M0 1120 L1080 1120", "M0 900 L1080 900").replace("M0 1160 L1080 1160", "M0 940 L1080 940")}
  <path d="M760 400 C720 600 700 760 640 900" stroke="#ffffff" stroke-width="80" stroke-linecap="round" fill="none"/>
  <use href="#plate" x="190" y="820" width="560" height="420"/>
  <ellipse cx="640" cy="900" rx="48" ry="36" fill="#d8a07a" stroke="{INK}" stroke-width="4"/>
  <g transform="translate(210 650) rotate(-6)"><rect width="300" height="110" rx="18" fill="#ffffff" stroke="{INK}" stroke-width="5"/>
    <text x="150" y="70" text-anchor="middle" font-family="Inter" font-weight="700" font-size="40" fill="#14141a">I ordered 🍝</text></g>'''))
S.joinpath("02d-cold.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#dff0ff"/>
  {TABLE.replace('y="1120"', 'y="760"').replace("M0 1120 L1080 1120", "M0 760 L1080 760").replace("M0 1160 L1080 1160", "M0 800 L1080 800").replace("#f8f2e6", "#eef6ff")}
  <use href="#plate" x="160" y="620" width="620" height="465"/>
  <g fill="#ffffff" stroke="#8ac8f0" stroke-width="4" opacity="0.9"><path d="M280 760 L340 740 M300 800 L360 820"/></g>
  <text x="300" y="560" font-size="120">❄️</text><text x="560" y="600" font-size="90">❄️</text>
  <g transform="translate(300 980)"><rect width="340" height="110" rx="20" fill="#2a7ad0" stroke="{INK}" stroke-width="5"/><text x="170" y="76" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="64" fill="#ffffff">ICE COLD</text></g>'''))
S.joinpath("03a-photo.svg").write_text(svg(f'''  <use href="#resto" width="1080" height="1920"/>
  {TABLE.replace('y="1120"', 'y="980"').replace("M0 1120 L1080 1120", "M0 980 L1080 980").replace("M0 1160 L1080 1160", "M0 1020 L1080 1020")}
  <use href="#wFocus" x="500" y="300" width="400" height="700"/>
  <g transform="translate(200 840) rotate(-4)"><use href="#receipt" width="300" height="410"/></g>
  <path d="M800 840 C740 800 680 770 620 750" stroke="#ffffff" stroke-width="54" stroke-linecap="round" fill="none"/>
  <g transform="rotate(10 440 680)"><rect x="300" y="580" width="280" height="200" rx="26" fill="#22222a" stroke="{INK}" stroke-width="6"/>
    <circle cx="350" cy="620" r="22" fill="#3a3a48" stroke="#8a8a9a" stroke-width="5"/><circle cx="350" cy="620" r="9" fill="#6a8aff"/><circle cx="410" cy="616" r="8" fill="#fff8c0"/></g>
  <ellipse cx="610" cy="745" rx="34" ry="26" fill="#d8a07a" stroke="{INK}" stroke-width="4"/>'''))
S.joinpath("03b-post.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffd9a0"/>
  <g opacity="0.5" stroke="#ffb06a" stroke-width="60">{"".join(f'<path d="M470 800 L{470 + 1400 * math.cos(a / 10):.0f} {800 + 1400 * math.sin(a / 10):.0f}"/>' for a in range(0, 63, 4))}</g>
  <rect x="190" y="430" width="560" height="860" rx="60" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
  <rect x="214" y="460" width="512" height="800" rx="40" fill="#ffffff"/>
  <rect x="214" y="460" width="512" height="520" rx="40" fill="#f6dcb0"/>
  <g transform="translate(300 480) rotate(-3)"><use href="#receipt" width="340" height="465"/></g>
  <text x="240" y="1078" font-family="Inter" font-weight="700" font-size="30" fill="#14141a">$0 tip on $120. Really?? 😤</text>
  <text x="240" y="1114" font-family="Inter" font-weight="600" font-size="26" fill="#7a7a86">#servers #tipping</text>'''))
S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="300" width="440" height="900" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="300" width="440" height="900" rx="30"/></clipPath>
  <rect x="20" y="300" width="440" height="900" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="300" width="440" height="900" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><use href="#clock740" x="130" y="510" width="220" height="220"/>
    <use href="#plate" x="40" y="740" width="400" height="300"/><text x="300" y="800" font-size="70">❄️</text></g>
  <g clip-path="url(#cr)"><g transform="translate(0 -70)"><use href="#wSad" x="510" y="560" width="380" height="665"/>
    <path d="M560 1060 C600 1000 640 980 680 980" stroke="#ffffff" stroke-width="48" stroke-linecap="round" fill="none"/>
    <g transform="translate(640 930) rotate(-10)"><rect width="150" height="78" rx="8" fill="#8ac88a" stroke="{INK}" stroke-width="4"/><rect x="14" y="12" width="150" height="78" rx="8" fill="#9ad49a" stroke="{INK}" stroke-width="4"/>
      <text x="89" y="66" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="#1f5a2a">$1</text></g>
    <circle cx="700" cy="1040" r="30" fill="#d8a07a" stroke="{INK}" stroke-width="4"/>
    <g fill="#e8c040" stroke="{INK}" stroke-width="3"><circle cx="800" cy="1090" r="18"/><circle cx="836" cy="1100" r="16"/></g></g></g>
  <text x="469" y="760" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="350" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #4: YOUR VERDICT ⚖️</text>
  <text x="540" y="430" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="44" fill="#e6d8c4">Bad service, so she left a $0 tip on $120.</text>
  <svg x="390" y="470" width="300" height="300" viewBox="0 0 400 420"><use href="#herSign" width="400" height="700"/></svg>
  <rect x="80" y="840" width="920" height="170" rx="85" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="950" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="84" fill="#ffffff">GUILTY  __%</text>
  <rect x="80" y="1060" width="920" height="170" rx="85" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="1170" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="84" fill="#ffffff">NOT GUILTY  __%</text>
  <text x="540" y="1330" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="48" fill="#ffd640">Thank you, jury 👏 Case closed.</text>
  <text x="540" y="1585" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="44" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

Y = [255, 214, 64]
top = [{"text": "JURY #4", "x": 160, "y": 190, "size": 46, "color": Y, "pop": False}]
hook = [{"text": "SHE LEFT A $0 TIP", "y": 300, "size": 88, "max_w": 900, "pop": False},
        {"text": "ON A $120 DINNER", "y": 400, "size": 80, "max_w": 900, "color": Y, "pop": False}]
bad = {"text": "THE SERVICE WAS TERRIBLE", "y": 310, "size": 52, "max_w": 930, "color": Y}
posted = {"text": "HE POSTED HER RECEIPT", "y": 300, "size": 66, "max_w": 900}
views = {"text": "8M VIEWS", "y": 395, "size": 96, "max_w": 900, "color": [255, 80, 80]}
emo = [(170, 0.3), (800, 0.45), (260, 0.7), (720, 0.85), (420, 1.05), (860, 1.2), (200, 1.4)]
story = {
 "title": "Jury #4: The $0 Tip", "voice": "am_michael", "speed": 1.1,
 "music": "noir", "music_volume": 0.5, "chatter": True, "chatter_volume": 0.05,
 "fade": False, "vignette": 50,
 "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
 "lines": [
  {"at": 0.1, "text": "She left a zero dollar tip on a hundred-twenty dollar dinner.", "speed": 1.18, "caption_y": 1250},
  {"at": 3.5, "text": "The service was terrible.", "caption_y": 1250},
  {"at": 7.15, "text": "So the waiter posted her receipt… and eight million people saw it.", "say": "So the waiter posted her receipt... and eight million people saw it.", "speed": 1.18, "caption_y": 1250},
  {"at": 10.75, "text": "The service was bad… but waiters live on tips.", "say": "The service was bad... but waiters live on tips.", "speed": 1.15, "caption_y": 1250},
  {"at": 13.75, "text": "You're the jury. Guilty, or not guilty?", "caption_y": 1250}],
 "shots": [
  {"id": "01", "duration": 3.3, "svg": "scenes/01-table.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False, "overlays": top + hook, "sfx": "hit"},
  {"id": "02a", "duration": 0.45, "svg": "scenes/02a700-clock.svg", "motion": {"z0": 1.0, "z1": 1.02, "c0": [0.44, 0.42], "c1": [0.44, 0.42], "ease": "linear"}, "punch": False, "overlays": top + [bad], "sfx": [{"name": "tick1", "at": 0.05}, {"name": "tick1", "at": 0.3}]},
  {"id": "02a2", "duration": 0.55, "svg": "scenes/02a740-clock.svg", "motion": {"z0": 1.02, "z1": 1.06, "c0": [0.44, 0.42], "c1": [0.44, 0.42], "ease": "out"}, "punch": False,
   "overlays": top + [dict(bad, pop=False), {"text": "+40 MIN", "x": 700, "y": 560, "size": 70, "color": [255, 80, 80]}], "sfx": [{"name": "tick1", "at": 0.0}, {"name": "tick1", "at": 0.15}, {"name": "tick1", "at": 0.3}]},
  {"id": "02b", "duration": 1.0, "svg": "scenes/02b-phone.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.48, 0.45], "c1": [0.5, 0.46]}, "punch": False, "overlays": top + [dict(bad, pop=False)], "sfx": "swoosh"},
  {"id": "02c", "duration": 0.9, "svg": "scenes/02c-wrong.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.45, 0.45], "c1": [0.45, 0.47], "ease": "out"}, "punch": False,
   "overlays": top + [dict(bad, pop=False), {"text": "WRONG ORDER ✕", "x": 470, "y": 1110, "size": 60, "color": [255, 80, 80], "start": 0.25}], "sfx": [{"name": "clunk", "at": 0.1}]},
  {"id": "02d", "duration": 0.8, "svg": "scenes/02d-cold.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.45, 0.42], "c1": [0.45, 0.42], "ease": "out"}, "punch": False, "overlays": top + [dict(bad, pop=False)], "sfx": "whoosh"},
  {"id": "03a", "duration": 1.6, "svg": "scenes/03a-photo.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.45, 0.47], "c1": [0.45, 0.48]}, "punch": False,
   "overlays": top + [posted], "sfx": [{"name": "shutter", "at": 0.45}], "flashes": [{"at": 0.45, "dur": 0.15}]},
  {"id": "03b", "duration": 2.0, "svg": "scenes/03b-post.svg", "motion": {"z0": 1.0, "z1": 1.07, "c0": [0.44, 0.45], "c1": [0.44, 0.45], "ease": "out"}, "punch": False,
   "overlays": top + [dict(posted, pop=False), dict(views, start=0.3), {"text": "👁 8M views", "y": 1005, "size": 62, "color": [255, 80, 80], "start": 0.3}]
     + [{"text": "😡", "x": x, "y": 1150, "size": 90, "vy": -380, "start": st, "end": st + 1.4} for x, st in emo],
   "sfx": [{"name": "swoosh", "at": 0}, {"name": "pop", "at": 0.3}, {"name": "pop", "at": 0.6}, {"name": "pop", "at": 0.9}, {"name": "pop", "at": 1.2}]},
  {"id": "04", "duration": 3.0, "svg": "scenes/04-split.svg", "motion": {"z0": 1.0, "z1": 1.04, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"text": "THE SERVICE", "x": 240, "y": 390, "size": 54, "max_w": 430}, {"text": "WAS BAD", "x": 240, "y": 460, "size": 66, "color": [110, 220, 120]},
                {"text": "WAITERS LIVE", "x": 698, "y": 390, "size": 54, "max_w": 430, "start": 1.0}, {"text": "ON TIPS", "x": 698, "y": 460, "size": 66, "color": [255, 90, 90], "start": 1.0}],
   "sfx": [{"name": "whoosh", "at": 0}, {"name": "tick1", "at": 1.0}]},
  {"id": "05", "duration": 3.4, "image_of": "01", "motion": {"z0": 1.06, "z1": 1.0, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"type": "dim", "alpha": 95, "end": 3.1}] + top
     + [{"type": "button", "text": "GUILTY", "x": 245, "y": 320, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": 3.1},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 320, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "start": 0.15, "end": 3.1},
        {"text": "New case every day ⚖️ Follow", "y": 425, "size": 38, "start": 0.3, "end": 3.1},
        {"text": "Comment GUILTY or NOT GUILTY 👇", "y": 500, "size": 44, "start": 0.9, "end": 3.1},
        {"text": "Send this to the friend", "y": 575, "size": 50, "color": Y, "start": 1.6, "end": 3.1},
        {"text": "who never tips 😭", "y": 640, "size": 50, "color": Y, "start": 1.6, "end": 3.1}]
     + [dict(h, start=3.1) for h in hook],
   "sfx": [{"name": "hit", "at": 0.15}, {"name": "hit", "at": 0.2}]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
