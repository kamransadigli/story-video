"""JURY #11 The $50 Couch: open-loop structure. Made-up characters only.
Nothing is shown before its beat: no cash before beat 2, no grandma before beat 4, no half-split before beat 5."""
import json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
src = (HERE.parent / "jury-04-tip/make_scenes.py").read_text()   # same face/eye/bust helpers as Jury #4
exec(src[src.index("def face("):src.index("# her: 25")])
exec(src[src.index("def bust("):src.index("JACKET =")])
MOUTH["grin"] = '<path d="M168 194 C182 230 218 230 232 194 Z" fill="#ffffff" stroke="#15141f" stroke-width="4"/><path d="M178 206 C190 222 210 222 222 206" fill="#e86a7a"/>'
MOUTH["worry"] = '<path d="M180 210 C190 202 200 206 206 202 C212 198 218 204 222 208" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>'

# her: 25, dark skin, black hair in a high puff, yellow hoodie
SK, SKD = "#8a5a3a", "#70462a"
PUFF = '<circle cx="200" cy="16" r="62" fill="#1a1212" stroke="#15141f" stroke-width="5"/>'
HF = '<path d="M120 136 C112 62 166 44 206 46 C252 48 290 74 282 136 C272 100 248 82 206 80 C168 82 134 100 120 136 Z" fill="#1a1212" stroke="#15141f" stroke-width="4"/>'
HOOP = '<circle cx="121" cy="184" r="11" fill="none" stroke="#ffd640" stroke-width="4"/><circle cx="279" cy="184" r="11" fill="none" stroke="#ffd640" stroke-width="4"/>'
def her(mood, mouth, look=(0, 0)): return face(SK, SKD, PUFF, HF, eyes("#2a1a10", mood, "#1a1010", look), MOUTH[mouth], HOOP)
HOOD = '<path d="M120 250 C140 300 260 300 280 250" fill="none" stroke="#d8a820" stroke-width="10"/><path d="M180 300 L176 380 M220 300 L224 380" stroke="#ffffff" stroke-width="5"/>'
YEL, YEL_D = "#f2c230", "#d8a820"
# seller: 30, blond messy hair, short beard, gray t-shirt
SL_F = ('<path d="M120 128 C108 60 160 30 206 36 C256 40 296 70 282 128 C274 104 262 96 250 100 L240 84 L222 98 L200 80 L180 98 L160 84 L148 104 C136 104 126 112 120 128 Z" fill="#e8c060" stroke="#15141f" stroke-width="4"/>')
BEARD = '<path d="M128 170 C130 250 270 250 272 170 C262 200 238 214 200 214 C162 214 138 200 128 170 Z" fill="#c8a040" stroke="#15141f" stroke-width="3"/>'
def seller(mood, mouth, look=(0, 0)): return face("#f2c8a4", "#dcac88", "", SL_F, eyes("#4a6a8a", mood, "#a88030", look), MOUTH[mouth], BEARD)
syms = (bust("herJoy", her("confident", "grin"), YEL, HOOD) + bust("herWow", her("shocked", "open"), YEL, HOOD)
        + bust("herWorry", her("sad", "worry", (4, 0)), YEL, HOOD) + bust("herSly", her("calm", "smirk", (6, 0)), YEL, HOOD)
        + bust("selCalm", seller("calm", "flat"), "#9a9aa6") + bust("selSad", seller("sad", "frown", (0, 4)), "#9a9aa6")
        + bust("selShock", seller("shocked", "open", (-4, 0)), "#9a9aa6"))
STACK = f'''<symbol id="stack" viewBox="0 0 200 120" overflow="visible">
    {"".join(f'<rect x="0" y="{y}" width="200" height="22" rx="4" fill="{c}" stroke="{INK}" stroke-width="3"/>' for y, c in ((96, "#7ab87a"), (76, "#8ac88a"), (56, "#7ab87a"), (36, "#8ac88a"), (16, "#9ad49a")))}
    <rect x="0" y="0" width="200" height="30" rx="4" fill="#a8e0a8" stroke="{INK}" stroke-width="3"/>
    <circle cx="100" cy="15" r="11" fill="#d8f0d8" stroke="#3a7a3a" stroke-width="3"/><text x="100" y="22" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="20" fill="#1f5a2a">$</text>
    <rect x="80" y="0" width="40" height="118" fill="#ffffff" opacity="0.85" stroke="{INK}" stroke-width="2"/>
  </symbol>'''
GRANNY = f'''<symbol id="granny" viewBox="0 0 360 440" overflow="visible">
    <rect width="360" height="440" rx="16" fill="#d8a848" stroke="{INK}" stroke-width="6"/><rect x="26" y="26" width="308" height="388" fill="#fbe8c8" stroke="#a87a30" stroke-width="4"/>
    <path d="M60 414 L60 340 C60 300 110 286 180 284 C250 286 300 300 300 340 L300 414 Z" fill="#f29ab8" stroke="{INK}" stroke-width="4"/>
    <ellipse cx="180" cy="200" rx="78" ry="90" fill="#f4d0b4" stroke="{INK}" stroke-width="4"/>
    {"".join(f'<circle cx="{180 + 82 * math.cos(a / 9 * math.pi):.0f}" cy="{168 - 70 * math.sin(a / 9 * math.pi):.0f}" r="26" fill="#ffffff" stroke="#c8c8d0" stroke-width="3"/>' for a in range(0, 10))}
    <g fill="none" stroke="#6a4a8a" stroke-width="5"><circle cx="150" cy="200" r="22"/><circle cx="210" cy="200" r="22"/><path d="M172 200 L188 200"/></g>
    <path d="M140 200 C146 192 154 192 160 200 M200 200 C206 192 214 192 220 200" stroke="{INK}" stroke-width="4" fill="none"/>
    <path d="M152 240 C166 258 194 258 208 240" fill="none" stroke="#a8465a" stroke-width="5" stroke-linecap="round"/>
    <ellipse cx="128" cy="232" rx="14" ry="8" fill="#f0a0a0" opacity="0.5"/><ellipse cx="232" cy="232" rx="14" ry="8" fill="#f0a0a0" opacity="0.5"/>
  </symbol>'''
extra = STACK + GRANNY + f'''
  <symbol id="apt" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#ffe6cc"/>
    <g fill="#ffd8b8">{"".join(f'<rect x="{x}" y="0" width="40" height="1200"/>' for x in range(20, 1080, 100))}</g>
    <rect x="620" y="480" width="300" height="340" rx="12" fill="#cfeefc" stroke="#c08a5a" stroke-width="14"/><path d="M770 480 L770 820 M620 650 L920 650" stroke="#c08a5a" stroke-width="10"/>
    <g fill="#5ab060" stroke="{INK}" stroke-width="3"><ellipse cx="700" cy="800" rx="40" ry="24"/><ellipse cx="740" cy="780" rx="30" ry="20"/></g><rect x="680" y="800" width="70" height="50" fill="#d87a4a" stroke="{INK}" stroke-width="4"/>
    <rect x="120" y="540" width="200" height="150" fill="#fff6e0" stroke="#c08a5a" stroke-width="10"/><circle cx="220" cy="600" r="40" fill="#ff9a6a"/>
    <rect x="0" y="1180" width="1080" height="740" fill="#d89a5a"/><g stroke="#c08048" stroke-width="4">{"".join(f'<path d="M0 {y} L1080 {y}"/>' for y in range(1260, 1920, 80))}</g>
    <ellipse cx="540" cy="800" rx="640" ry="560" fill="#fff8e0" opacity="0.4" filter="url(#blur)"/>
  </symbol>
  <symbol id="sold" viewBox="0 0 240 170" overflow="visible">
    <g transform="rotate(-8 120 85)"><rect width="240" height="170" rx="18" fill="#ffd640" stroke="{INK}" stroke-width="6"/>
    <text x="120" y="64" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="54" fill="#d22832">SOLD</text>
    <text x="120" y="148" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="88" fill="#14141a">$50</text></g>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + extra + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
CG, CGD = "#6aa86a", "#4a8a52"   # worn green couch
PATCH = '<rect x="{x}" y="{y}" width="56" height="44" rx="6" fill="#8ac07a" stroke="#15141f" stroke-width="3" stroke-dasharray="6 5"/>'
COUCH_BACK = f'<rect x="80" y="880" width="840" height="260" rx="50" fill="{CG}" stroke="{INK}" stroke-width="7"/>' + PATCH.format(x=600, y=930)
def couch_front(left_cushion=True):
    lc = (f'<rect x="200" y="1080" width="300" height="120" rx="30" fill="{CG}" stroke="{INK}" stroke-width="6"/>' if left_cushion else "")
    return (lc + f'<rect x="500" y="1080" width="300" height="120" rx="30" fill="{CG}" stroke="{INK}" stroke-width="6"/>' + PATCH.format(x=660, y=1110)
            + f'<rect x="200" y="1190" width="600" height="110" rx="20" fill="{CGD}" stroke="{INK}" stroke-width="6"/>'
            + f'<rect x="60" y="960" width="160" height="340" rx="50" fill="{CG}" stroke="{INK}" stroke-width="7"/><rect x="780" y="960" width="160" height="340" rx="50" fill="{CG}" stroke="{INK}" stroke-width="7"/>'
            + '<path d="M110 1300 L100 1340 M890 1300 L900 1340" stroke="#6a4a2a" stroke-width="16" stroke-linecap="round"/>')
ARMS_UP = (f'<path d="M420 870 C360 820 330 760 320 690" fill="none" stroke="{YEL_D}" stroke-width="46" stroke-linecap="round"/><ellipse cx="318" cy="672" rx="28" ry="32" fill="{SK}" stroke="{INK}" stroke-width="4"/>'
           f'<path d="M740 870 C800 820 830 760 840 690" fill="none" stroke="{YEL_D}" stroke-width="46" stroke-linecap="round"/><ellipse cx="842" cy="672" rx="28" ry="32" fill="{SK}" stroke="{INK}" stroke-width="4"/>')
S.joinpath("01-couch.svg").write_text(svg(f'''  <use href="#apt" width="1080" height="1920"/>
  {COUCH_BACK}
  <clipPath id="cb"><rect width="1080" height="1200"/></clipPath><g clip-path="url(#cb)"><use href="#herJoy" x="380" y="610" width="400" height="700"/></g>
  {ARMS_UP}
  {couch_front()}
  <use href="#sold" x="40" y="960" width="230" height="163"/>'''))
STACKS = "".join(f'<use href="#stack" x="{x}" y="{y}" width="130" height="78"/>' for x, y in ((220, 1100), (350, 1100), (230, 1050), (360, 1050), (290, 1006)))
S.joinpath("02-cash.svg").write_text(svg(f'''  <use href="#apt" width="1080" height="1920"/>
  {COUCH_BACK}
  <clipPath id="cb"><rect width="1080" height="1200"/></clipPath><g clip-path="url(#cb)"><use href="#herWow" x="540" y="560" width="400" height="700"/></g>
  <rect x="210" y="1100" width="290" height="100" fill="#5a3a24" stroke="{INK}" stroke-width="5"/>
  {STACKS}
  {couch_front(False)}
  <g transform="rotate(-28 360 900)"><rect x="200" y="840" width="300" height="120" rx="30" fill="{CG}" stroke="{INK}" stroke-width="6"/></g>
  <path d="M600 880 C520 860 470 840 440 820" fill="none" stroke="{YEL_D}" stroke-width="44" stroke-linecap="round"/><ellipse cx="436" cy="816" rx="26" ry="24" fill="{SK}" stroke="{INK}" stroke-width="4"/>
  <g fill="#ffd640">{"".join(f'<path d="M{330 + 160 * math.cos(a):.0f} {1020 + 110 * math.sin(a):.0f} l10 -24 l10 24 l24 10 l-24 10 l-10 24 l-10 -24 l-24 -10 Z"/>' for a in (3.6, 4.4, 5.4))}</g>'''))
S.joinpath("03-call.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe6cc"/>
  <clipPath id="cl"><rect x="20" y="520" width="440" height="760" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="520" width="440" height="760" rx="30"/></clipPath>
  <rect x="20" y="520" width="440" height="760" rx="30" fill="#fff4d8" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="520" width="440" height="760" rx="30" fill="#dceeff" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><use href="#herWorry" x="40" y="620" width="380" height="665"/>
    <path d="M330 900 C370 860 370 800 340 760" fill="none" stroke="{YEL_D}" stroke-width="40" stroke-linecap="round"/>
    <rect x="300" y="700" width="50" height="96" rx="10" fill="#22222a" stroke="{INK}" stroke-width="4"/><ellipse cx="334" cy="770" rx="24" ry="22" fill="{SK}" stroke="{INK}" stroke-width="4"/>
    <use href="#stack" x="60" y="1130" width="150" height="90"/><use href="#stack" x="200" y="1150" width="150" height="90"/></g>
  <g clip-path="url(#cr)"><use href="#selCalm" x="510" y="620" width="380" height="665"/>
    <path d="M600 900 C560 860 560 800 590 760" fill="none" stroke="#9a9aa6" stroke-width="40" stroke-linecap="round"/>
    <rect x="580" y="700" width="50" height="96" rx="10" fill="#22222a" stroke="{INK}" stroke-width="4"/><ellipse cx="596" cy="770" rx="24" ry="22" fill="#f2c8a4" stroke="{INK}" stroke-width="4"/></g>
  <circle cx="469" cy="600" r="56" fill="#4adf6a" stroke="{INK}" stroke-width="6"/><text x="469" y="622" text-anchor="middle" font-size="60">📞</text>'''))
S.joinpath("04-grandma.svg").write_text(svg(f'''  <use href="#apt" width="1080" height="1920"/>
  <use href="#selSad" x="500" y="560" width="400" height="700"/>
  <g transform="translate(120 600) rotate(-4)"><use href="#granny" width="380" height="464"/></g>
  <path d="M560 940 C520 980 480 1000 460 1010" fill="none" stroke="#9a9aa6" stroke-width="44" stroke-linecap="round"/><ellipse cx="456" cy="1010" rx="26" ry="24" fill="#f2c8a4" stroke="{INK}" stroke-width="4"/>
  <rect x="0" y="1180" width="1080" height="40" fill="#b07a40" stroke="{INK}" stroke-width="5"/>
  <g transform="translate(480 1090) rotate(-6)"><path d="M0 0 L380 0 L380 220 L0 220 Z" fill="#f6ead0" stroke="{INK}" stroke-width="6"/><path d="M0 0 L190 110 L380 0" fill="none" stroke="{INK}" stroke-width="5"/>
    <text x="190" y="190" text-anchor="middle" font-family="Marker" font-size="44" fill="#2a3a8a">Grandma's savings</text></g>'''))
S.joinpath("05-half.svg").write_text(svg(f'''  <use href="#apt" width="1080" height="1920"/>
  <rect x="560" y="420" width="380" height="900" fill="#a86a3a" stroke="{INK}" stroke-width="8"/><rect x="590" y="450" width="320" height="870" fill="#f6dcb0"/>
  <use href="#selShock" x="560" y="560" width="380" height="665"/>
  <use href="#stack" x="40" y="980" width="160" height="96"/>
  <use href="#herSly" x="60" y="600" width="400" height="700"/>
  <path d="M90 900 C70 960 80 1010 110 1040" fill="none" stroke="{YEL_D}" stroke-width="44" stroke-linecap="round"/>
  <path d="M430 900 C480 930 520 950 560 960" fill="none" stroke="{YEL_D}" stroke-width="44" stroke-linecap="round"/>
  <g transform="translate(540 900) rotate(-8)"><use href="#stack" width="170" height="102"/></g>
  <ellipse cx="560" cy="964" rx="28" ry="24" fill="{SK}" stroke="{INK}" stroke-width="4"/>
  <rect x="0" y="1300" width="1080" height="620" fill="#d89a5a"/>'''))
S.joinpath("06-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#fff0e0"/>
  <clipPath id="cl"><rect x="20" y="320" width="440" height="880" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="320" width="440" height="880" rx="30"/></clipPath>
  <rect x="20" y="320" width="440" height="880" rx="30" fill="#b8e8b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="320" width="440" height="880" rx="30" fill="#ffb8b8" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><use href="#herJoy" x="40" y="680" width="380" height="665"/><use href="#sold" x="120" y="920" width="240" height="170"/></g>
  <g clip-path="url(#cr)"><g transform="translate(528 600) rotate(4)"><use href="#granny" width="340" height="415"/></g></g>
  <text x="469" y="560" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="370" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="76" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #11: YOUR VERDICT ⚖️</text>
  <text x="540" y="450" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">$5,000 in a $50 couch. She gave back half.</text>
  <rect x="80" y="620" width="920" height="200" rx="100" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="755" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#ffffff">GUILTY __%</text>
  <rect x="80" y="880" width="920" height="200" rx="100" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="1015" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="#ffffff">NOT GUILTY __%</text>
  <text x="540" y="1300" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="56" fill="#ffd640">How much would YOU give back? 👇</text>
  <text x="540" y="1560" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="48" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

# ---------------------------------------------------------------- story
Y = [255, 214, 64]
RED = [255, 90, 90]
GRN = [110, 220, 120]
CASH = [120, 230, 120]
top = [{"text": "JURY #11", "x": 170, "y": 190, "size": 46, "color": Y, "pop": False}]
T = lambda text, y, size=80, color=None, **k: dict({"text": text, "y": y, "size": size, "max_w": 880, "pop": False}, **({"color": color} if color else {}), **k)
hook = [T("SHE BOUGHT A USED", 285, 72), T("COUCH FOR $50", 392, 90, Y)]
PUSH = lambda z0, z1, c=(0.45, 0.5), c1=None: {"z0": z0, "z1": z1, "c0": list(c), "c1": list(c1 or c), "ease": "linear"}
HEAD = T("GUILTY or NOT GUILTY? 👇", 222, 56, Y)
B, SPL, BTN = 3.5, 2.0, 1.4          # 5 beats -> 17.5, + ending 3.4 -> 20.9s
story = {
 "title": "Jury #11: The $50 Couch", "voice": "am_michael", "speed": 0.9,
 "captions": False, "fade": False, "vignette": 30, "layout": {"cx": 470, "max_w": 880},
 "music_sections": [{"track": "playful", "from": 0.0, "to": 10.5, "fade_out": 0.5, "gain": 0.7},
                    {"track": "piano", "from": 10.5, "to": 14.0, "fade_in": 0.3, "fade_out": 0.4, "gain": 0.8},
                    {"track": "drone", "from": 14.0, "to": 20.9, "fade_in": 0.3, "fade_out": 0.05, "gain": 0.55}],
 "silence": [[15.27, 15.77]],
 "music_volume": 0.5,
 "lines": [
  {"at": 0.3, "text": "She bought a used couch for fifty dollars."},
  {"at": 3.7, "text": "Inside, she found five thousand dollars in cash."},
  {"at": 7.5, "text": "She called the seller."},
  {"at": 10.7, "text": "It was his late grandma's life savings."},
  {"at": 14.2, "text": "She gave back…", "say": "She gave back..."},
  {"at": 15.85, "text": "half.", "say": "Half."},
  {"at": 17.7, "text": "Guilty, or not guilty?"}],
 "shots": [
  {"id": "01", "duration": B, "svg": "scenes/01-couch.svg", "motion": PUSH(1.0, 1.05, (0.47, 0.5)), "punch": False,
   "overlays": top + hook, "sfx": [{"name": "poof", "at": 0.05}]},
  {"id": "02", "duration": B, "svg": "scenes/02-cash.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.5)), "punch": False,
   "overlays": top + [T("INSIDE:", 285, 76), T("$5,000 CASH", 395, 110, CASH)],
   "sfx": [{"name": "poof", "at": 0.05}, {"name": "sting", "at": 0.25}]},
  {"id": "03", "duration": B, "svg": "scenes/03-call.svg", "motion": PUSH(1.0, 1.04, (0.45, 0.5)), "punch": False,
   "overlays": top + [T("SHE CALLED", 290, 96), T("THE SELLER", 395, 96, Y)],
   "sfx": [{"name": "ring", "at": 0.1}]},
  {"id": "04", "duration": B, "svg": "scenes/04-grandma.svg", "motion": PUSH(1.0, 1.05, (0.42, 0.5)), "punch": False,
   "overlays": top + [T("IT WAS HIS GRANDMA'S", 290, 62), T("LIFE SAVINGS", 392, 100, Y)]},
  {"id": "05", "duration": B, "svg": "scenes/05-half.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.5)), "punch": False,
   "overlays": top + [T("SHE GAVE BACK…", 285, 84), T("HALF", 410, 150, RED)],
   "sfx": [{"name": "scratch", "at": 1.75}]},
  {"id": "06", "duration": SPL, "svg": "scenes/06-split.svg", "motion": PUSH(1.0, 1.03, (0.45, 0.45)), "punch": False,
   "overlays": [HEAD, T("SHE BOUGHT", 400, 50, GRN, x=240, max_w=420), T("THE COUCH", 465, 54, GRN, x=240, max_w=420),
                T("IT WASN'T", 400, 50, RED, x=698, max_w=420), T("HER MONEY", 465, 54, RED, x=698, max_w=420)],
   "sfx": [{"name": "hit", "at": 0.2}]},
  {"id": "07", "duration": BTN, "image_of": "01", "motion": PUSH(1.05, 1.0, (0.47, 0.5)), "punch": False,
   "overlays": [{"type": "dim", "alpha": 105, "end": BTN - 0.3}, dict(HEAD, end=BTN - 0.3),
        {"type": "button", "text": "GUILTY", "x": 245, "y": 330, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": BTN - 0.3, "pop": False},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 330, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "end": BTN - 0.3, "pop": False},
        T("Send this to the friend who'd", 425, 40, end=BTN - 0.3),
        T("keep it all 😭 · Follow ⚖️", 477, 40, end=BTN - 0.3)]
     + [dict(h, start=BTN - 0.3) for h in top + hook]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
