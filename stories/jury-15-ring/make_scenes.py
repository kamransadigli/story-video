"""JURY #15 The Ring: scenes + story. Made-up characters only. Original music box tune (no copyrighted songs)."""
import json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
# same face/eye/mouth/bust helpers as Jury #4 (The $0 Tip)
src = (HERE.parent / "jury-04-tip/make_scenes.py").read_text()
exec(src[src.index("def face("):src.index("# her: 25")])
exec(src[src.index("def bust("):src.index("JACKET =")])
MOUTH["hope"] = '<path d="M176 200 C190 220 210 220 224 200" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>'
MOUTH["worry"] = '<path d="M180 210 C190 202 200 206 206 202 C212 198 218 204 222 208" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>'

# her: late 20s, copper-red bob, green sweater
R_SK, R_SKD = "#f4d0b0", "#dcb08e"
R_B = '<path d="M104 150 C90 62 150 30 204 30 C262 32 316 64 300 150 L304 236 C290 250 270 250 262 236 L138 236 C130 250 110 250 98 236 Z" fill="#c8542a" stroke="#15141f" stroke-width="5"/>'
R_F = '<path d="M118 134 C110 58 162 38 206 40 C254 42 294 66 284 134 C268 96 236 78 200 80 C176 98 150 112 118 134 Z" fill="#c8542a" stroke="#15141f" stroke-width="4"/>'
FRK = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#d89070"/>' for x, y in [(152, 174), (162, 166), (168, 178), (232, 166), (240, 176), (248, 168)])
def her(mood, mouth, look=(0, 0)): return face(R_SK, R_SKD, R_B, R_F, eyes("#3a6a3a", mood, "#8a3a1a", look), MOUTH[mouth], FRK)
GRN_S, GRN_SD = "#3a9a5a", "#2a7a46"
SWEATER_G = '<path d="M80 420 L320 420" stroke="#ffffff" stroke-width="14" stroke-dasharray="20 14"/><path d="M80 446 L320 446" stroke="#d22832" stroke-width="8"/>'
# him: late 20s, dark curly hair, short beard, red sweater
M_F = ('<path d="M120 132 C110 64 156 40 204 40 C252 40 292 64 282 132 C270 100 240 84 204 84 C168 84 132 100 120 132 Z" fill="#2a1a14" stroke="#15141f" stroke-width="4"/>'
       + "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#2a1a14" stroke="#15141f" stroke-width="3"/>' for x, y in ((128, 98), (152, 62), (186, 44), (224, 44), (258, 60), (280, 96))))
M_BEARD = '<path d="M130 172 C132 248 268 248 270 172 C260 206 236 220 200 220 C164 220 140 206 130 172 Z" fill="#3a261c" stroke="#15141f" stroke-width="3"/>'
def him(mood, mouth, look=(0, 0)): return face("#d8a47a", "#bc8a62", "", M_F, eyes("#3a2a1a", mood, "#2a1a14", look), MOUTH[mouth], M_BEARD)
RED_S, RED_SD = "#d8343c", "#b02830"
SWEATER_R = '<path d="M80 430 L320 430" stroke="#ffffff" stroke-width="14" stroke-dasharray="14 12"/><path d="M80 456 L320 456" stroke="#2a7a46" stroke-width="8"/>'
syms = (bust("herNo", her("annoyed", "pursed", (5, 0)), GRN_S, SWEATER_G) + bust("herSmug", her("confident", "smirk"), GRN_S, SWEATER_G)
        + bust("himHope", him("shocked", "hope", (-5, -3)), RED_S, SWEATER_R) + bust("himMad", him("sad", "worry", (-5, 6)), RED_S, SWEATER_R))

SPARK = lambda x, y, s=1.0: (f'<g transform="translate({x} {y}) scale({s})" fill="#ffffff" stroke="#ffd640" stroke-width="2">'
                              '<path d="M0 -30 L7 -7 L30 0 L7 7 L0 30 L-7 7 L-30 0 L-7 -7 Z"/></g>')
RING = f'''<symbol id="ring" viewBox="0 0 200 220" overflow="visible">
    <ellipse cx="100" cy="150" rx="70" ry="60" fill="none" stroke="#e8b830" stroke-width="18"/>
    <ellipse cx="100" cy="150" rx="70" ry="60" fill="none" stroke="#b88a1a" stroke-width="3"/>
    <path d="M82 92 L118 92 L106 104 L94 104 Z" fill="#e8b830" stroke="{INK}" stroke-width="3"/>
    <path d="M60 46 L140 46 L160 70 L100 110 L40 70 Z" fill="#dff6ff" stroke="{INK}" stroke-width="4"/>
    <path d="M60 46 L80 70 L100 46 L120 70 L140 46 M40 70 L160 70 M80 70 L100 110 L120 70" fill="none" stroke="#8ac8e8" stroke-width="3"/>
    {SPARK(170, 30, 0.9)}{SPARK(30, 30, 0.6)}{SPARK(150, 110, 0.5)}
  </symbol>'''
EMPTY_BOX = f'''<symbol id="emptybox" viewBox="0 0 200 200" overflow="visible">
    <path d="M14 96 L186 96 L170 10 L30 10 Z" fill="#1e2a6a" stroke="{INK}" stroke-width="5"/>
    <path d="M30 86 L170 86 L160 22 L40 22 Z" fill="#f2eef8"/>
    <rect x="10" y="96" width="180" height="96" rx="12" fill="#1e2a6a" stroke="{INK}" stroke-width="5"/>
    <rect x="26" y="104" width="148" height="54" rx="20" fill="#f2eef8" stroke="{INK}" stroke-width="3"/>
    <path d="M100 112 L100 150" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
  </symbol>'''
LIGHTS = "".join(
    f'<path d="M{x0} 560 Q{x0 + 135} 640 {x0 + 270} 560" fill="none" stroke="#2a3a2a" stroke-width="5"/>'
    + "".join(f'<ellipse cx="{x0 + 270 * k:.0f}" cy="{560 + 80 * 4 * k * (1 - k) / 2 * 2 / 2 + 8:.0f}" rx="11" ry="16" fill="{c}" stroke="{INK}" stroke-width="2"/>'
              for k, c in ((0.15, "#ff4a4a"), (0.35, "#ffd640"), (0.55, "#4adf6a"), (0.75, "#4ab0ff"), (0.92, "#ff8ad0")))
    for x0 in range(-60, 1080, 270))
TREE = lambda x, y, s=1.0: (f'<g transform="translate({x} {y}) scale({s})">'
                            f'<rect x="-22" y="560" width="44" height="80" fill="#7a4a2a" stroke="{INK}" stroke-width="5"/>'
                            + "".join(f'<path d="M0 {top} L{w} {top + 230} L{-w} {top + 230} Z" fill="#2a8a4a" stroke="{INK}" stroke-width="6"/>' for top, w in ((330, 210), (190, 170), (60, 130)))
                            + "".join(f'<circle cx="{ox}" cy="{oy}" r="16" fill="{c}" stroke="{INK}" stroke-width="3"/>' for ox, oy, c in
                                      ((-60, 250, "#ff4a4a"), (50, 210, "#ffd640"), (-110, 400, "#4ab0ff"), (90, 380, "#ff4a4a"), (0, 470, "#ffd640"), (-150, 540, "#ff8ad0"), (140, 530, "#4adf6a"), (20, 330, "#4ab0ff")))
                            + '<path d="M0 10 L14 44 L50 46 L22 68 L32 104 L0 84 L-32 104 L-22 68 L-50 46 L-14 44 Z" fill="#ffd640" stroke="#15141f" stroke-width="4"/></g>')
GIFT = lambda x, y, w, h, c, rb="#ffd640": (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}" stroke="{INK}" stroke-width="5"/>'
                                            f'<rect x="{x + w / 2 - 12}" y="{y}" width="24" height="{h}" fill="{rb}" stroke="{INK}" stroke-width="3"/>'
                                            f'<path d="M{x + w / 2} {y} C{x + w / 2 - 50} {y - 50} {x + w / 2 - 60} {y + 10} {x + w / 2} {y} C{x + w / 2 + 50} {y - 50} {x + w / 2 + 60} {y + 10} {x + w / 2} {y} Z" fill="{rb}" stroke="{INK}" stroke-width="3"/>')
ROOM = f'''<symbol id="room" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#fbe6c8"/>
    <g stroke="#f2d6b0" stroke-width="30">{"".join(f'<path d="M{x} 0 L{x} 1200"/>' for x in range(40, 1100, 120))}</g>
    <rect x="360" y="660" width="260" height="300" rx="10" fill="#cfeeff" stroke="#9a6a44" stroke-width="12"/>
    <path d="M490 660 L490 960 M360 810 L620 810" stroke="#9a6a44" stroke-width="8"/>
    <path d="M366 930 C420 900 480 920 540 900 C580 890 600 905 614 900 L614 954 L366 954 Z" fill="#ffffff"/>
    <g fill="#ffffff">{"".join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x, y in ((400, 700), (450, 760), (530, 720), (580, 780), (420, 860), (560, 860), (470, 820)))}</g>
    <rect x="0" y="1200" width="1080" height="720" fill="#d8a06a"/>
    <g stroke="#c08a58" stroke-width="5">{"".join(f'<path d="M0 {y} L1080 {y}"/>' for y in range(1250, 1920, 70))}</g>
    {TREE(930, 500, 1.05)}
    {LIGHTS}
    <ellipse cx="540" cy="900" rx="700" ry="600" fill="#fff4d0" opacity="0.35" filter="url(#blur)"/>
  </symbol>'''
(HERE / "scenes").mkdir(exist_ok=True)
(HERE / "scenes/_defs.svg").write_text(base + syms + RING + EMPTY_BOX + ROOM + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
RAYS = lambda c, cx=470, cy=900: f'<g opacity="0.45" stroke="{c}" stroke-width="60">{"".join(f"<path d=\'M{cx} {cy} L{cx + 1500 * math.cos(a / 10):.0f} {cy + 1500 * math.sin(a / 10):.0f}\'/>" for a in range(0, 63, 4))}</g>'
S = HERE / "scenes"
GIFTS_FG = (GIFT(-20, 1420, 260, 200, "#d8343c") + GIFT(220, 1480, 220, 170, "#4ab0ff", "#ffffff") + GIFT(640, 1460, 240, 190, "#3a9a5a", "#ff4a4a")
            + GIFT(860, 1400, 240, 230, "#ffd640", "#d8343c") + '<rect x="-20" y="1610" width="1120" height="330" fill="#c8905a"/>')
SHAKE = f'<g fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"><path d="M110 690 C96 720 96 750 110 780"/><path d="M90 700 C74 730 74 760 90 790"/><path d="M330 690 C344 720 344 750 330 780"/><path d="M350 700 C366 730 366 760 350 790"/></g>'
HER_HANDS = (f'<path d="M126 900 C110 960 140 1010 196 1010" fill="none" stroke="{GRN_SD}" stroke-width="44" stroke-linecap="round"/>'
             f'<ellipse cx="204" cy="1004" rx="28" ry="24" fill="{R_SK}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M194 984 L190 950 M206 982 L206 944 M218 984 L222 952" stroke="{R_SK}" stroke-width="13" stroke-linecap="round"/>'
             f'<use href="#ring" x="150" y="880" width="110" height="121"/>'
             f'<path d="M318 900 C330 960 300 1000 250 996" fill="none" stroke="{GRN_SD}" stroke-width="44" stroke-linecap="round"/>'
             f'<ellipse cx="244" cy="992" rx="26" ry="22" fill="{R_SK}" stroke="{INK}" stroke-width="4"/>'
             + SPARK(282, 880, 1.1) + SPARK(130, 900, 0.8))
HIS_ARM = (f'<path d="M690 1150 C640 1120 600 1100 566 1090" fill="none" stroke="{RED_SD}" stroke-width="46" stroke-linecap="round"/>'
           f'<ellipse cx="556" cy="1092" rx="28" ry="24" fill="#d8a47a" stroke="{INK}" stroke-width="4"/>'
           f'<use href="#emptybox" x="420" y="960" width="160" height="160"/>')
BUBBLE = (f'<path d="M290 590 L440 590 C460 590 470 600 470 620 L470 660 C470 680 460 690 440 690 L350 690 L320 720 L326 690 L290 690 C270 690 260 680 260 660 L260 620 C260 600 270 590 290 590 Z" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
          '<text x="365" y="664" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="#d22832">NO.</text>')
FRAME0 = f'''  <use href="#room" width="1080" height="1920"/>
  <use href="#herNo" x="40" y="600" width="360" height="630"/>
  {SHAKE}
  {HER_HANDS}
  {BUBBLE}
  <use href="#himHope" x="600" y="860" width="340" height="595"/>
  {HIS_ARM}
  {GIFTS_FG}'''
S.joinpath("01-room.svg").write_text(svg(FRAME0))

S.joinpath("02-ring.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe8c4"/>
  {RAYS("#ffc890")}
  <g transform="rotate(5 660 980)"><rect x="440" y="600" width="440" height="700" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="6"/>
    <text x="480" y="690" font-family="Oswald" font-weight="700" font-size="62" fill="#14141a">RECEIPT</text>
    <path d="M480 716 L840 716" stroke="#cfd2da" stroke-width="4" stroke-dasharray="12 8"/>
    <text x="480" y="780" font-family="Inter" font-weight="700" font-size="34" fill="#5a5e6a">Diamond ring x1</text>
    {"".join(f'<rect x="480" y="{810 + i * 40}" width="{300 - i * 70}" height="16" rx="8" fill="#e2e4ea"/>' for i in range(3))}
    <text x="480" y="990" font-family="Inter" font-weight="800" font-size="36" fill="#14141a">TOTAL</text>
    <text x="660" y="1150" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="150" fill="#14141a">$8,000</text></g>
  <ellipse cx="205" cy="1210" rx="200" ry="56" fill="#8a2a4a" stroke="{INK}" stroke-width="6"/>
  <ellipse cx="205" cy="1192" rx="182" ry="46" fill="#b03a5a"/>
  <use href="#ring" x="30" y="790" width="350" height="385"/>
  <rect x="0" y="1420" width="1080" height="500" fill="#f6d2a0"/>'''))

POST = (f'<circle cx="160" cy="720" r="24" fill="{RED_S}"/><text x="198" y="732" font-family="Inter" font-weight="700" font-size="30" fill="#14141a">@mike.k</text>'
        f'<rect x="130" y="760" width="340" height="230" rx="16" fill="#fbe6c8"/><use href="#emptybox" x="210" y="790" width="180" height="180"/>'
        f'<text x="400" y="850" font-size="64">💔</text>'
        '<text x="130" y="1040" font-family="Inter" font-weight="800" font-size="29" fill="#14141a">She said no and won\'t</text>'
        '<text x="130" y="1078" font-family="Inter" font-weight="800" font-size="29" fill="#14141a">give back my ring 💔</text>'
        '<text x="300" y="1220" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="120" fill="#e02838">👁 9M</text>')
S.joinpath("03-post.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe0b0"/>
  {RAYS("#ffb870", 420)}
  <use href="#himMad" x="580" y="560" width="400" height="700"/>
  <g transform="translate(700 1010) rotate(14)"><rect x="0" y="0" width="110" height="190" rx="18" fill="#1a1a22" stroke="{INK}" stroke-width="5"/>
    <rect x="10" y="14" width="90" height="162" rx="10" fill="#ffffff"/><text x="55" y="112" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="#e02838">9M</text></g>
  <ellipse cx="752" cy="1196" rx="30" ry="26" fill="#d8a47a" stroke="{INK}" stroke-width="4"/>
  <g transform="rotate(-4 300 960)"><rect x="90" y="640" width="440" height="680" rx="56" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
    <rect x="110" y="666" width="400" height="628" rx="38" fill="#ffffff"/>{POST}</g>
  <rect x="0" y="1360" width="1080" height="560" fill="#f2c88a"/>'''))

S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="320" width="440" height="880" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="320" width="440" height="880" rx="30"/></clipPath>
  <rect x="20" y="320" width="440" height="880" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="320" width="440" height="880" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)">{TREE(240, 470, 0.95)}
    {GIFT(100, 1040, 280, 150, "#d8343c")}
    <use href="#ring" x="160" y="880" width="150" height="165"/>
    <g transform="rotate(-10 120 1000)"><rect x="40" y="960" width="160" height="80" rx="10" fill="#fff8e0" stroke="{INK}" stroke-width="4"/>
      <text x="120" y="1014" text-anchor="middle" font-family="Marker" font-size="34" fill="#d22832">FOR YOU</text></g></g>
  <g clip-path="url(#cr)"><use href="#emptybox" x="508" y="640" width="380" height="380"/>
    <text x="698" y="1120" text-anchor="middle" font-size="90">💔</text></g>
  <text x="469" y="560" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="370" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="76" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #15: YOUR VERDICT ⚖️</text>
  <text x="540" y="450" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">She said no to his proposal… but kept the $8,000 ring.</text>
  <rect x="80" y="620" width="920" height="200" rx="100" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="755" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#ffffff">GUILTY __%</text>
  <rect x="80" y="880" width="920" height="200" rx="100" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="1015" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="#ffffff">NOT GUILTY __%</text>
  <text x="540" y="1300" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="#ffd640">Gift, or give it back? 👇</text>
  <text x="540" y="1560" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="48" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

# ---------------------------------------------------------------- story
Y = [255, 214, 64]
RED = [255, 90, 90]
GRN = [110, 220, 120]
top = [{"text": "JURY #15", "x": 170, "y": 190, "size": 46, "color": Y, "pop": False}]
T = lambda text, y, size=80, color=None, **k: dict({"text": text, "y": y, "size": size, "max_w": 880, "pop": False}, **({"color": color} if color else {}), **k)
hook = [T("SHE SAID NO…", 285, 100), T("BUT KEPT THE RING", 398, 76, Y)]
PUSH = lambda z0, z1, c=(0.45, 0.5), c1=None: {"z0": z0, "z1": z1, "c0": list(c), "c1": list(c1 or c), "ease": "linear"}
HEAD = T("GUILTY or NOT GUILTY? 👇", 222, 56, Y)
B1, B2, B3, SPL, BTN = 5.0, 4.1, 4.0, 2.2, 1.6          # -> 16.9s
L1, L2, L3, L4, L5 = 0.3, 2.9, 4.3, 7.5, 13.3
SILENT = (2.9, 4.0)   # music stops dead on "She said no"
emo = [(620, 1.0, "💔"), (860, 1.3, "😡"), (700, 1.7, "💍"), (880, 2.1, "💔"), (600, 2.6, "😡"), (820, 2.9, "💍")]
story = {
 "title": "Jury #15: The Ring", "voice": "am_michael", "speed": 0.9,
 "captions": False, "fade": False, "vignette": 30, "layout": {"cx": 470, "max_w": 880},
 "music_sections": [{"track": "musicbox", "from": 0.0, "to": SILENT[0], "fade_in": 0.05, "fade_out": 0.03, "gain": 0.8},
                    {"track": "drone", "from": SILENT[1], "to": 16.9, "fade_in": 0.6, "fade_out": 0.05, "gain": 0.5}],
 "silence": [list(SILENT)],
 "music_volume": 0.5,
 "lines": [
  {"at": L1, "text": "He proposed on Christmas."},
  {"at": L2, "text": "She said no…", "say": "She said no..."},
  {"at": L3, "text": "but she kept the eight-thousand-dollar ring."},
  {"at": L4, "text": "She says it was a gift."},
  {"at": L5, "text": "Guilty, or not guilty?"}],
 "shots": [
  {"id": "01", "duration": B1, "svg": "scenes/01-room.svg", "motion": PUSH(1.0, 1.06, (0.45, 0.5)), "punch": False,
   "overlays": top + hook, "sfx": [{"name": "gasp", "at": 2.35}]},
  {"id": "02", "duration": B2, "svg": "scenes/02-ring.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.5)), "punch": False,
   "overlays": top + [T("IT WAS AN", 285, 84), T("$8,000 RING", 400, 120, Y)],
   "sfx": [{"name": "kaching", "at": 0.25}, {"name": "chime", "at": 0.45}]},
  {"id": "03", "duration": B3, "svg": "scenes/03-post.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.5)), "punch": False,
   "overlays": top + [T("HE POSTED HER.", 285, 84), T("9M VIEWS", 400, 120, RED)]
     + [{"text": e, "x": x, "y": 1250, "size": 90, "vy": -160, "start": st, "end": min(st + 2.5, B3)} for x, st, e in emo],
   "sfx": [{"name": "whoosh", "at": 0.1}] + [{"name": "pop", "at": a} for a in (1.0, 1.3, 1.7, 2.1, 2.6, 2.9)]},
  {"id": "04", "duration": SPL, "svg": "scenes/04-split.svg", "motion": PUSH(1.0, 1.03, (0.45, 0.45)), "punch": False,
   "overlays": [HEAD, T("IT WAS", 400, 60, GRN, x=240, max_w=420), T("A GIFT", 468, 66, GRN, x=240, max_w=420),
                T("SHE", 400, 60, RED, x=698, max_w=420), T("SAID NO", 468, 66, RED, x=698, max_w=420)],
   "sfx": [{"name": "hit", "at": L5 - (B1 + B2 + B3)}]},
  {"id": "05", "duration": BTN, "image_of": "01", "motion": PUSH(1.03, 1.0, (0.45, 0.5)), "punch": False,
   "overlays": [{"type": "dim", "alpha": 105, "end": BTN - 0.3}, dict(HEAD, end=BTN - 0.3),
        {"type": "button", "text": "GUILTY", "x": 245, "y": 330, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": BTN - 0.3, "pop": False},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 330, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "end": BTN - 0.3, "pop": False},
        T("Send this to the friend who'd", 425, 40, end=BTN - 0.3),
        T("keep it 💍 · Follow ⚖️", 477, 40, end=BTN - 0.3)]
     + [dict(h, start=BTN - 0.3) for h in top + hook]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
