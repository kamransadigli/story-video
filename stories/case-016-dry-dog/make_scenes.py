"""Case #016 The Dry Dog: scenes + two story files (Instagram / YouTube endings)."""
import json, math, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASE = "016"
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
random.seed(16)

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
def shoe(x, flip, color):
    s = -1 if flip else 1
    return f'<g transform="translate({x} 1170) scale({s} 1)"><path d="M-24 -40 L20 -40 C54 -34 80 -22 84 -6 L84 0 L-26 0 Z" fill="{color}" stroke="{INK}" stroke-width="5"/></g>'
def drops(pts, r=6):
    return "".join(f'<path d="M{x} {y} C{x+r*0.6} {y+r*1.6} {x+r} {y+r*2.4} {x} {y+r*3} C{x-r} {y+r*2.4} {x-r*0.6} {y+r*1.6} {x} {y} Z" fill="#bfe6ff" stroke="#5a8ab0" stroke-width="2"/>' for x, y in pts)
def wetsheen(x0, x1, y0, y1, n=8):
    return "".join(f'<path d="M{random.uniform(x0, x1):.0f} {random.uniform(y0, y1):.0f} l0 {random.uniform(20, 50):.0f}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.55"/>' for _ in range(n))
def figure(id_, fc, torso, legs, shoes, front=""):
    return f'''
  <symbol id="{id_}" viewBox="0 0 400 1200" overflow="visible">
    <ellipse cx="200" cy="1176" rx="140" ry="14" fill="#000" opacity="0.2"/>
    {legs}{shoes}{torso}{fc}{front}
  </symbol>'''
LEASH_HAND = (316, 660)

# A: tall man, yellow raincoat with hood up, dripping
faceA = face("#e0a87c", "#c88e64", "",
    f'<path d="M100 170 C92 60 150 18 200 18 C250 18 308 60 300 170 C290 120 260 96 200 96 C140 96 110 120 100 170 Z" fill="#ffd34a" stroke="{INK}" stroke-width="5"/>',
    '<ellipse cx="170" cy="146" rx="15" ry="11" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="146" rx="15" ry="11" fill="#fff" stroke="#15141f" stroke-width="3"/><circle cx="171" cy="147" r="6" fill="#3a2a1a"/><circle cx="231" cy="147" r="6" fill="#3a2a1a"/>',
    '<path d="M180 204 C192 210 208 210 220 204" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>',
    drops([(116, 180), (286, 186), (240, 230)]))
torsoA = f'''<path d="M84 300 C84 256 126 238 166 236 L234 236 C274 238 316 256 316 300 L334 800 L66 800 Z" fill="#ffd34a" stroke="{INK}" stroke-width="5"/>
    <path d="M200 300 L200 800" stroke="{INK}" stroke-width="4"/>
    {wetsheen(90, 310, 320, 760, 12)}
    {arm("M88 300 C66 420 66 540 80 640", "#ffd34a")}{arm("M312 300 C334 420 334 540 316 640", "#ffd34a")}
    <circle cx="80" cy="660" r="24" fill="#e0a87c" stroke="{INK}" stroke-width="4"/><circle cx="316" cy="660" r="24" fill="#e0a87c" stroke="{INK}" stroke-width="4"/>
    {drops([(70, 820), (330, 830), (200, 810)])}'''
legsA = f'<path d="M140 790 L146 1130 L192 1130 L196 800 Z M260 790 L254 1130 L208 1130 L204 800 Z" fill="#3a4452" stroke="{INK}" stroke-width="5"/>'
figA = figure("figA", faceA, torsoA, legsA, shoe(168, True, "#2a5c3a") + shoe(232, False, "#2a5c3a"))

# B: shady man, leather jacket, sunglasses, WET hair (drips)
shades = (f'<path d="M136 128 L192 128 C194 150 184 166 164 166 C144 166 134 150 136 128 Z" fill="#141418" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M208 128 L264 128 C266 150 256 166 236 166 C216 166 206 150 208 128 Z" fill="#141418" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M192 134 L208 134" stroke="{INK}" stroke-width="5"/><path d="M146 136 L172 136 M218 136 L244 136" stroke="#7a8aa0" stroke-width="5" stroke-linecap="round"/>'
          + "".join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="6" fill="#dff4ff" stroke="#9ac4dc" stroke-width="1.5"/>' for x, y in [(160, 142), (230, 150), (248, 138)]))
wet_hair = ('<path d="M120 124 C112 50 164 26 210 30 C262 34 294 64 280 126 L270 110 L262 140 L250 104 L238 132 L226 98 L212 126 L198 96 L186 124 L172 96 L160 128 L146 100 L134 136 Z" fill="#141216" stroke="#15141f" stroke-width="4"/>'
            '<path d="M150 50 C186 36 236 38 262 58" fill="none" stroke="#6a7a90" stroke-width="7" stroke-linecap="round"/>' + drops([(138, 140), (264, 150), (200, 104)], 5))
stubble = '<g fill="#3a2a1a" opacity="0.5">' + "".join(f'<circle cx="{x}" cy="{y}" r="2.4"/>' for x, y in [(150, 190), (162, 204), (176, 214), (190, 220), (210, 220), (224, 214), (238, 204), (250, 190), (200, 226)]) + "</g>"
faceB = face("#c99068", "#b07a52", "", wet_hair, shades, '<path d="M174 204 C192 210 212 206 230 194" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>', stubble)
torsoB = f'''<path d="M88 300 C88 258 128 240 168 238 L232 238 C272 240 312 258 312 300 L322 720 L78 720 Z" fill="#1e1c22" stroke="{INK}" stroke-width="5"/>
    <path d="M168 238 L200 330 L232 238 Z" fill="#c99068" stroke="{INK}" stroke-width="4"/>
    <path d="M168 238 L200 400 L130 300 Z M232 238 L200 400 L270 300 Z" fill="#2c2a32" stroke="{INK}" stroke-width="4"/>
    {wetsheen(100, 300, 320, 680, 9)}
    {arm("M92 300 C70 420 70 540 84 640", "#1e1c22")}{arm("M308 300 C330 420 330 540 316 640", "#1e1c22")}
    <circle cx="84" cy="660" r="24" fill="#c99068" stroke="{INK}" stroke-width="4"/><circle cx="316" cy="660" r="24" fill="#c99068" stroke="{INK}" stroke-width="4"/>
    <path d="M160 250 C180 300 220 300 240 250" fill="none" stroke="#e3b04b" stroke-width="8"/>'''
legsB = f'<path d="M132 710 L140 1130 L190 1130 L198 730 Z M268 710 L260 1130 L210 1130 L202 730 Z" fill="#2a3442" stroke="{INK}" stroke-width="5"/>'
figB = figure("figB", faceB, torsoB, legsB, shoe(168, True, "#3a2a1e") + shoe(232, False, "#3a2a1e"))

# C: sweet elderly lady, smiling, raincoat + rain hat DRIPPING wet
faceC = face("#f0c9a6", "#dcb08c",
    '<path d="M118 200 C104 150 110 110 130 104 L270 104 C290 110 296 150 282 200 C290 230 280 250 262 254 L138 254 C120 250 110 230 118 200 Z" fill="#e8e8e8" stroke="#15141f" stroke-width="4"/>',
    f'''<path d="M86 104 C120 84 280 84 314 104 C304 118 96 118 86 104 Z" fill="#2a6a9a" stroke="{INK}" stroke-width="5"/>
    <path d="M126 100 C126 46 160 28 200 28 C240 28 274 46 274 100 Z" fill="#3a7ab0" stroke="{INK}" stroke-width="5"/>
    {wetsheen(140, 260, 40, 80, 4)}''',
    '<path d="M152 150 C160 140 178 140 186 150" fill="none" stroke="#15141f" stroke-width="6" stroke-linecap="round"/><path d="M214 150 C222 140 240 140 248 150" fill="none" stroke="#15141f" stroke-width="6" stroke-linecap="round"/>'
    '<circle cx="170" cy="150" r="26" fill="none" stroke="#7a5a2a" stroke-width="4"/><circle cx="230" cy="150" r="26" fill="none" stroke="#7a5a2a" stroke-width="4"/><path d="M196 150 L204 150" stroke="#7a5a2a" stroke-width="4"/>',
    '<path d="M168 198 C184 218 216 218 232 198" fill="none" stroke="#a8465a" stroke-width="6" stroke-linecap="round"/>',
    '<ellipse cx="146" cy="180" rx="15" ry="9" fill="#e88a8a" opacity="0.45"/><ellipse cx="254" cy="180" rx="15" ry="9" fill="#e88a8a" opacity="0.45"/>' + drops([(90, 112), (308, 114), (104, 130), (296, 136)], 6))
torsoC = f'''<path d="M100 300 C100 258 136 240 170 238 L230 238 C264 240 300 258 300 300 L330 820 L70 820 Z" fill="#3a7ab0" stroke="{INK}" stroke-width="5"/>
    <g fill="#e3b04b"><circle cx="200" cy="400" r="8"/><circle cx="200" cy="500" r="8"/><circle cx="200" cy="600" r="8"/></g>
    {wetsheen(110, 300, 320, 780, 14)}
    {arm("M96 300 C72 420 74 540 88 640", "#3a7ab0")}{arm("M304 300 C328 420 330 540 316 640", "#3a7ab0")}
    <circle cx="88" cy="660" r="22" fill="#f0c9a6" stroke="{INK}" stroke-width="4"/><circle cx="316" cy="660" r="22" fill="#f0c9a6" stroke="{INK}" stroke-width="4"/>
    {drops([(80, 830), (320, 840), (200, 836), (140, 846)])}'''
legsC = f'<path d="M150 810 L158 1130 L188 1130 L192 810 Z M250 810 L242 1130 L212 1130 L208 810 Z" fill="#f0c9a6" stroke="{INK}" stroke-width="4"/>'
figC = figure("figC", faceC, torsoC, legsC, shoe(172, True, "#c8102e") + shoe(228, False, "#c8102e"))

headB = f'''
  <symbol id="headB" viewBox="0 0 400 420" overflow="visible">
    <path d="M88 300 C88 268 128 250 168 248 L232 248 C272 250 312 268 312 300 L330 420 L70 420 Z" fill="#1e1c22" stroke="{INK}" stroke-width="5"/>
    <path d="M168 248 L200 330 L232 248 Z" fill="#c99068" stroke="{INK}" stroke-width="4"/>
    <path d="M160 260 C180 310 220 310 240 260" fill="none" stroke="#e3b04b" stroke-width="8"/>
    {faceB}
  </symbol>'''

# ---- dogs (viewBox 400x300, feet at y~290, head on the left facing owner) ----
retriever = f'''<symbol id="dogA" viewBox="0 0 400 300" overflow="visible">
    <ellipse cx="200" cy="292" rx="170" ry="12" fill="#000" opacity="0.2"/>
    <path d="M90 120 C110 90 300 90 330 120 C350 150 340 200 320 210 L300 290 L276 290 L270 220 L150 220 L140 290 L116 290 L110 200 C90 180 80 150 90 120 Z" fill="#c8963a" stroke="{INK}" stroke-width="5"/>
    <!-- flattened wet fur clumps -->
    <g stroke="#8a6224" stroke-width="5" fill="none">{"".join(f'<path d="M{x} 110 L{x - 4} 150 L{x + 2} 190"/>' for x in range(130, 320, 22))}</g>
    <path d="M330 130 C370 120 380 90 374 70" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><path d="M330 130 C370 120 380 90 374 70" fill="none" stroke="#c8963a" stroke-width="10" stroke-linecap="round"/>
    <ellipse cx="80" cy="96" rx="58" ry="50" fill="#c8963a" stroke="{INK}" stroke-width="5"/>
    <path d="M40 70 C20 90 22 140 44 150 C56 130 58 100 50 80 Z" fill="#a87a2a" stroke="{INK}" stroke-width="4"/>
    <ellipse cx="30" cy="110" rx="26" ry="20" fill="#d8a64a" stroke="{INK}" stroke-width="4"/><ellipse cx="12" cy="104" rx="9" ry="7" fill="{INK}"/>
    <circle cx="70" cy="86" r="7" fill="{INK}"/>
    <!-- muddy paws -->
    <g fill="#5a3a1e"><rect x="114" y="270" width="30" height="22" rx="6"/><rect x="274" y="270" width="30" height="22" rx="6"/><ellipse cx="160" cy="226" rx="14" ry="6"/></g>
    {drops([(150, 222), (200, 224), (250, 222), (300, 214), (46, 150), (96, 146)], 5)}
  </symbol>'''
spray = "".join(f'<circle cx="{200 + r*math.cos(a):.0f}" cy="{150 + r*0.7*math.sin(a):.0f}" r="{random.uniform(4, 8):.1f}" fill="#bfe6ff" stroke="#5a8ab0" stroke-width="2"/>' for a, r in [(random.uniform(0, 2*math.pi), random.uniform(170, 230)) for _ in range(34)])
bulldog = f'''<symbol id="dogB" viewBox="0 0 400 300" overflow="visible">
    <ellipse cx="200" cy="292" rx="150" ry="12" fill="#000" opacity="0.2"/>
    <path d="M110 140 C120 100 290 100 310 140 C330 170 320 220 300 230 L292 290 L266 290 L260 240 L150 240 L144 290 L118 290 L112 230 C96 210 94 170 110 140 Z" fill="#2a2a30" stroke="{INK}" stroke-width="5"/>
    <g stroke="#6a7a90" stroke-width="4" fill="none" opacity="0.8"><path d="M140 140 l-8 -20 M180 130 l0 -22 M220 130 l6 -22 M260 136 l10 -18 M290 150 l16 -14"/></g>
    <ellipse cx="96" cy="140" rx="66" ry="58" fill="#2a2a30" stroke="{INK}" stroke-width="5"/>
    <path d="M44 100 L30 70 L70 92 Z M140 96 L160 66 L130 86 Z" fill="#2a2a30" stroke="{INK}" stroke-width="4"/>
    <ellipse cx="80" cy="168" rx="38" ry="22" fill="#4a4a52" stroke="{INK}" stroke-width="4"/><ellipse cx="72" cy="156" rx="12" ry="8" fill="{INK}"/>
    <circle cx="70" cy="128" r="8" fill="#fff"/><circle cx="114" cy="128" r="8" fill="#fff"/><circle cx="70" cy="128" r="4" fill="{INK}"/><circle cx="114" cy="128" r="4" fill="{INK}"/>
    <path d="M300 150 C330 140 336 120 330 106" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
    {spray}
    <g fill="none" stroke="#9ac4dc" stroke-width="6" stroke-linecap="round" opacity="0.9"><path d="M20 150 C0 170 0 200 20 220 M380 140 C400 160 400 190 380 210 M60 60 C80 40 120 40 140 60"/></g>
  </symbol>'''
puffs = lambda pts, r: "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' for x, y in pts)
poodle = f'''<symbol id="dogC" viewBox="0 0 400 300" overflow="visible">
    <ellipse cx="200" cy="292" rx="120" ry="10" fill="#000" opacity="0.2"/>
    <g stroke="{INK}" stroke-width="4"><rect x="150" y="190" width="18" height="90" fill="#f4f1ea"/><rect x="240" y="190" width="18" height="90" fill="#f4f1ea"/></g>
    {puffs([(159, 280), (249, 280)], 18)}
    <!-- big DRY fluffy body made of clean round puffs -->
    {puffs([(170, 170), (205, 160), (240, 170), (190, 196), (228, 196), (160, 196), (250, 192)], 32)}
    {puffs([(282, 150)], 22)}<path d="M270 150 C286 130 290 110 284 96" fill="none" stroke="{INK}" stroke-width="10"/>{puffs([(286, 92)], 16)}
    <rect x="118" y="120" width="40" height="70" fill="#f4f1ea" stroke="{INK}" stroke-width="4"/>
    {puffs([(132, 92), (112, 104), (152, 104), (132, 70)], 26)}
    <ellipse cx="100" cy="124" rx="30" ry="18" fill="#f4f1ea" stroke="{INK}" stroke-width="4"/><ellipse cx="76" cy="120" rx="8" ry="6" fill="{INK}"/>
    <circle cx="118" cy="104" r="6" fill="{INK}"/>
    {puffs([(156, 120), (160, 140)], 18)}
    <path d="M118 100 C124 96 132 96 138 100" fill="none" stroke="{INK}" stroke-width="3"/>
    <rect x="128" y="150" width="34" height="12" rx="5" fill="#e3243f" stroke="{INK}" stroke-width="3"/>
  </symbol>'''

street = f'''
  <linearGradient id="greySky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6ecf2"/><stop offset="1" stop-color="#cdd6de"/></linearGradient>
  <linearGradient id="wetWalk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a96a2"/><stop offset="1" stop-color="#6a7682"/></linearGradient>
  <symbol id="street" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="url(#greySky)"/>
    <!-- bakery facade -->
    <rect x="-20" y="260" width="1120" height="800" fill="#e8c89a" stroke="{INK}" stroke-width="5"/>
    <path d="M-20 260 L1100 260 L1100 330 L-20 330 Z" fill="#c8102e"/>
    <g fill="#ffffff">{"".join(f'<path d="M{x} 330 L{x+60} 330 L{x+30} 380 Z"/>' for x in range(-20, 1100, 120))}</g>
    <path d="M-20 330 L1100 330 L1100 400 L-20 400 Z" fill="#c8102e" opacity="0.0"/>
    <rect x="80" y="460" width="560" height="420" rx="10" fill="#ffe2a6" stroke="{INK}" stroke-width="6"/>
    <g fill="#c8843a" stroke="{INK}" stroke-width="3"><ellipse cx="200" cy="820" rx="60" ry="26"/><ellipse cx="330" cy="830" rx="54" ry="24"/><path d="M430 840 C440 790 540 790 550 840 Z"/></g>
    <text x="360" y="580" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="84" fill="#c8102e">BAKERY</text>
    <ellipse cx="360" cy="680" rx="520" ry="320" fill="#ffd58a" opacity="0.3" filter="url(#blur)"/>
    <rect x="720" y="460" width="200" height="600" fill="#7a4a2a" stroke="{INK}" stroke-width="5"/>
    <rect x="740" y="490" width="160" height="180" fill="#ffe2a6" stroke="{INK}" stroke-width="4"/>
    <!-- wet sidewalk -->
    <rect x="0" y="1060" width="1080" height="860" fill="url(#wetWalk)"/>
    <g stroke="#5a6672" stroke-width="5">{"".join(f'<line x1="{x}" y1="1060" x2="{x - 80}" y2="1920"/>' for x in range(160, 1200, 220))}</g>
    {"".join(f'<path d="M{random.uniform(40, 1040):.0f} {random.uniform(1100, 1800):.0f} l0 {random.uniform(40, 110):.0f}" stroke="{random.choice(["#ffd58a", "#ff6a5a", "#e8f0f6", "#e8f0f6"])}" stroke-width="6" opacity="0.45" stroke-linecap="round"/>' for _ in range(22))}
    {"".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*0.22:.0f}" fill="#9aa8b6" opacity="0.8"/><ellipse cx="{x}" cy="{y}" rx="{rx*0.5:.0f}" ry="{rx*0.11:.0f}" fill="none" stroke="#e0ecf4" stroke-width="3"/>' for x, y, rx in [(160, 1200, 110), (720, 1260, 130), (420, 1480, 120), (860, 1600, 90), (220, 1700, 130)])}
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + figA + figB + figC + headB + retriever + bulldog + poodle + street + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
def place(h, feet): return feet - 1170 * h / 1200
S = HERE / "scenes"
S.joinpath("01-face.svg").write_text(svg('''  <use href="#street" width="1080" height="1920"/>
  <circle cx="300" cy="640" r="380" fill="#ffc870" opacity="0.25" filter="url(#blur)"/>
  <use href="#headB" x="-430" y="80" width="1940" height="2037"/>
  <ellipse cx="420" cy="760" rx="560" ry="640" fill="url(#lamp)" opacity="0.3"/>'''))
S.joinpath("02-bakery.svg").write_text(svg('  <use href="#street" width="1080" height="1920"/>'))
def leash(hx, hy, dx, dy):
    return f'<path d="M{hx} {hy} C{(hx+dx)/2:.0f} {max(hy, dy) + 40} {(hx+dx)/2:.0f} {max(hy, dy) + 40} {dx} {dy}" fill="none" stroke="#c8102e" stroke-width="6"/>'
def solo(fig, dog, dog_w):
    fh = 900; w = 400 * fh / 1200; fx = 250 - w/2; fy = place(fh, 1060)
    k = fh / 1200; hx, hy = fx + LEASH_HAND[0] * k, fy + LEASH_HAND[1] * k
    dh = dog_w * 0.75; dx = 900 - dog_w; dy = 1060 - dh * 290 / 300
    return svg(f'''  <use href="#street" width="1080" height="1920"/>
  <use href="#{fig}" x="{fx:.0f}" y="{fy:.0f}" width="{w:.0f}" height="{fh}"/>
  {leash(hx, hy, dx + dog_w * 0.3, dy + dh * 0.45)}
  <use href="#{dog}" x="{dx}" y="{dy:.0f}" width="{dog_w}" height="{dh:.0f}"/>''')
S.joinpath("03-a.svg").write_text(solo("figA", "dogA", 520))
S.joinpath("04-b.svg").write_text(solo("figB", "dogB", 470))
S.joinpath("05-c.svg").write_text(solo("figC", "dogC", 460))
L = ['  <use href="#street" width="1080" height="1920"/>']
for fig, dog, cx, dw in (("figA", "dogA", 130, 200), ("figB", "dogB", 420, 190), ("figC", "dogC", 700, 190)):
    fh = 520; w = 400 * fh / 1200; fx = cx - 50 - w/2; fy = place(fh, 1040)
    k = fh / 1200; hx, hy = fx + LEASH_HAND[0] * k, fy + LEASH_HAND[1] * k
    dh = dw * 0.75; dx = cx + 10; dy = 1040 - dh * 290 / 300
    L.append(f'<use href="#{fig}" x="{fx:.0f}" y="{fy:.0f}" width="{w:.0f}" height="{fh}"/>')
    L.append(leash(hx, hy, dx + dw * 0.3, dy + dh * 0.45))
    L.append(f'<use href="#{dog}" x="{dx:.0f}" y="{dy:.0f}" width="{dw}" height="{dh:.0f}"/>')
S.joinpath("06-lineup.svg").write_text(svg("\n".join(L)))

def story(ending_line, ending_text):
    top = [{"text": f"CASE #{CASE}", "x": 175, "y": 190, "size": 46, "color": [255, 214, 64], "pop": False}]
    abc = {"text": "A, B or C? 👇", "x": 205, "y": 255, "size": 52, "pop": False}
    hook = {"text": "ONE OF THEM IS LYING", "y": 345, "size": 100, "pop": False}
    rain = {"fx": ["rain"]}
    def lab(L): return {"type": "label", "text": L, "x": 720, "y": 470}
    return {
     "title": f"Case #{CASE}: The Dry Dog", "voice": "am_michael", "speed": 1.18,
     "music": "noir", "music_volume": 0.6, "ambience": "rain_lot", "ambience_volume": 0.15,
     "fade": False, "vignette": 60,
     "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
     "lines": [
      {"at": 0.05, "text": "One of them is lying. Most people get this wrong.", "caption_y": 1230},
      {"at": 2.62, "text": "It's been raining for two hours. The bakery was robbed thirty minutes ago. All three say they were out walking their dog.", "caption_y": 1250},
      {"at": 9.4, "text": f"Who's lying? Send this to someone who'll get it wrong. {ending_line}", "caption_y": 1250}],
     "shots": [
      {"id": "01", "duration": 2.0, "svg": "scenes/01-face.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
       "overlays": top + [hook], "sfx": "hit", **rain},
      {"id": "02", "duration": 1.0, "svg": "scenes/02-bakery.svg", "motion": {"z0": 1.0, "z1": 1.08, "c0": [0.4, 0.36], "c1": [0.4, 0.36], "ease": "out"}, "punch": False,
       "overlays": top + [{"text": "Raining for 2 hours", "y": 980, "size": 72}, {"text": "Robbed 30 min ago", "y": 1070, "size": 72, "color": [255, 214, 64], "start": 0.1}],
       "sfx": [{"name": "bell", "at": 0.0}], **rain},
      {"id": "03", "duration": 2.0, "svg": "scenes/03-a.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.45, 0.48], "c1": [0.45, 0.5]}, "punch": False, "overlays": top + [abc, lab("A")], "sfx": "whoosh", **rain},
      {"id": "04", "duration": 2.0, "svg": "scenes/04-b.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.45, 0.48], "c1": [0.45, 0.5]}, "punch": False, "fx": ["rain", "sway"],
       "overlays": top + [abc, lab("B")], "sfx": [{"name": "bark", "at": 0.0}]},
      {"id": "05", "duration": 2.0, "svg": "scenes/05-c.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.45, 0.48], "c1": [0.45, 0.5]}, "punch": False, "overlays": top + [abc, lab("C")], "sfx": "whoosh", **rain},
      {"id": "06", "duration": 2.0, "svg": "scenes/06-lineup.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.45, 0.48], "c1": [0.45, 0.49], "ease": "linear"}, "punch": False,
       "overlays": top + [abc, {"text": "Who's lying? 👇", "y": 350, "size": 84, "pop": False},
                          {"type": "label", "text": "A", "x": 160, "y": 470, "size": 80}, {"type": "label", "text": "B", "x": 450, "y": 470, "size": 80}, {"type": "label", "text": "C", "x": 730, "y": 470, "size": 80}],
       "sfx": "hit", **rain},
      {"id": "07", "duration": 3.3, "image_of": "01", "motion": {"z0": 1.05, "z1": 1.0, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
       "overlays": top + [{"text": "Send this to someone", "y": 290, "size": 70, "end": 3.0},
                          {"text": "who'll get it wrong 😈", "y": 375, "size": 70, "color": [255, 214, 64], "end": 3.0},
                          {"text": ending_text[0], "y": 480, "size": 60, "start": 0.6, "end": 3.0},
                          {"text": ending_text[1], "y": 555, "size": 60, "start": 0.6, "end": 3.0},
                          dict(hook, start=3.0)], "sfx": "whoosh", **rain}]}
(HERE / "story.json").write_text(json.dumps(story("Answer in my Story tomorrow.", ["✅ Answer in my Story", "tomorrow"]), indent=2, ensure_ascii=False))
(HERE / "story-youtube.json").write_text(json.dumps(story("Answer in the comments tomorrow.", ["✅ Answer in the", "comments tomorrow"]), indent=2, ensure_ascii=False))
print("ok")
