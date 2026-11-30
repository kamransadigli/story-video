"""Case #014 The Newspapers: scenes + two story files (Instagram / YouTube endings)."""
import json, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASE = "014"
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
random.seed(14)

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
    return f'''<g transform="translate({x} 1170) scale({s} 1)"><path d="M-24 -40 L20 -40 C54 -34 80 -22 84 -6 L84 0 L-26 0 Z" fill="{color}" stroke="{INK}" stroke-width="5"/></g>'''
def figure(id_, fc, torso, legs, shoes, front=""):
    return f'''
  <symbol id="{id_}" viewBox="0 0 400 1200" overflow="visible">
    <ellipse cx="200" cy="1176" rx="140" ry="14" fill="#000" opacity="0.2"/>
    {legs}{shoes}{torso}{fc}{front}
  </symbol>'''

# A (thief): friendly smiling woman, suitcase with a bright airport tag
faceA = face("#f0c49b", "#dcab82",
    '<path d="M108 160 C94 60 150 28 204 28 C262 30 310 64 294 160 C304 214 290 244 264 252 L140 252 C114 244 98 214 108 160 Z" fill="#e0a23a" stroke="#15141f" stroke-width="5"/>',
    '<path d="M124 130 C120 62 168 44 212 46 C254 48 282 72 276 130 C264 96 238 84 210 86 C186 102 150 110 124 130 Z" fill="#e0a23a" stroke="#15141f" stroke-width="4"/>',
    '<path d="M154 148 C162 138 180 138 188 148" fill="none" stroke="#15141f" stroke-width="6" stroke-linecap="round"/><path d="M212 148 C220 138 238 138 246 148" fill="none" stroke="#15141f" stroke-width="6" stroke-linecap="round"/>',
    '<path d="M166 194 C184 222 216 222 234 194 Z" fill="#fff" stroke="#15141f" stroke-width="4"/>',
    '<ellipse cx="148" cy="176" rx="15" ry="9" fill="#e88a8a" opacity="0.45"/><ellipse cx="252" cy="176" rx="15" ry="9" fill="#e88a8a" opacity="0.45"/>')
torsoA = f'''<path d="M100 300 C100 258 136 240 170 238 L230 238 C264 240 300 258 300 300 L322 780 L78 780 Z" fill="#2fa38a" stroke="{INK}" stroke-width="5"/>
    <path d="M170 238 C180 280 220 280 230 238" fill="#f0c49b" stroke="{INK}" stroke-width="4"/>
    {arm("M96 300 C72 420 74 540 88 640", "#2fa38a")}<circle cx="88" cy="660" r="22" fill="#f0c49b" stroke="{INK}" stroke-width="4"/>
    {arm("M304 300 C330 420 336 520 340 600", "#2fa38a")}<circle cx="340" cy="620" r="22" fill="#f0c49b" stroke="{INK}" stroke-width="4"/>'''
legsA = f'<path d="M150 770 L158 1130 L188 1130 L192 770 Z M250 770 L242 1130 L212 1130 L208 770 Z" fill="#f0c49b" stroke="{INK}" stroke-width="4"/>'
suitA = f'''<g><path d="M330 620 L340 700" stroke="{INK}" stroke-width="10"/><rect x="250" y="690" width="190" height="380" rx="24" fill="#e3243f" stroke="{INK}" stroke-width="6"/>
    <path d="M280 720 L280 1040 M410 720 L410 1040" stroke="#a30d23" stroke-width="6"/>
    <circle cx="280" cy="1086" r="16" fill="{INK}"/><circle cx="410" cy="1086" r="16" fill="{INK}"/>
    <path d="M300 730 C280 760 290 800 300 820" fill="none" stroke="{INK}" stroke-width="4"/>
    <g transform="rotate(-14 300 860)"><rect x="262" y="820" width="86" height="110" rx="8" fill="#ffd34a" stroke="{INK}" stroke-width="4"/>
    <text x="305" y="866" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="30" fill="{INK}">LHR</text>
    <rect x="272" y="880" width="66" height="10" fill="{INK}"/><rect x="272" y="896" width="50" height="6" fill="{INK}"/></g></g>'''
figA = figure("figA", faceA, torsoA, legsA, shoe(172, True, "#c8102e") + shoe(228, False, "#c8102e"), front=suitA)

# B (red herring): shady man, sunglasses, leather jacket, battered suitcase
shades = (f'<path d="M136 128 L192 128 C194 150 184 166 164 166 C144 166 134 150 136 128 Z" fill="#141418" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M208 128 L264 128 C266 150 256 166 236 166 C216 166 206 150 208 128 Z" fill="#141418" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M192 134 L208 134" stroke="{INK}" stroke-width="5"/><path d="M146 136 L172 136 M218 136 L244 136" stroke="#7a8aa0" stroke-width="5" stroke-linecap="round"/>')
stubble = '<g fill="#3a2a1a" opacity="0.5">' + "".join(f'<circle cx="{x}" cy="{y}" r="2.4"/>' for x, y in [(150, 190), (162, 204), (176, 214), (190, 220), (210, 220), (224, 214), (238, 204), (250, 190), (200, 226)]) + "</g>"
faceB = face("#c99068", "#b07a52", "",
    '<path d="M122 112 C118 44 168 26 210 30 C262 34 292 64 278 118 C260 82 228 70 196 74 C166 76 140 90 122 112 Z" fill="#141216" stroke="#15141f" stroke-width="4"/>',
    shades, '<path d="M174 204 C192 210 212 206 230 194" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>', stubble)
torsoB = f'''<path d="M88 300 C88 258 128 240 168 238 L232 238 C272 240 312 258 312 300 L322 720 L78 720 Z" fill="#1e1c22" stroke="{INK}" stroke-width="5"/>
    <path d="M168 238 L200 330 L232 238 Z" fill="#c99068" stroke="{INK}" stroke-width="4"/>
    <path d="M168 238 L200 400 L130 300 Z M232 238 L200 400 L270 300 Z" fill="#2c2a32" stroke="{INK}" stroke-width="4"/>
    {arm("M92 300 C70 420 70 540 84 640", "#1e1c22")}{arm("M308 300 C330 420 336 520 340 600", "#1e1c22")}
    <circle cx="84" cy="660" r="24" fill="#c99068" stroke="{INK}" stroke-width="4"/><circle cx="340" cy="620" r="24" fill="#c99068" stroke="{INK}" stroke-width="4"/>
    <path d="M160 250 C180 300 220 300 240 250" fill="none" stroke="#e3b04b" stroke-width="8"/>'''
legsB = f'<path d="M132 710 L140 1130 L190 1130 L198 730 Z M268 710 L260 1130 L210 1130 L202 730 Z" fill="#2a3442" stroke="{INK}" stroke-width="5"/>'
suitB = f'''<g><path d="M340 620 L340 700" stroke="{INK}" stroke-width="10"/><rect x="250" y="690" width="190" height="380" rx="12" fill="#7a5a3a" stroke="{INK}" stroke-width="6"/>
    <path d="M270 740 C300 760 320 730 350 760 M300 900 C330 880 360 920 400 900" fill="none" stroke="#4a3420" stroke-width="5"/>
    <rect x="300" y="960" width="60" height="40" fill="#9a8a6a" stroke="{INK}" stroke-width="3" transform="rotate(8 330 980)"/>
    <circle cx="280" cy="1086" r="16" fill="{INK}"/><circle cx="410" cy="1086" r="16" fill="{INK}"/></g>'''
figB = figure("figB", faceB, torsoB, legsB, shoe(168, True, "#3a2a1e") + shoe(232, False, "#3a2a1e"), front=suitB)

# C (red herring): nervous sweating man holding a travel pillow
sweat = "".join(f'<path d="M{x} {y} C{x+6} {y+14} {x+10} {y+22} {x+2} {y+28} C{x-6} {y+30} {x-10} {y+20} {x} {y} Z" fill="#9fdcff" stroke="#15141f" stroke-width="2.5"/>' for x, y in [(126, 100), (274, 106), (246, 64), (150, 70)])
faceC = face("#d9a87e", "#c08e66", "",
    '<path d="M124 120 C112 52 160 32 204 34 C254 36 290 60 278 122 C266 90 238 80 202 82 C172 82 142 94 124 120 Z" fill="#6a4a2a" stroke="#15141f" stroke-width="4"/>',
    '<ellipse cx="170" cy="146" rx="19" ry="17" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="146" rx="19" ry="17" fill="#fff" stroke="#15141f" stroke-width="3"/><circle cx="174" cy="148" r="6" fill="#3a2a1a"/><circle cx="234" cy="148" r="6" fill="#3a2a1a"/><path d="M148 120 C160 112 180 112 190 118 M210 118 C220 112 240 112 252 120" fill="none" stroke="#4a2a1a" stroke-width="6" stroke-linecap="round"/>',
    '<path d="M176 206 C186 198 194 210 202 202 C210 196 218 208 226 202" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>', sweat)
torsoC = f'''<path d="M92 300 C92 258 130 240 168 238 L232 238 C270 240 308 258 308 300 L320 720 L80 720 Z" fill="#e8a23a" stroke="{INK}" stroke-width="5"/>
    <path d="M168 238 L200 310 L232 238 Z" fill="#f4f1ea" stroke="{INK}" stroke-width="4"/>
    {arm("M96 300 C80 380 120 440 170 450", "#e8a23a")}{arm("M304 300 C320 380 280 440 230 450", "#e8a23a")}
    <path d="M110 420 C110 370 170 360 200 380 C230 360 290 370 290 420 C290 470 250 480 200 470 C150 480 110 470 110 420 Z" fill="#5aa0c8" stroke="{INK}" stroke-width="5"/>
    <path d="M150 420 C170 400 230 400 250 420" fill="none" stroke="#3d7ea8" stroke-width="5"/>
    <circle cx="170" cy="452" r="22" fill="#d9a87e" stroke="{INK}" stroke-width="4"/><circle cx="230" cy="452" r="22" fill="#d9a87e" stroke="{INK}" stroke-width="4"/>'''
legsC = f'<path d="M132 710 L140 1130 L190 1130 L198 730 Z M268 710 L260 1130 L210 1130 L202 730 Z" fill="#4a5a6a" stroke="{INK}" stroke-width="5"/>'
figC = figure("figC", faceC, torsoC, legsC, shoe(168, True, "#e8e8ea") + shoe(232, False, "#e8e8ea"))

headB = f'''
  <symbol id="headB" viewBox="0 0 400 420" overflow="visible">
    <path d="M88 300 C88 268 128 250 168 248 L232 248 C272 250 312 268 312 300 L330 420 L70 420 Z" fill="#1e1c22" stroke="{INK}" stroke-width="5"/>
    <path d="M168 248 L200 330 L232 248 Z" fill="#c99068" stroke="{INK}" stroke-width="4"/>
    <path d="M160 260 C180 310 220 310 240 260" fill="none" stroke="#e3b04b" stroke-width="8"/>
    {faceB}
  </symbol>'''

# 7 rolled newspapers in a pile (4-2-1), 300x130
def roll(x, y, rot):
    return (f'<g transform="rotate({rot} {x + 40} {y + 14})"><rect x="{x}" y="{y}" width="80" height="28" rx="14" fill="#f4efe0" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="{x + 80}" cy="{y + 14}" rx="7" ry="14" fill="#d8d0bc" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x + 34} {y} L{x + 34} {y + 28}" stroke="#c8102e" stroke-width="5"/>'
            f'<g stroke="#9a9488" stroke-width="2"><path d="M{x + 8} {y + 9} L{x + 28} {y + 9} M{x + 44} {y + 19} L{x + 70} {y + 19}"/></g></g>')
pile = (roll(10, 96, 3) + roll(92, 98, -2) + roll(170, 96, 4) + roll(48, 96, 0)[0:0] + roll(250, 98, -3)
        + roll(50, 68, -4) + roll(140, 68, 3) + roll(95, 40, 1))
papers = f'<symbol id="papers" viewBox="0 0 360 140" overflow="visible">{pile}</symbol>'
mailbox = f'''<symbol id="mailbox" viewBox="0 0 220 520" overflow="visible">
    <rect x="96" y="160" width="28" height="360" fill="#6a4a2a" stroke="{INK}" stroke-width="4"/>
    <path d="M20 170 L20 80 C20 30 200 30 200 80 L200 170 Z" fill="#3a6aa0" stroke="{INK}" stroke-width="5"/>
    <rect x="196" y="60" width="12" height="70" fill="#c8102e" stroke="{INK}" stroke-width="3"/>
    <g stroke="{INK}" stroke-width="3">
      <rect x="40" y="100" width="90" height="60" fill="#ffffff" transform="rotate(-18 85 130)"/>
      <rect x="70" y="96" width="100" height="56" fill="#f6e2b8" transform="rotate(12 120 124)"/>
      <rect x="20" y="150" width="80" height="50" fill="#e8f2f8" transform="rotate(-34 60 175)"/>
      <rect x="120" y="150" width="80" height="50" fill="#ffffff" transform="rotate(26 160 175)"/>
    </g>
    <g fill="#ffffff" stroke="{INK}" stroke-width="3"><rect x="40" y="480" width="70" height="40" transform="rotate(-8 75 500)"/><rect x="110" y="490" width="70" height="36" transform="rotate(10 145 508)"/></g>
  </symbol>'''

def house(id_, wall, roof, door):
    return f'''
  <symbol id="{id_}" viewBox="0 0 1080 1100" overflow="visible">
    <rect x="40" y="280" width="1000" height="760" fill="{wall}" stroke="{INK}" stroke-width="6"/>
    <path d="M0 300 L540 40 L1080 300 Z" fill="{roof}" stroke="{INK}" stroke-width="6"/>
    <g stroke="{INK}" stroke-width="5" fill="#cfe6f6"><rect x="110" y="420" width="200" height="200" rx="6"/><rect x="770" y="420" width="200" height="200" rx="6"/></g>
    <g stroke="{INK}" stroke-width="4"><path d="M210 420 L210 620 M110 520 L310 520 M870 420 L870 620 M770 520 L970 520"/></g>
    <g fill="#ffffff" opacity="0.6"><path d="M130 440 L180 440 L130 500 Z M790 440 L840 440 L790 500 Z"/></g>
    <rect x="430" y="560" width="220" height="400" rx="10" fill="{door}" stroke="{INK}" stroke-width="6"/>
    <rect x="455" y="590" width="170" height="150" rx="6" fill="none" stroke="{INK}" stroke-width="4" opacity="0.5"/>
    <circle cx="610" cy="770" r="12" fill="#e3b04b" stroke="{INK}" stroke-width="3"/>
    <!-- doorstep -->
    <rect x="360" y="960" width="360" height="40" fill="#d8d0c4" stroke="{INK}" stroke-width="5"/>
    <rect x="330" y="1000" width="420" height="44" fill="#c4bcae" stroke="{INK}" stroke-width="5"/>
    <rect x="400" y="964" width="280" height="20" fill="#7a3a2a" opacity="0.8"/>
  </symbol>'''
houses = house("houseA", "#f6e2b8", "#c8402e", "#2a6f8f") + house("houseB", "#cfe0ee", "#3a4a5a", "#c8102e") + house("houseC", "#e8f0d8", "#6a4a2a", "#e3b04b")
street = f'''
  <linearGradient id="sunSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0f4"/><stop offset="1" stop-color="#d6eefa"/></linearGradient>
  <symbol id="street" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="url(#sunSky)"/>
    <circle cx="900" cy="200" r="90" fill="#fff6c4"/><circle cx="900" cy="200" r="200" fill="#fff6c4" opacity="0.35"/>
    <g fill="#ffffff" opacity="0.9"><ellipse cx="220" cy="240" rx="120" ry="40"/><ellipse cx="300" cy="220" rx="90" ry="40"/></g>
    <rect x="0" y="1040" width="1080" height="880" fill="#7ac26a"/>
    <path d="M400 1040 L680 1040 L760 1920 L320 1920 Z" fill="#d8d0c4"/>
    <ellipse cx="540" cy="800" rx="700" ry="700" fill="#fff6dc" opacity="0.3" filter="url(#blur)"/>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + figA + figB + figC + headB + papers + mailbox + houses + street + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
def place(h, feet): return feet - 1170 * h / 1200
S = HERE / "scenes"
S.joinpath("01-face.svg").write_text(svg('''  <use href="#street" width="1080" height="1920"/>
  <use href="#houseB" x="-200" y="200" width="1480" height="1507"/>
  <rect width="1080" height="1920" fill="#fff6dc" opacity="0.35"/>
  <use href="#headB" x="-430" y="80" width="1940" height="2037"/>
  <ellipse cx="420" cy="760" rx="560" ry="640" fill="url(#lamp)" opacity="0.3"/>'''))
S.joinpath("02-street.svg").write_text(svg('''  <use href="#street" width="1080" height="1920"/>
  <use href="#houseA" x="-20" y="700" width="360" height="367"/>
  <use href="#houseB" x="320" y="690" width="360" height="367"/>
  <use href="#houseC" x="660" y="700" width="360" height="367"/>'''))
# solo: house fills the frame, doorstep at y~1030; figure on the step, left of door center
def solo(house_id, fig, papers=False, mail=False):
    fh = 600; w = 400 * fh / 1200
    extra = ""
    if papers:
        extra += '<use href="#papers" x="470" y="946" width="300" height="117"/>'
    if mail:
        extra += '<use href="#mailbox" x="40" y="780" width="150" height="355"/>'
    return svg(f'''  <use href="#street" width="1080" height="1920"/>
  <use href="#{house_id}" x="-50" y="0" width="1080" height="1100"/>
  {extra}
  <use href="#{fig}" x="{330 - w/2:.0f}" y="{place(fh, 1000):.0f}" width="{w:.0f}" height="{fh}"/>''')
S.joinpath("03-a.svg").write_text(solo("houseA", "figA"))
S.joinpath("04-b.svg").write_text(solo("houseB", "figB", papers=True))
S.joinpath("05-c.svg").write_text(solo("houseC", "figC", papers=True, mail=True))
def lineup():
    L = ['  <use href="#street" width="1080" height="1920"/>']
    for i, (hid, fig, pap, mail) in enumerate([("houseA", "figA", False, False), ("houseB", "figB", True, False), ("houseC", "figC", True, True)]):
        x = 10 + i * 290; W = 280
        L.append(f'<use href="#{hid}" x="{x}" y="660" width="{W}" height="{W*1100/1080:.0f}"/>')
        fh = 180; w = 400 * fh / 1200
        if pap:
            L.append(f'<use href="#papers" x="{x + 132}" y="904" width="140" height="54"/>')
        if mail:
            L.append(f'<use href="#mailbox" x="{x + 2}" y="862" width="46" height="110"/>')
        L.append(f'<use href="#{fig}" x="{x + 104 - w/2:.0f}" y="{place(fh, 936):.0f}" width="{w:.0f}" height="{fh}"/>')
    return svg("\n".join(L))
S.joinpath("06-lineup.svg").write_text(lineup())

def story(ending_line, ending_text):
    top = [{"text": f"CASE #{CASE}", "x": 175, "y": 190, "size": 46, "color": [255, 214, 64], "pop": False}]
    abc = {"text": "A, B or C? 👇", "x": 205, "y": 255, "size": 52, "pop": False}
    hook = {"text": "ONE OF THEM IS LYING", "y": 345, "size": 100, "pop": False}
    def lab(L): return {"type": "label", "text": L, "x": 150, "y": 420}
    return {
     "title": f"Case #{CASE}: The Newspapers", "voice": "am_michael", "speed": 1.18,
     "music": "noir", "music_volume": 0.6, "ambience": "suburb", "ambience_volume": 0.12,
     "fade": False, "vignette": 60,
     "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
     "lines": [
      {"at": 0.05, "text": "One of them is lying. Most people get this wrong.", "caption_y": 1230},
      {"at": 2.65, "text": "A house was robbed last night. All three say they were away all week.", "caption_y": 1250},
      {"at": 9.1, "text": f"Who's lying? Send this to someone who'll get it wrong. {ending_line}", "caption_y": 1250}],
     "shots": [
      {"id": "01", "duration": 2.0, "svg": "scenes/01-face.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
       "overlays": top + [hook], "sfx": "hit"},
      {"id": "02", "duration": 1.0, "svg": "scenes/02-street.svg", "motion": {"z0": 1.0, "z1": 1.08, "c0": [0.46, 0.45], "c1": [0.46, 0.47], "ease": "out"}, "punch": False,
       "overlays": top + [{"text": "Robbed last night", "y": 320, "size": 90, "color": [255, 214, 64]}]},
      {"id": "03", "duration": 2.0, "svg": "scenes/03-a.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.47, 0.5], "c1": [0.47, 0.52]}, "punch": False, "fx": ["sway"],
       "overlays": top + [abc, lab("A")], "sfx": [{"name": "roll", "at": 0.0}]},
      {"id": "04", "duration": 2.0, "svg": "scenes/04-b.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.47, 0.5], "c1": [0.47, 0.52]}, "punch": False, "fx": ["sway"],
       "overlays": top + [abc, lab("B")], "sfx": [{"name": "roll", "at": 0.0}]},
      {"id": "05", "duration": 2.0, "svg": "scenes/05-c.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.47, 0.5], "c1": [0.47, 0.52]}, "punch": False, "fx": ["sway"],
       "overlays": top + [abc, lab("C")], "sfx": "whoosh"},
      {"id": "06", "duration": 2.0, "svg": "scenes/06-lineup.svg", "motion": {"z0": 1.0, "z1": 1.04, "c0": [0.44, 0.44], "c1": [0.44, 0.44], "ease": "linear"}, "punch": False,
       "overlays": top + [abc, {"text": "Who's lying? 👇", "y": 350, "size": 84, "pop": False},
                          {"type": "label", "text": "A", "x": 156, "y": 590, "size": 90}, {"type": "label", "text": "B", "x": 458, "y": 590, "size": 90}, {"type": "label", "text": "C", "x": 760, "y": 590, "size": 90}],
       "sfx": "hit"},
      {"id": "07", "duration": 3.0, "image_of": "01", "motion": {"z0": 1.05, "z1": 1.0, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
       "overlays": top + [{"text": "Send this to someone", "y": 290, "size": 70, "end": 2.7},
                          {"text": "who'll get it wrong 😈", "y": 375, "size": 70, "color": [255, 214, 64], "end": 2.7},
                          {"text": ending_text[0], "y": 480, "size": 60, "start": 0.6, "end": 2.7},
                          {"text": ending_text[1], "y": 555, "size": 60, "start": 0.6, "end": 2.7},
                          dict(hook, start=2.7)], "sfx": "whoosh"}]}
(HERE / "story.json").write_text(json.dumps(story("Answer in my Story tomorrow.", ["✅ Answer in my Story", "tomorrow"]), indent=2, ensure_ascii=False))
(HERE / "story-youtube.json").write_text(json.dumps(story("Answer in the comments tomorrow.", ["✅ Answer in the", "comments tomorrow"]), indent=2, ensure_ascii=False))
print("ok")
