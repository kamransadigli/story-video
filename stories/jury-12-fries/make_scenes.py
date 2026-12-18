"""JURY #12 The Fries: scenes + story. Made-up characters only, no real company names or logos."""
import json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
# same face/eye/mouth/bust helpers as Jury #4 (The $0 Tip)
src = (HERE.parent / "jury-04-tip/make_scenes.py").read_text()
exec(src[src.index("def face("):src.index("# her: 25")])
exec(src[src.index("def bust("):src.index("JACKET =")])
MOUTH["worry"] = '<path d="M180 210 C190 202 200 206 206 202 C212 198 218 204 222 208" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>'
MOUTH["yell"] = '<path d="M172 196 C176 236 224 236 228 196 Z" fill="#5a1a24" stroke="#15141f" stroke-width="4"/><path d="M178 198 L222 198 L220 206 L180 206 Z" fill="#ffffff"/>'
FRY_IN_MOUTH = '<rect x="194" y="186" width="13" height="62" rx="4" fill="#ffd040" stroke="#15141f" stroke-width="3" transform="rotate(24 200 212)"/>'

# her: 22, long black hair with bangs, lavender hoodie
H_SK, H_SKD = "#f2c8a0", "#d8a882"
H_B = '<path d="M106 150 C92 60 150 30 204 30 C262 32 314 64 298 150 L306 330 L94 330 Z" fill="#1e1a22" stroke="#15141f" stroke-width="5"/>'
H_F = '<path d="M118 132 C112 60 160 40 204 40 C250 40 292 62 284 132 C276 112 262 104 250 104 L246 92 C226 100 190 100 160 92 L154 104 C140 106 126 116 118 132 Z" fill="#1e1a22" stroke="#15141f" stroke-width="4"/>'
STUD = '<circle cx="121" cy="178" r="6" fill="#ff8ab0" stroke="#15141f" stroke-width="2"/><circle cx="279" cy="178" r="6" fill="#ff8ab0" stroke="#15141f" stroke-width="2"/>'
def her(mood, mouth, look=(0, 0), extra=""): return face(H_SK, H_SKD, H_B, H_F, eyes("#3a2a1a", mood, "#1e1a22", look), MOUTH[mouth], STUD + extra)
LAV, LAV_D = "#a68ae0", "#8a6ec8"
HOOD = '<path d="M120 250 C140 300 260 300 280 250" fill="none" stroke="#8a6ec8" stroke-width="10"/><path d="M180 300 L176 380 M220 300 L224 380" stroke="#ffffff" stroke-width="5"/>'
# driver: 40s, dark hair going gray at the sides, stubble, teal polo
D_F = ('<path d="M120 132 C110 64 156 40 204 40 C252 40 292 64 282 132 C276 104 260 90 240 86 C214 92 186 92 160 86 C140 90 126 104 120 132 Z" fill="#2a2420" stroke="#15141f" stroke-width="4"/>'
       '<path d="M120 132 C118 116 122 104 128 96 L132 140 Z M282 132 C284 116 280 104 274 96 L270 140 Z" fill="#a8a4a0"/>')
STUB = '<path d="M130 172 C136 246 264 246 270 172 C262 206 236 222 200 222 C164 222 138 206 130 172 Z" fill="#8a6a50" opacity="0.45"/>'
def driver(mood, mouth, look=(0, 0)): return face("#c89068", "#a87450", "", D_F, eyes("#2a1a10", mood, "#2a2420", look), MOUTH[mouth], STUB)
TEAL, TEAL_D = "#2a9a9a", "#1f7a7a"
POLO = '<path d="M160 246 L200 290 L240 246" fill="#ffffff" stroke="#15141f" stroke-width="3"/><circle cx="200" cy="300" r="5" fill="#ffffff"/>'
syms = (bust("herShock", her("shocked", "open", extra=FRY_IN_MOUTH), LAV, HOOD) + bust("herSad", her("sad", "frown", (0, 4)), LAV, HOOD)
        + bust("herSmug", her("confident", "smirk"), LAV, HOOD)
        + bust("drvMad", driver("annoyed", "yell", (-6, 2)), TEAL, POLO) + bust("drvWorry", driver("sad", "worry", (-5, 6)), TEAL, POLO))

FRIES = f'''<symbol id="fries" viewBox="0 0 160 200" overflow="visible">
    <g stroke="{INK}" stroke-width="3" fill="#ffd040">{"".join(f'<rect x="{x}" y="{y}" width="16" height="90" rx="4" transform="rotate({r} {x + 8} {y + 90})"/>' for x, y, r in ((30, 0, -12), (52, -14, -4), (74, -6, 3), (96, -16, 8), (116, 2, 14), (42, 12, -6), (86, 8, 0), (106, 14, 10)))}</g>
    <path d="M10 70 L150 70 L132 200 L28 200 Z" fill="#e8343c" stroke="{INK}" stroke-width="5"/>
    <path d="M22 104 L138 104" stroke="#ffd640" stroke-width="12"/>
  </symbol>'''
STICKER = f'''<symbol id="nofood" viewBox="0 0 300 200" overflow="visible">
    <rect x="0" y="0" width="300" height="200" rx="26" fill="#ffffff" stroke="#d22832" stroke-width="10"/>
    <text x="150" y="96" text-anchor="middle" font-size="76">🚫🍟</text>
    <text x="150" y="178" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="70" fill="#d22832">NO FOOD</text>
  </symbol>'''
STREET = f'''<symbol id="street" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#bfe6ff"/>
    <circle cx="930" cy="560" r="70" fill="#ffe680"/>
    <rect x="-20" y="560" width="300" height="560" fill="#f0a070" stroke="#b07048" stroke-width="5"/>
    <rect x="270" y="620" width="260" height="500" fill="#f6d090" stroke="#c09858" stroke-width="5"/>
    <rect x="520" y="540" width="320" height="580" fill="#e8806a" stroke="#b05a48" stroke-width="5"/>
    <rect x="830" y="640" width="280" height="480" fill="#f4c0a0" stroke="#c08a6a" stroke-width="5"/>
    <g fill="#fff6dc" stroke="#9a7050" stroke-width="4">{"".join(f'<rect x="{x}" y="{y}" width="56" height="70" rx="6"/>' for bx, by, bw in ((-20, 560, 300), (270, 620, 260), (520, 540, 320), (830, 640, 280)) for x in range(bx + 30, bx + bw - 50, 90) for y in range(by + 40, 1060, 110))}</g>
    <rect x="0" y="1060" width="1080" height="170" fill="#8a8a96"/>
    <path d="M0 1145 L1080 1145" stroke="#ffffff" stroke-width="8" stroke-dasharray="60 50"/>
    <rect x="0" y="1230" width="1080" height="690" fill="#e2d6c4"/><rect x="0" y="1230" width="1080" height="22" fill="#c8baa4"/>
    <g stroke="#cfc2ae" stroke-width="5">{"".join(f'<path d="M{x} 1252 L{x - 80} 1920"/>' for x in range(120, 1200, 260))}</g>
    <ellipse cx="540" cy="900" rx="700" ry="600" fill="#fff8d8" opacity="0.3" filter="url(#blur)"/>
  </symbol>'''
(HERE / "scenes").mkdir(exist_ok=True)
(HERE / "scenes/_defs.svg").write_text(base + syms + FRIES + STICKER + STREET + "\n</defs>")

EXT = lambda x0, x1, y0, c: (f'<rect x="{x0}" y="{y0 - 20}" width="{x1 - x0}" height="{1940 - y0}" fill="{c}"/>'
                            f'<path d="M{x0} {y0 - 20} L{x0} 1940 M{x1} {y0 - 20} L{x1} 1940" stroke="{INK}" stroke-width="4.5"/>')
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
CAR_C, CAR_D = "#4a8ad8", "#3a70b8"
def car(door_open=True, sticker=True):
    door = (f'<rect x="312" y="905" width="200" height="230" rx="10" fill="#3a3040" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="330" y="960" width="170" height="90" rx="20" fill="#7a5a8a" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="420" y="1052" width="12" height="40" rx="4" fill="#ffd040" stroke="{INK}" stroke-width="2" transform="rotate(70 426 1072)"/>'
            f'<path d="M312 790 L312 1135 L150 1180 L150 830 Z" fill="{CAR_C}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M296 808 L296 900 L166 926 L166 846 Z" fill="#cfeeff" stroke="{INK}" stroke-width="4"/>') if door_open else ""
    stk = '<use href="#nofood" x="352" y="806" width="150" height="100"/>' if sticker else ""
    return f'''<g>
    <rect x="410" y="716" width="230" height="64" rx="12" fill="#ffd640" stroke="{INK}" stroke-width="5"/>
    <text x="525" y="764" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="{INK}">RIDESHARE</text>
    <path d="M60 1180 L60 960 C60 930 80 910 110 906 L240 898 L330 790 C342 778 360 774 380 774 L700 774 C720 774 736 780 748 794 L850 900 L960 912 C994 918 1010 944 1010 974 L1010 1180 Z" fill="{CAR_C}" stroke="{INK}" stroke-width="7"/>
    <path d="M276 900 L346 806 C352 798 360 796 370 796 L512 796 L512 900 Z" fill="#cfeeff" stroke="{INK}" stroke-width="5"/>
    <path d="M532 796 L690 796 C702 796 712 800 720 810 L800 900 L532 900 Z" fill="#bfe6ff" stroke="{INK}" stroke-width="5"/>
    {stk}
    <path d="M80 1000 L990 1000" stroke="{CAR_D}" stroke-width="6"/><path d="M522 900 L522 1150" stroke="{INK}" stroke-width="4"/>
    <rect x="600" y="960" width="50" height="14" rx="7" fill="{CAR_D}" stroke="{INK}" stroke-width="3"/>{door}
    <circle cx="230" cy="1180" r="66" fill="#2a2a32" stroke="{INK}" stroke-width="6"/><circle cx="230" cy="1180" r="26" fill="#c8ccd6"/>
    <circle cx="840" cy="1180" r="66" fill="#2a2a32" stroke="{INK}" stroke-width="6"/><circle cx="840" cy="1180" r="26" fill="#c8ccd6"/></g>'''
HOLD_FRIES = lambda x, y: (f'<use href="#fries" x="{x}" y="{y}" width="150" height="188"/>'
                           f'<path d="M{x - 40} {y + 230} C{x - 30} {y + 180} {x - 10} {y + 150} {x + 10} {y + 140}" fill="none" stroke="{LAV_D}" stroke-width="42" stroke-linecap="round"/>'
                           f'<ellipse cx="{x + 16}" cy="{y + 136}" rx="24" ry="22" fill="{H_SK}" stroke="{INK}" stroke-width="4"/>'
                           f'<path d="M{x + 190} {y + 230} C{x + 180} {y + 180} {x + 160} {y + 150} {x + 138} {y + 140}" fill="none" stroke="{LAV_D}" stroke-width="42" stroke-linecap="round"/>'
                           f'<ellipse cx="{x + 134}" cy="{y + 136}" rx="24" ry="22" fill="{H_SK}" stroke="{INK}" stroke-width="4"/>')
POINT = (f'<path d="M680 900 C640 960 600 1010 560 1040" fill="none" stroke="{TEAL_D}" stroke-width="46" stroke-linecap="round"/>'
         f'<ellipse cx="548" cy="1050" rx="28" ry="24" fill="#c89068" stroke="{INK}" stroke-width="4"/>'
         f'<path d="M530 1062 L486 1098" stroke="#c89068" stroke-width="15" stroke-linecap="round"/><path d="M530 1062 L486 1098" stroke="{INK}" stroke-width="2" opacity="0.4"/>')
FRAME0 = f'''  <use href="#street" width="1080" height="1920"/>
  {car()}
  <use href="#herShock" x="0" y="650" width="360" height="630"/>{EXT(54, 306, 1460, LAV)}
  {HOLD_FRIES(110, 960)}
  <use href="#drvMad" x="590" y="600" width="360" height="630"/>{EXT(644, 896, 1410, TEAL)}
  {POINT}'''
S.joinpath("01-street.svg").write_text(svg(FRAME0))

RAYS = lambda c, cx=470, cy=900: f'<g opacity="0.45" stroke="{c}" stroke-width="60">{"".join(f"<path d=\'M{cx} {cy} L{cx + 1500 * math.cos(a / 10):.0f} {cy + 1500 * math.sin(a / 10):.0f}\'/>" for a in range(0, 63, 4))}</g>'
ROUTE = "M150 1250 L150 1170 L300 1170 L300 1080 L470 1080"
ROUTE2 = "M470 1080 L470 1010 L620 1010 L620 950 L700 950"
S.joinpath("02-phone.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe8c4"/>
  {RAYS("#ffc890")}
  <g transform="rotate(-3 470 930)">
    <rect x="100" y="530" width="740" height="800" rx="70" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
    <rect x="124" y="556" width="692" height="748" rx="50" fill="#ffffff"/>
    <text x="470" y="630" text-anchor="middle" font-family="Inter" font-weight="800" font-size="44" fill="#14141a">RIDE · $40 · PAID ✅</text>
    <path d="M150 660 L790 660" stroke="#e2e4ea" stroke-width="4"/>
    <text x="330" y="830" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="200" fill="#14141a">$40</text>
    <rect x="530" y="710" width="240" height="110" rx="55" fill="#2aa84a" stroke="{INK}" stroke-width="5"/>
    <text x="650" y="788" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="62" fill="#ffffff">PAID ✓</text>
    <rect x="150" y="880" width="640" height="400" rx="26" fill="#e4f2dc" stroke="#c4d6bc" stroke-width="4"/>
    <g stroke="#ffffff" stroke-width="22">{"".join(f'<path d="M150 {y} L790 {y}"/>' for y in (950, 1010, 1080, 1170))}{"".join(f'<path d="M{x} 880 L{x} 1280"/>' for x in (300, 470, 620, 700))}</g>
    <path d="{ROUTE}" fill="none" stroke="#2a6ae8" stroke-width="16" stroke-linejoin="round"/>
    <path d="{ROUTE2}" fill="none" stroke="#8a8a96" stroke-width="12" stroke-dasharray="20 16" stroke-linejoin="round"/>
    <circle cx="150" cy="1250" r="16" fill="#2a6ae8" stroke="{INK}" stroke-width="4"/>
    <text x="712" y="944" text-anchor="middle" font-size="76">🏠</text>
    <circle cx="470" cy="1080" r="34" fill="#ffd640" stroke="{INK}" stroke-width="5"/><text x="470" y="1096" text-anchor="middle" font-size="40">📍</text>
    <rect x="356" y="1112" width="228" height="62" rx="14" fill="#14141a"/>
    <text x="470" y="1158" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="#ffd640">HALFWAY</text>
    <ellipse cx="836" cy="980" rx="36" ry="46" fill="{H_SK}" stroke="{INK}" stroke-width="4"/>
  </g>
  <rect x="0" y="1420" width="1080" height="500" fill="#f6d2a0"/>'''))

MINI = ('<svg x="124" y="760" width="352" height="250" viewBox="440 560 600 427" preserveAspectRatio="xMidYMid slice">'
        '<use href="#street" width="1080" height="1920"/>' + car(sticker=False) + '<use href="#drvMad" x="590" y="600" width="360" height="630"/>' + POINT + '</svg>')
STARS = "".join(f'<text x="{150 + i * 64}" y="1080" font-size="58" fill="{"#ffb800" if i == 0 else "#cfd2da"}">★</text>' for i in range(5))
POST = (f'<circle cx="160" cy="720" r="24" fill="{LAV}"/><text x="198" y="732" font-family="Inter" font-weight="700" font-size="30" fill="#14141a">@jess.rides</text>' + MINI + STARS
        + '<text x="130" y="1140" font-family="Inter" font-weight="800" font-size="28" fill="#14141a">KICKED ME OUT 4 FRIES 😤</text>'
        + '<text x="300" y="1250" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="120" fill="#e02838">👁 6M</text>')
S.joinpath("03-post.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe0b0"/>
  {RAYS("#ffb870", 420)}
  <use href="#drvWorry" x="580" y="560" width="400" height="700"/>
  <g transform="translate(700 1010) rotate(14)"><rect x="0" y="0" width="110" height="190" rx="18" fill="#1a1a22" stroke="{INK}" stroke-width="5"/>
    <rect x="10" y="14" width="90" height="162" rx="10" fill="#ffffff"/><text x="55" y="112" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="#e02838">6M</text></g>
  <ellipse cx="752" cy="1196" rx="30" ry="26" fill="#c89068" stroke="{INK}" stroke-width="4"/>
  <g transform="rotate(-4 300 960)"><rect x="90" y="640" width="440" height="680" rx="56" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
    <rect x="110" y="666" width="400" height="628" rx="38" fill="#ffffff"/>{POST}
    <ellipse cx="526" cy="1000" rx="34" ry="42" fill="{H_SK}" stroke="{INK}" stroke-width="4"/></g>
  <rect x="0" y="1360" width="1080" height="560" fill="#f2c88a"/>'''))

S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="320" width="440" height="880" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="320" width="440" height="880" rx="30"/></clipPath>
  <rect x="20" y="320" width="440" height="880" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="320" width="440" height="880" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)">
    <path d="M20 640 L460 640 L460 1200 L20 1200 Z" fill="{CAR_C}" stroke="{INK}" stroke-width="6"/>
    <rect x="50" y="660" width="380" height="330" rx="30" fill="#cfeeff" stroke="{INK}" stroke-width="6"/>
    <use href="#nofood" x="65" y="700" width="350" height="233"/>
    <rect x="400" y="1050" width="50" height="16" rx="8" fill="{CAR_D}" stroke="{INK}" stroke-width="3"/></g>
  <g clip-path="url(#cr)"><svg x="478" y="320" width="440" height="880" viewBox="0 500 600 1200" preserveAspectRatio="xMidYMid slice"><use href="#street" width="1080" height="1920"/></svg>
    <use href="#herSad" x="520" y="660" width="360" height="630"/>{HOLD_FRIES(625, 970)}</g>
  <text x="469" y="560" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="370" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="76" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #12: YOUR VERDICT ⚖️</text>
  <text x="540" y="450" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">Kicked out for fries. She'd paid $40. She posted him.</text>
  <rect x="80" y="620" width="920" height="200" rx="100" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="755" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#ffffff">GUILTY __%</text>
  <rect x="80" y="880" width="920" height="200" rx="100" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="1015" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="#ffffff">NOT GUILTY __%</text>
  <text x="540" y="1300" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="#ffd640">His car, his rules? 👇</text>
  <text x="540" y="1560" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="48" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

# ---------------------------------------------------------------- story
Y = [255, 214, 64]
RED = [255, 90, 90]
GRN = [110, 220, 120]
top = [{"text": "JURY #12", "x": 170, "y": 190, "size": 46, "color": Y, "pop": False}]
T = lambda text, y, size=80, color=None, **k: dict({"text": text, "y": y, "size": size, "max_w": 880, "pop": False}, **({"color": color} if color else {}), **k)
hook = [T("THE DRIVER KICKED", 272, 76), T("HER OUT FOR", 354, 76), T("EATING FRIES", 440, 90, Y)]
PUSH = lambda z0, z1, c=(0.45, 0.5), c1=None: {"z0": z0, "z1": z1, "c0": list(c), "c1": list(c1 or c), "ease": "linear"}
HEAD = T("GUILTY or NOT GUILTY? 👇", 222, 56, Y)
B1, B2, B3, SPL, BTN = 4.6, 4.4, 4.0, 2.3, 1.6          # -> 16.9s
emo = [(150, 1.0, "😡"), (820, 1.3, "🍟"), (230, 1.7, "😡"), (780, 2.1, "😡"), (120, 2.6, "🍟"), (840, 2.9, "😡")]
story = {
 "title": "Jury #12: The Fries", "voice": "am_michael", "speed": 0.9,
 "captions": False, "fade": False, "vignette": 30, "layout": {"cx": 470, "max_w": 880},
 "music_sections": [{"track": "drone", "from": 0.0, "to": 16.9, "fade_in": 0.05, "fade_out": 0.05, "gain": 0.5}],
 "music_volume": 0.5, "ambience": "city", "ambience_volume": 0.14,
 "lines": [
  {"at": 0.4, "text": "The driver kicked her out for eating fries."},
  {"at": 4.8, "text": "She'd paid forty dollars."},
  {"at": 7.2, "text": "She was halfway home."},
  {"at": 9.3, "text": "She posted him online."},
  {"at": 13.3, "text": "Guilty, or not guilty?"}],
 "shots": [
  {"id": "01", "duration": B1, "svg": "scenes/01-street.svg", "motion": PUSH(1.0, 1.06, (0.45, 0.5)), "punch": False,
   "overlays": top + hook, "sfx": [{"name": "slam", "at": 0.05}, {"name": "crunch", "at": 3.4}]},
  {"id": "02", "duration": B2, "svg": "scenes/02-phone.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.5)), "punch": False,
   "overlays": top + [T("SHE PAID $40.", 285, 100, Y), T("SHE WAS HALFWAY HOME", 392, 58)],
   "sfx": [{"name": "pop", "at": 0.3}]},
  {"id": "03", "duration": B3, "svg": "scenes/03-post.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.5)), "punch": False,
   "overlays": top + [T("SHE POSTED HIM.", 285, 84), T("6M VIEWS", 400, 120, RED)]
     + [{"text": e, "x": x, "y": 1250, "size": 90, "vy": -160, "start": st, "end": min(st + 2.5, B3)} for x, st, e in emo],
   "sfx": [{"name": "whoosh", "at": 0.1}] + [{"name": "pop", "at": a} for a in (1.0, 1.3, 1.7, 2.1, 2.6, 2.9)]},
  {"id": "04", "duration": SPL, "svg": "scenes/04-split.svg", "motion": PUSH(1.0, 1.03, (0.45, 0.45)), "punch": False,
   "overlays": [HEAD, T("HIS CAR,", 400, 56, GRN, x=240, max_w=420), T("HIS RULES", 468, 60, GRN, x=240, max_w=420),
                T("SHE PAID FOR", 400, 46, RED, x=698, max_w=420), T("THE RIDE", 468, 60, RED, x=698, max_w=420)],
   "sfx": [{"name": "hit", "at": 0.3}]},
  {"id": "05", "duration": BTN, "image_of": "01", "motion": PUSH(1.03, 1.0, (0.45, 0.5)), "punch": False,
   "overlays": [{"type": "dim", "alpha": 105, "end": BTN - 0.3}, dict(HEAD, end=BTN - 0.3),
        {"type": "button", "text": "GUILTY", "x": 245, "y": 330, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": BTN - 0.3, "pop": False},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 330, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "end": BTN - 0.3, "pop": False},
        T("Send this to the friend who", 425, 40, end=BTN - 0.3),
        T("eats in every car 🍟 · Follow ⚖️", 477, 40, end=BTN - 0.3)]
     + [dict(h, start=BTN - 0.3) for h in top + hook]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
