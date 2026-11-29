"""Case #013 The Warm Hood (answer revealed at the end)."""
import json, math, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASE = "013"
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
random.seed(13)

def face(skin, skin_d, hair_back, hair_front, eyes, mouth, extra=""):
    return f'''{hair_back}
    <rect x="178" y="200" width="44" height="50" fill="{skin_d}"/>
    <ellipse cx="200" cy="140" rx="80" ry="94" fill="{skin}" stroke="{INK}" stroke-width="5"/>
    <ellipse cx="121" cy="150" rx="13" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="279" cy="150" rx="13" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/>
    {hair_front}{eyes}
    <path d="M200 146 C194 170 193 180 202 183" fill="none" stroke="{skin_d}" stroke-width="4" stroke-linecap="round"/>
    {mouth}{extra}'''
def arm(path, color):
    return f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="56" stroke-linecap="round"/><path d="{path}" fill="none" stroke="{color}" stroke-width="46" stroke-linecap="round"/>'
def boot(x, flip, color):
    s = -1 if flip else 1
    return f'''<g transform="translate({x} 1170) scale({s} 1)"><path d="M-26 -70 L22 -70 L24 -34 C60 -32 86 -22 90 -6 L90 0 L-30 0 Z" fill="{color}" stroke="{INK}" stroke-width="5"/>
      <path d="M-30 -2 C-20 -16 40 -18 92 -4 L90 6 L-32 6 Z" fill="#ffffff" stroke="#b8d4e8" stroke-width="2"/></g>'''
def figure(id_, fc, coat, legs_col, boots_col, extra="", hand="#d6a07a"):
    torso = f'''<path d="M88 300 C88 258 128 240 168 238 L232 238 C272 240 312 258 312 300 L326 780 L74 780 Z" fill="{coat}" stroke="{INK}" stroke-width="5"/>
    {arm("M92 300 C70 420 70 540 84 640", coat)}{arm("M308 300 C330 420 330 540 316 640", coat)}
    <circle cx="84" cy="660" r="24" fill="{hand}" stroke="{INK}" stroke-width="4"/><circle cx="316" cy="660" r="24" fill="{hand}" stroke="{INK}" stroke-width="4"/>'''
    legs = f'<path d="M132 760 L140 1110 L190 1110 L198 780 Z M268 760 L260 1110 L210 1110 L202 780 Z" fill="{legs_col}" stroke="{INK}" stroke-width="5"/>'
    flakes = "".join(f'<circle cx="{random.uniform(110, 290):.0f}" cy="{random.uniform(250, 700):.0f}" r="{random.uniform(2.5, 4.5):.1f}" fill="#ffffff"/>' for _ in range(10))
    return f'''
  <symbol id="{id_}" viewBox="0 0 400 1200" overflow="visible">
    <ellipse cx="200" cy="1176" rx="150" ry="14" fill="#9ab0c8" opacity="0.5"/>
    {legs}{boot(168, True, boots_col)}{boot(232, False, boots_col)}{torso}{extra}{fc}{flakes}
  </symbol>'''

beard = '<path d="M126 176 C130 222 156 246 200 250 C244 246 270 222 274 176 C258 194 240 200 228 198 C218 210 182 210 172 198 C160 200 142 194 126 176 Z" fill="#4a2e1a" stroke="#15141f" stroke-width="4"/><path d="M170 192 C184 184 216 184 230 192" fill="none" stroke="#4a2e1a" stroke-width="12" stroke-linecap="round"/>'
faceA = face("#d6a07a", "#bd8660", "",
    '<path d="M122 120 C112 46 160 26 204 28 C256 30 292 58 280 122 L262 92 L246 110 L232 82 L214 104 L196 78 L178 104 L160 84 L146 108 L134 90 Z" fill="#4a2e1a" stroke="#15141f" stroke-width="4"/>',
    '<ellipse cx="170" cy="140" rx="16" ry="11" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="140" rx="16" ry="11" fill="#fff" stroke="#15141f" stroke-width="3"/><circle cx="170" cy="141" r="7" fill="#2a1a10"/><circle cx="230" cy="141" r="7" fill="#2a1a10"/><path d="M146 120 L190 130 M210 130 L254 120" stroke="#2a180c" stroke-width="10" stroke-linecap="round"/>',
    beard + '<path d="M178 206 C190 200 210 200 222 206" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>',
    '<path d="M236 100 L254 116" stroke="#9a6a4a" stroke-width="4"/>')
jacketA = '<g stroke="#4a3018" stroke-width="5"><path d="M120 420 L170 430 M230 430 L280 420"/></g><rect x="230" y="520" width="60" height="40" fill="#7a5a3a" stroke="#15141f" stroke-width="3"/>'
figA = figure("figA", faceA, "#6b4a2a", "#3a4452", "#3a2a1e", jacketA)
hatB = f'''<path d="M110 100 C110 30 160 8 200 8 C240 8 290 30 290 100 Z" fill="#e8dcc4" stroke="{INK}" stroke-width="5"/>
    <g stroke="#c9b898" stroke-width="4">{"".join(f'<path d="M{x} 20 L{x - 6} 96"/>' for x in range(130, 280, 18))}</g>
    <rect x="100" y="88" width="200" height="26" rx="12" fill="#d8cab0" stroke="{INK}" stroke-width="4"/>'''
faceB = face("#f0c49b", "#dcab82",
    '<path d="M112 160 C100 120 110 100 130 96 L270 96 C290 100 300 120 288 160 C300 220 290 250 266 260 L134 260 C110 250 100 220 112 160 Z" fill="#6a3a1e" stroke="#15141f" stroke-width="5"/>',
    hatB,
    '<ellipse cx="170" cy="148" rx="15" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="15" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/><circle cx="172" cy="150" r="7" fill="#3a2a1a"/><circle cx="232" cy="150" r="7" fill="#3a2a1a"/>',
    '<path d="M180 202 C192 210 208 210 220 202" fill="none" stroke="#a8465a" stroke-width="5" stroke-linecap="round"/>',
    '<ellipse cx="150" cy="178" rx="14" ry="8" fill="#e8806a" opacity="0.45"/><ellipse cx="250" cy="178" rx="14" ry="8" fill="#e8806a" opacity="0.45"/>')
figB = figure("figB", faceB, "#7a3a8a", "#2a2a36", "#5a3a24", '<g fill="#e3b04b"><circle cx="200" cy="420" r="8"/><circle cx="200" cy="520" r="8"/><circle cx="200" cy="620" r="8"/></g>', "#f0c49b")
def faceC(smile):
    mouth = ('<path d="M174 198 C188 214 212 214 226 198" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>' if smile else
             '<path d="M180 210 C192 200 208 200 220 210" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>')
    eyes = ('<path d="M154 148 C162 140 178 140 186 148" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/><path d="M214 148 C222 140 238 140 246 148" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>' if smile else
            '<ellipse cx="170" cy="146" rx="18" ry="16" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="146" rx="18" ry="16" fill="#fff" stroke="#15141f" stroke-width="3"/><circle cx="170" cy="148" r="6" fill="#3a2a1a"/><circle cx="230" cy="148" r="6" fill="#3a2a1a"/><path d="M150 120 C160 112 180 112 190 118 M210 118 C220 112 240 112 250 120" fill="none" stroke="#2a1a12" stroke-width="5" stroke-linecap="round"/>')
    sweat = "" if smile else '<path d="M272 104 C277 116 280 122 274 127 C267 128 264 120 272 104 Z" fill="#9fdcff" stroke="#15141f" stroke-width="2"/>'
    return face("#e9b088", "#d39a72", "",
        '<path d="M124 118 C114 48 162 28 206 30 C258 32 292 60 280 120 C268 86 236 76 200 78 C170 78 140 90 124 118 Z" fill="#1a1416" stroke="#15141f" stroke-width="4"/><path d="M160 46 C190 36 236 38 262 56" fill="none" stroke="#5a5a6a" stroke-width="6" stroke-linecap="round"/>',
        eyes, mouth, sweat)
coatC = '<path d="M168 238 L200 320 L232 238 Z" fill="#c8102e" stroke="#15141f" stroke-width="4"/><path d="M200 320 L200 780" stroke="#15141f" stroke-width="4"/><g fill="#9aa3a8"><circle cx="216" cy="420" r="7"/><circle cx="216" cy="520" r="7"/><circle cx="216" cy="620" r="7"/></g>'
figC = figure("figC", faceC(True), "#3a3e4a", "#22262e", "#1a1a1e", coatC, "#e9b088")
figC2 = figure("figC2", faceC(False), "#3a3e4a", "#22262e", "#1a1a1e", coatC, "#e9b088")
headA = f'''
  <symbol id="headA" viewBox="0 0 400 420" overflow="visible">
    <path d="M88 300 C88 268 128 250 168 248 L232 248 C272 250 312 268 312 300 L330 420 L70 420 Z" fill="#6b4a2a" stroke="{INK}" stroke-width="5"/>
    {faceA}
    {"".join(f'<circle cx="{random.uniform(110, 300):.0f}" cy="{random.uniform(40, 400):.0f}" r="{random.uniform(3, 6):.1f}" fill="#ffffff" stroke="#b8d4e8" stroke-width="1"/>' for _ in range(14))}
  </symbol>'''

# ---------- cars (side view 600x300, facing right; hood = right top) ----------
BODY = "M40 250 L40 170 C40 150 60 140 90 136 L170 70 C186 58 210 52 240 52 L400 52 C430 52 450 66 466 90 L500 136 C540 142 570 156 570 190 L570 250 Z"
ROOF_SNOW = '<path d="M164 72 C176 34 230 28 260 30 L400 30 C438 30 458 52 470 88 L456 90 C440 62 424 54 400 54 L240 54 C210 54 186 60 170 76 Z" fill="#ffffff" stroke="#a8c8e0" stroke-width="3"/>'
TRUNK_SNOW = '<path d="M34 170 C34 140 54 124 92 120 L104 134 C70 140 52 150 50 172 Z" fill="#ffffff" stroke="#a8c8e0" stroke-width="3"/>'
HOOD_SNOW = '<path d="M480 112 C534 98 594 128 594 188 L566 192 C562 162 534 146 500 140 Z" fill="#ffffff" stroke="#a8c8e0" stroke-width="3"/><circle cx="540" cy="130" r="8" fill="#ffffff"/><circle cx="572" cy="156" r="7" fill="#ffffff"/>'
HOOD_WARM = ('<path d="M500 136 C540 142 570 156 570 190" fill="none" stroke="#1a1a20" stroke-width="12" stroke-linecap="round"/>'
             '<path d="M508 140 C536 146 556 156 562 172" fill="none" stroke="#e8f4fc" stroke-width="5" stroke-linecap="round" opacity="0.9"/>'
             '<g fill="#cfe8f8"><circle cx="530" cy="152" r="4"/><circle cx="552" cy="162" r="3"/><circle cx="518" cy="146" r="3"/></g>'
             '<g fill="none" stroke="#a9bfd2" stroke-width="10" stroke-linecap="round" opacity="0.55"><path d="M516 128 C506 104 526 92 514 66"/><path d="M542 134 C532 108 552 94 540 62"/><path d="M566 146 C556 122 576 108 564 80"/></g><g fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.9">'
             '<path d="M516 128 C506 104 526 92 514 66"/><path d="M542 134 C532 108 552 94 540 62"/><path d="M566 146 C556 122 576 108 564 80"/></g>')
def car(id_, color, dark, hood, extra=""):
    return f'''
  <symbol id="{id_}" viewBox="0 0 600 300" overflow="visible">
    <path d="{BODY}" fill="{color}" stroke="{INK}" stroke-width="6"/>
    <path d="M190 80 L250 72 L250 132 L130 132 Z M270 72 L392 72 C412 72 426 84 438 104 L456 132 L270 132 Z" fill="#cfe6f6" stroke="{INK}" stroke-width="4"/>
    <path d="M70 160 L540 160" stroke="{dark}" stroke-width="5"/>
    <rect x="540" y="176" width="26" height="18" rx="4" fill="#fff6c8" stroke="{INK}" stroke-width="3"/>
    <rect x="38" y="176" width="20" height="24" rx="4" fill="#e3243f" stroke="{INK}" stroke-width="3"/>
    {extra}
    <circle cx="150" cy="250" r="44" fill="#1a1a1e" stroke="{INK}" stroke-width="5"/><circle cx="150" cy="250" r="18" fill="#9aa3a8"/>
    <circle cx="470" cy="250" r="44" fill="#1a1a1e" stroke="{INK}" stroke-width="5"/><circle cx="470" cy="250" r="18" fill="#9aa3a8"/>
    <path d="M100 252 C110 236 190 236 200 252 M420 252 C430 236 510 236 520 252" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>
    {ROOF_SNOW}{TRUNK_SNOW}{hood}
  </symbol>'''
dents = ('<path d="M120 190 C140 176 160 200 180 186 M330 180 C350 196 372 172 392 190" fill="none" stroke="#3a4a5a" stroke-width="5"/>'
         '<path d="M40 176 L52 188 L44 196 L56 200" stroke="#15141f" stroke-width="3" fill="none"/><path d="M400 210 L460 214" stroke="#7a5a3a" stroke-width="7" opacity="0.7"/>')
carA = car("carA", "#7a8a9a", "#5a6a7a", HOOD_SNOW, dents)
door = ('<path d="M270 72 L392 72 C412 72 426 84 438 104 L456 132 L270 132 Z" fill="#9ac0dc" stroke="#15141f" stroke-width="4"/>'
        '<g><rect x="200" y="96" width="44" height="34" rx="4" fill="#e3b04b" stroke="#15141f" stroke-width="3"/><rect x="226" y="88" width="40" height="42" rx="4" fill="#c8102e" stroke="#15141f" stroke-width="3"/>'
        '<path d="M208 96 C208 82 236 82 236 96" fill="none" stroke="#15141f" stroke-width="3"/></g>'
        '<path d="M260 70 L220 40 L180 220 L250 250 Z" fill="#2a6a5a" stroke="#15141f" stroke-width="5"/><path d="M228 54 L212 120 L250 128 Z" fill="#cfe6f6" stroke="#15141f" stroke-width="3"/>')
carB = car("carB", "#2f8a6a", "#1f6a4a", HOOD_SNOW, door)
shine = '<path d="M90 150 C200 142 400 142 540 152" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="0.6"/><path d="M200 60 L380 60" stroke="#ffffff" stroke-width="5" opacity="0.5"/>'
carC = car("carC", "#1f3a6a", "#152a4e", HOOD_WARM, shine)

lot = f'''
  <linearGradient id="winterSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dce8f2"/><stop offset="1" stop-color="#f2f6fa"/></linearGradient>
  <linearGradient id="snowGround" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6f9fc"/><stop offset="1" stop-color="#dde8f2"/></linearGradient>
  <symbol id="lot" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="url(#winterSky)"/>
    <path d="M0 520 L180 380 L320 470 L520 320 L720 460 L900 360 L1080 470 L1080 700 L0 700 Z" fill="#c9d8e6"/>
    <path d="M140 420 L180 380 L220 420 Z M480 360 L520 320 L560 360 Z M860 400 L900 360 L940 400 Z" fill="#ffffff"/>
    <!-- lodge with warm windows -->
    <rect x="80" y="600" width="900" height="380" fill="#8a5a34" stroke="{INK}" stroke-width="5"/>
    <path d="M40 610 L530 420 L1020 610 Z" fill="#5a3a24" stroke="{INK}" stroke-width="5"/>
    <path d="M60 600 L530 410 L1000 600 L1000 620 L530 436 L60 620 Z" fill="#ffffff"/>
    <g fill="#ffd58a" stroke="{INK}" stroke-width="4">{"".join(f'<rect x="{x}" y="700" width="140" height="130" rx="6"/>' for x in (130, 320, 640, 820))}</g>
    <rect x="480" y="760" width="120" height="220" fill="#5a3a24" stroke="{INK}" stroke-width="4"/>
    <ellipse cx="530" cy="780" rx="560" ry="200" fill="#ffc870" opacity="0.28" filter="url(#blur)"/>
    <g stroke="#7a4a2a" stroke-width="6">{"".join(f'<line x1="{x}" y1="980" x2="{x}" y2="940"/>' for x in range(100, 1000, 60))}</g>
    <rect x="0" y="960" width="1080" height="960" fill="url(#snowGround)"/>
    <g fill="none" stroke="#c4d6e6" stroke-width="10" stroke-linecap="round">
      <path d="M60 1500 C300 1460 500 1520 800 1480"/><path d="M120 1700 C400 1660 700 1720 1040 1680"/></g>
    <g fill="#ffffff">{"".join(f'<circle cx="{random.uniform(0, 1080):.0f}" cy="{random.uniform(0, 960):.0f}" r="{random.choice([3, 4, 5])}"/>' for _ in range(60))}</g>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + figA + figB + figC + figC2 + headA + carA + carB + carC + lot + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
def place(h, feet): return feet - 1170 * h / 1200
def car_at(cid, x, ground, w):
    h = w / 2
    return f'<ellipse cx="{x + w/2:.0f}" cy="{ground + 6}" rx="{w*0.48:.0f}" ry="{w*0.04:.0f}" fill="#9ab0c8" opacity="0.45"/><use href="#{cid}" x="{x}" y="{ground - 290*h/300:.0f}" width="{w}" height="{h:.0f}"/>'
S = HERE / "scenes"
S.joinpath("01-face.svg").write_text(svg('''  <use href="#lot" width="1080" height="1920"/>
  <circle cx="900" cy="700" r="380" fill="#ffc870" opacity="0.25" filter="url(#blur)"/>
  <use href="#headA" x="-430" y="80" width="1940" height="2037"/>
  <ellipse cx="420" cy="760" rx="560" ry="640" fill="url(#lamp)" opacity="0.3"/>'''))
S.joinpath("02-wide.svg").write_text(svg(f'''  <use href="#lot" width="1080" height="1920"/>
  {car_at("carA", 40, 1150, 300)}{car_at("carB", 330, 1150, 300)}{car_at("carC", 620, 1150, 300)}'''))
def solo(fig, cid):
    fh = 660; w = 400 * fh / 1200
    return svg(f'''  <use href="#lot" width="1080" height="1920"/>
  {car_at(cid, 240, 1030, 670)}
  <use href="#{fig}" x="{175 - w/2:.0f}" y="{place(fh, 1052):.0f}" width="{w:.0f}" height="{fh}"/>''')
S.joinpath("03-a.svg").write_text(solo("figA", "carA"))
S.joinpath("04-b.svg").write_text(solo("figB", "carB"))
S.joinpath("05-c.svg").write_text(solo("figC", "carC"))
def reveal(fig):
    fh = 660; w = 400 * fh / 1200
    return svg(f'''  <use href="#lot" width="1080" height="1920"/>
  {car_at("carC", 200, 1030, 670)}
  <use href="#{fig}" x="{175 - w/2:.0f}" y="{place(fh, 1052):.0f}" width="{w:.0f}" height="{fh}"/>''')
S.joinpath("07-reveal.svg").write_text(reveal("figC2"))
S.joinpath("07-reveal-smile.svg").write_text(reveal("figC"))
L = ['  <use href="#lot" width="1080" height="1920"/>']
for fig, cid, cx in (("figA", "carA", 160), ("figB", "carB", 450), ("figC", "carC", 740)):
    L.append(car_at(cid, cx - 100, 1030, 260))
    fh = 340; w = 400 * fh / 1200
    L.append(f'<use href="#{fig}" x="{cx - 100 - w/2:.0f}" y="{place(fh, 1042):.0f}" width="{w:.0f}" height="{fh}"/>')
S.joinpath("06-lineup.svg").write_text(svg("\n".join(L)))
def hood_panel(cid, y, label_col):
    return (f'<clipPath id="cp{y}"><rect x="40" y="{y}" width="840" height="400" rx="30"/></clipPath>'
            f'<g clip-path="url(#cp{y})"><rect x="40" y="{y}" width="840" height="400" fill="url(#winterSky)"/>'
            f'<svg x="40" y="{y}" width="840" height="400" viewBox="440 62 190 90" preserveAspectRatio="xMidYMid slice"><use href="#{cid}" width="600" height="300"/></svg></g>'
            f'<rect x="40" y="{y}" width="840" height="400" rx="30" fill="none" stroke="{label_col}" stroke-width="10"/>')
S.joinpath("08-split.svg").write_text(svg(f'''  <use href="#lot" width="1080" height="1920"/>
  <rect width="1080" height="1920" fill="#ffffff" opacity="0.35"/>
  {hood_panel("carC", 330, "#ff3c3c")}
  {hood_panel("carA", 750, "#6aa8d8")}'''))

top = [{"text": f"CASE #{CASE}", "x": 175, "y": 190, "size": 46, "color": [255, 214, 64], "pop": False}]
abc = {"text": "A, B or C? 👇", "x": 205, "y": 255, "size": 52, "pop": False}
hook = [{"text": "ONE OF THEM IS LYING", "y": 345, "size": 100, "pop": False},
        {"text": "Answer at the end 👀", "y": 520, "size": 60, "color": [255, 214, 64], "pop": False}]
snow = {"fx": ["snow"], "snow_box": [0, 0, 1080, 1920]}
def lab(L): return {"type": "label", "text": L, "x": 560, "y": 560}
story = {
 "title": f"Case #{CASE}: The Warm Hood", "voice": "am_michael", "speed": 1.18,
 "music": "noir", "music_volume": 0.6, "ambience": "snow", "ambience_volume": 0.12,
 "fade": False, "vignette": 60,
 "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
 "lines": [
  {"at": 0.05, "text": "One of them is lying. Answer at the end.", "caption_y": 1240},
  {"at": 2.2, "text": "It's been snowing for three hours. A gas station was robbed ten minutes ago. All three say their car hasn't moved.", "caption_y": 1250},
  {"at": 9.15, "text": "Who's lying?", "caption_y": 1250},
  {"at": 10.0, "text": "Three…", "say": "Three.", "caption_y": 1250},
  {"at": 10.7, "text": "two…", "say": "Two.", "caption_y": 1250},
  {"at": 11.4, "text": "one…", "say": "One.", "caption_y": 1250},
  {"at": 12.6, "text": "It's C.", "caption_y": 1250},
  {"at": 14.5, "text": "Snow melts on a warm engine. His car was just driven.", "caption_y": 1250},
  {"at": 18.1, "text": "Send this to someone and see if they get it.", "caption_y": 1240}],
 "shots": [
  {"id": "01", "duration": 2.0, "svg": "scenes/01-face.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
   "overlays": top + hook, "sfx": "hit", **snow},
  {"id": "02", "duration": 1.0, "svg": "scenes/02-wide.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.46, 0.5], "c1": [0.46, 0.52], "ease": "out"}, "punch": False,
   "overlays": top + [{"text": "Snowing for 3 hours", "y": 300, "size": 76}, {"text": "Robbery 10 min ago", "y": 395, "size": 76, "color": [255, 214, 64], "start": 0.1}], **snow},
  {"id": "03", "duration": 2.0, "svg": "scenes/03-a.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.47, 0.5], "c1": [0.47, 0.52]}, "punch": False, "overlays": top + [abc, lab("A")], "sfx": "whoosh", **snow},
  {"id": "04", "duration": 2.0, "svg": "scenes/04-b.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.47, 0.5], "c1": [0.47, 0.52]}, "punch": False, "overlays": top + [abc, lab("B")], "sfx": "whoosh", **snow},
  {"id": "05", "duration": 2.0, "svg": "scenes/05-c.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.47, 0.5], "c1": [0.47, 0.52]}, "punch": False, "overlays": top + [abc, lab("C")], "sfx": "whoosh", **snow},
  {"id": "06", "duration": 3.0, "svg": "scenes/06-lineup.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.46, 0.55], "c1": [0.46, 0.56], "ease": "linear"}, "punch": False,
   "overlays": top + [abc, {"text": "Who's lying? 👇", "y": 320, "size": 72, "pop": False},
                      {"type": "label", "text": "A", "x": 160, "y": 640, "size": 80}, {"type": "label", "text": "B", "x": 450, "y": 640, "size": 80}, {"type": "label", "text": "C", "x": 740, "y": 640, "size": 80}],
   "countdown": {"at": 1.0, "from": 3, "step": 0.7, "x": 470, "y": 470, "size": 170}, "sfx": "hit", **snow},
  {"id": "07a", "duration": 0.6, "svg": "scenes/07-reveal-smile.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.47, 0.5], "c1": [0.5, 0.5], "ease": "out"}, "punch": False, "sfx": "whoosh", **snow},
  {"id": "07b", "duration": 2.4, "svg": "scenes/07-reveal.svg", "motion": {"z0": 1.05, "z1": 1.05, "c0": [0.5, 0.5], "c1": [0.5, 0.5], "ease": "linear"}, "punch": False,
   "overlays": [{"type": "circle", "x": 798, "y": 838, "rx": 108, "ry": 92, "start": 0.0, "draw": 0.4, "width": 14},
                {"text": "C", "x": 470, "y": 380, "size": 220, "color": [255, 60, 60]}],
   "sfx": [{"name": "ding", "at": 0.0}, {"name": "hit", "at": 0.0}], **snow},
  {"id": "08", "duration": 3.0, "svg": "scenes/08-split.svg", "motion": {"z0": 1.0, "z1": 1.04, "c0": [0.42, 0.45], "c1": [0.42, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"text": "Snow melts on a", "y": 210, "size": 64}, {"text": "WARM engine 🔥", "y": 290, "size": 76, "color": [255, 92, 60]},
                {"text": "C 🔥", "x": 140, "y": 395, "size": 64, "color": [255, 92, 60]}, {"text": "A ❄️", "x": 140, "y": 815, "size": 64, "color": [150, 200, 240]}], **snow},
  {"id": "09", "duration": 2.5, "image_of": "01", "motion": {"z0": 1.05, "z1": 1.0, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
   "overlays": top + [{"text": "Send this to someone", "y": 300, "size": 68, "end": 2.2},
                      {"text": "and see if they get it 😈", "y": 385, "size": 64, "color": [255, 214, 64], "end": 2.2},
                      {"text": "Follow for tomorrow's case 🔍", "y": 500, "size": 54, "start": 0.5, "end": 2.2}]
              + [dict(h, start=2.2) for h in hook], "sfx": "whoosh", **snow}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
