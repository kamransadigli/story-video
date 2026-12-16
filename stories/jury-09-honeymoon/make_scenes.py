"""JURY #9 The Honeymoon Seat: scenes + story. Made-up characters only."""
import json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
# same face/eyes/bust helpers and cabin as Jury #3 (The Window Seat)
src = (HERE.parent / "jury-03-seat/make_scenes.py").read_text()
exec(src[src.index("def face("):src.index("syms = ")])
ex = src[src.index("extra = f'''"):src.index('(HERE / "scenes/_defs.svg")')]
exec(ex)
cabin_defs = extra[:extra.index('<symbol id="pass"')]          # bgBlur + cabin + seatBack

MOUTH["plead"] = '<ellipse cx="200" cy="208" rx="12" ry="10" fill="#5a1a24" stroke="#15141f" stroke-width="3"/><path d="M178 196 C186 190 194 192 198 196 M202 196 C206 192 214 190 222 196" fill="none" stroke="#8a3a3a" stroke-width="3"/>'
MOUTH["smirk"] = '<path d="M180 204 C194 210 210 206 224 196" fill="none" stroke="#a8465a" stroke-width="5" stroke-linecap="round"/>'
# her: 25, curly dark-brown bob, mustard sweater, arms crossed, calm
SK, SKD = "#d8a47a", "#bc8a60"
HB = HER_B.replace("#1c1418", "#5a3018")
HF = HER_F.replace("#1c1418", "#5a3018") + "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="#5a3018"/>' for x, y in [(118, 110), (136, 72), (170, 50), (210, 44), (248, 54), (278, 84), (290, 124)])
def woman(turn=0): return face(SK, SKD, HB, HF, eyes("#3a2214", "calm"), MOUTH["calm"], "", turn)
MUST, MUST_D = "#e8aa3a", "#d89a2a"
ARMS2 = ARMS.replace("#2f9a9a", MUST_D).replace("#37aeae", MUST).replace("#c48a62", SK)
NOARCS = ('<g fill="none" stroke="#15141f" stroke-width="7" stroke-linecap="round"><path d="M86 100 C70 130 70 160 86 190"/><path d="M62 90 C40 130 40 170 62 200"/>'
          '<path d="M314 100 C330 130 330 160 314 190"/><path d="M338 90 C360 130 360 170 338 200"/></g>')
# bride: dark skin, black hair with small veil, white top, pink "BRIDE" sash
BRB = ('<path d="M110 120 C70 260 60 420 60 520 L340 520 C340 420 330 260 290 120 Z" fill="#ffffff" opacity="0.6" stroke="#d8d8e8" stroke-width="4"/>'
       '<path d="M110 160 C96 64 150 34 204 34 C262 36 308 70 292 160 L296 250 L104 250 Z" fill="#141010" stroke="#15141f" stroke-width="5"/>')
BRF = '<path d="M120 138 C114 62 164 44 210 46 C256 48 290 74 282 138 C268 98 236 82 200 82 C166 84 136 104 120 138 Z" fill="#141010" stroke="#15141f" stroke-width="4"/>'
def bride(mood="sad", mouth="plead", turn=-14): return face("#8a5a3a", "#70462a", BRB, BRF, eyes("#2a1a10", mood), MOUTH[mouth], "", turn)
SASH = ('<g transform="rotate(38 200 470)"><rect x="40" y="420" width="320" height="96" fill="#ff6aa8" stroke="#15141f" stroke-width="5"/>'
        '<text x="200" y="494" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="74" fill="#ffffff" stroke="#15141f" stroke-width="3">BRIDE</text></g>')
# groom: fair skin, ginger hair, white "GROOM" cap, navy t-shirt
GRF = '<path d="M124 130 C118 110 130 96 150 96 L250 96 C270 96 282 110 276 130" fill="#c8682a" stroke="#15141f" stroke-width="4"/>'
CAP = ('<path d="M104 110 C104 10 296 10 296 110 Z" fill="#ffffff" stroke="#15141f" stroke-width="5"/>'
       '<path d="M96 110 C150 132 250 132 304 110 L314 128 C250 156 150 156 86 128 Z" fill="#f0f0f6" stroke="#15141f" stroke-width="5"/>'
       '<text x="200" y="96" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="62" fill="#14141a">GROOM</text>')
def groom(mood="sad", mouth="plead", turn=-14): return face("#f0c8a4", "#d8a882", "", GRF + CAP, eyes("#3a5a8a", mood), MOUTH[mouth], "", turn)
syms = (bust("herNo", woman(), MUST, "", ARMS2 + NOARCS) + bust("herCalm", woman(), MUST, "", ARMS2)
        + bust("brideP", bride(), "#ffffff", "", SASH) + bust("groomP", groom(), "#2a3a6a")
        + bust("brideS", bride("sad", "frown", 0), "#ffffff", "", SASH) + bust("groomS", groom("sad", "frown", 0), "#2a3a6a")
        + bust("groomF", groom("calm", "smirk", 0), "#2a3a6a")
        + bust("bigA", face("#e0a87c", "#c88e64", "", BOY_F.replace("#6a3a1e", "#3a2a1a"), eyes("#3a2214", "calm"), MOUTH["calm"]), "#7a9a4a")
        + bust("bigB", face("#b07850", "#94603c", "", HER_F.replace("#1c1418", "#8a8a90"), eyes("#3a2214", "calm"), MOUTH["calm"]), "#9a5ab0"))
PASS = f'''
  <symbol id="pass9" viewBox="0 0 760 440" overflow="visible">
    <rect width="760" height="440" rx="34" fill="#ffffff" stroke="{INK}" stroke-width="7"/>
    <path d="M0 34 C0 15 15 0 34 0 L726 0 C745 0 760 15 760 34 L760 96 L0 96 Z" fill="#2f62a8"/>
    <text x="40" y="66" font-family="Oswald" font-weight="700" font-size="42" fill="#ffffff">BOARDING PASS ✈️</text>
    <text x="40" y="150" font-family="Inter" font-weight="600" font-size="30" fill="#7a7a86">PASSENGER  M. ALVAREZ</text>
    <text x="40" y="240" font-family="Oswald" font-weight="700" font-size="76" fill="#14141a">SEAT 22C · AISLE</text>
    <path d="M40 280 L720 280" stroke="#cfd2da" stroke-width="4" stroke-dasharray="14 10"/>
    <rect x="40" y="300" width="330" height="116" rx="22" fill="#2a9a4a" stroke="{INK}" stroke-width="5"/>
    <text x="205" y="388" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="92" fill="#ffffff">+$60</text>
    <text x="400" y="352" font-family="Inter" font-weight="700" font-size="34" fill="#14141a">PAID EXTRA</text>
    <text x="400" y="396" font-family="Inter" font-weight="600" font-size="30" fill="#7a7a86">for the aisle</text>
  </symbol>
  <symbol id="midRow" viewBox="0 0 900 520" overflow="visible">
    <use href="#seatBack" x="0" y="40" width="300" height="525"/><use href="#seatBack" x="300" y="40" width="300" height="525"/><use href="#seatBack" x="600" y="40" width="300" height="525"/>
    <rect x="335" y="250" width="230" height="300" rx="20" fill="#ffd640" opacity="0.35"/>
    <use href="#bigA" x="-30" y="80" width="420" height="735"/><use href="#bigB" x="510" y="80" width="420" height="735"/>
    <rect x="330" y="230" width="240" height="320" rx="24" fill="none" stroke="#ffd640" stroke-width="12" stroke-dasharray="26 14"/>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + cabin_defs + PASS + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
FLOOR = f'<rect x="0" y="1310" width="1080" height="610" fill="#2f62a8" stroke="{INK}" stroke-width="6"/><rect x="0" y="1310" width="1080" height="40" fill="#24508a"/>'
FRAME0 = f'''  <use href="#cabin" width="1080" height="1920"/>
  <use href="#seatBack" x="20" y="600" width="440" height="770"/>
  <use href="#herNo" x="30" y="640" width="420" height="735"/>
  <use href="#groomP" x="560" y="486" width="380" height="665"/>
  <path d="M640 790 C600 760 540 760 480 790" stroke="#2a3a6a" stroke-width="44" stroke-linecap="round" fill="none"/>
  <ellipse cx="474" cy="792" rx="26" ry="22" fill="#f0c8a4" stroke="{INK}" stroke-width="4"/><path d="M456 790 L418 794" stroke="#f0c8a4" stroke-width="14" stroke-linecap="round"/>
  <use href="#brideP" x="400" y="620" width="380" height="665"/>
  {FLOOR}'''
S.joinpath("01-cabin.svg").write_text(svg(FRAME0))
S.joinpath("02-pass.svg").write_text(svg(f'''  <use href="#cabin" width="1080" height="1920"/>
  <rect width="1080" height="1920" fill="#fff6e4" opacity="0.3"/>
  <g transform="translate(70 560) rotate(-3 380 220)"><use href="#pass9" width="760" height="440"/></g>
  <g transform="translate(60 1000)"><use href="#midRow" width="780" height="450"/></g>
  <g transform="translate(400 1110)"><rect width="140" height="54" rx="14" fill="#ffd640" stroke="{INK}" stroke-width="4"/><text x="70" y="40" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" fill="#14141a">MIDDLE</text></g>
  {FLOOR}'''))
POST = ('<svg x="100" y="660" width="400" height="380" viewBox="40 560 700 665" preserveAspectRatio="xMidYMid slice"><use href="#cabin" width="1080" height="1920"/>'
        '<use href="#seatBack" x="20" y="600" width="440" height="770"/><use href="#herCalm" x="30" y="640" width="420" height="735"/></svg>'
        '<circle cx="300" cy="850" r="50" fill="#000000" opacity="0.45"/><path d="M284 824 L284 876 L328 850 Z" fill="#ffffff"/>'
        '<text x="300" y="1150" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="120" fill="#e02838">👁 10M</text>'
        '<text x="300" y="1200" text-anchor="middle" font-family="Inter" font-weight="700" font-size="32" fill="#7a7a86">views</text>')
S.joinpath("03-film.svg").write_text(svg(f'''  <use href="#cabin" width="1080" height="1920"/>
  <use href="#groomF" x="540" y="500" width="400" height="700"/>
  <path d="M640 1000 C600 980 560 960 530 950" stroke="#2a3a6a" stroke-width="54" stroke-linecap="round" fill="none"/>
  <g transform="rotate(-4 300 940)"><rect x="80" y="610" width="440" height="640" rx="56" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
    <rect x="100" y="636" width="400" height="588" rx="38" fill="#ffffff"/>{POST}
    <circle cx="460" cy="680" r="12" fill="#ff3040"/>
    <ellipse cx="516" cy="960" rx="34" ry="42" fill="#f0c8a4" stroke="{INK}" stroke-width="4"/></g>
  {FLOOR}'''))
S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="320" width="440" height="880" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="320" width="440" height="880" rx="30"/></clipPath>
  <rect x="20" y="320" width="440" height="880" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="320" width="440" height="880" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><g transform="translate(40 600) rotate(-8 200 120) scale(0.52)"><use href="#pass9" width="760" height="440"/></g>
    <rect x="70" y="860" width="340" height="160" rx="30" fill="#2a9a4a" stroke="{INK}" stroke-width="6"/>
    <text x="240" y="972" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#ffffff">+$60</text></g>
  <g clip-path="url(#cr)"><use href="#groomS" x="680" y="600" width="260" height="455"/><use href="#brideS" x="470" y="640" width="260" height="455"/>
    <text x="698" y="640" text-anchor="middle" font-size="80">💔</text></g>
  <text x="469" y="560" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="370" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #9: YOUR VERDICT ⚖️</text>
  <text x="540" y="450" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">She wouldn't swap seats with a honeymoon couple.</text>
  <rect x="80" y="620" width="920" height="200" rx="100" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="755" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#ffffff">GUILTY __%</text>
  <rect x="80" y="880" width="920" height="200" rx="100" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="1015" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="#ffffff">NOT GUILTY __%</text>
  <text x="540" y="1300" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="#ffd640">Would you swap? 👇</text>
  <text x="540" y="1560" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="48" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

# ---------------------------------------------------------------- story
Y = [255, 214, 64]
RED = [255, 90, 90]
GRN = [110, 220, 120]
top = [{"text": "JURY #9", "x": 160, "y": 190, "size": 46, "color": Y, "pop": False}]
T = lambda text, y, size=80, color=None, **k: dict({"text": text, "y": y, "size": size, "max_w": 880, "pop": False}, **({"color": color} if color else {}), **k)
hook = [T("SHE REFUSED TO SWAP", 272, 64), T("SEATS WITH A COUPLE", 346, 64), T("ON THEIR HONEYMOON", 422, 64, Y)]
PUSH = lambda z0, z1, c=(0.45, 0.5), c1=None: {"z0": z0, "z1": z1, "c0": list(c), "c1": list(c1 or c), "ease": "linear"}
HEAD = T("GUILTY or NOT GUILTY? 👇", 222, 56, Y)
B1, B2, B3, SPL, BTN = 5.0, 4.0, 4.0, 2.3, 1.6          # -> 16.9s
emo = [(150, 0.4, "😡"), (820, 0.7, "😡"), (230, 1.2, "😤"), (780, 1.7, "😡"), (120, 2.3, "😤"), (840, 2.7, "😡")]
story = {
 "title": "Jury #9: The Honeymoon Seat", "voice": "am_michael", "speed": 0.9,
 "captions": False, "fade": False, "vignette": 40, "layout": {"cx": 470, "max_w": 880},
 "music_sections": [{"track": "drone", "from": 0.0, "to": 16.9, "fade_in": 0.05, "fade_out": 0.05, "gain": 0.6}],
 "music_volume": 0.5, "ambience": "cabin", "ambience_volume": 0.14,
 "lines": [
  {"at": 0.4, "text": "She refused to swap seats with a couple on their honeymoon."},
  {"at": 5.2, "text": "She paid extra for her aisle."},
  {"at": 9.3, "text": "He filmed her."},
  {"at": 13.5, "text": "Guilty, or not guilty?"}],
 "shots": [
  {"id": "01", "duration": B1, "svg": "scenes/01-cabin.svg", "motion": PUSH(1.0, 1.06, (0.45, 0.5)), "punch": False,
   "overlays": top + hook, "sfx": [{"name": "chime", "at": 0.05}]},
  {"id": "02", "duration": B2, "svg": "scenes/02-pass.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.47)), "punch": False,
   "overlays": top + [T("SHE PAID EXTRA", 290, 86), T("FOR HER AISLE", 385, 86, Y)]},
  {"id": "03", "duration": B3, "svg": "scenes/03-film.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.48)), "punch": False,
   "overlays": top + [T("HE FILMED HER.", 285, 76), T("10M VIEWS", 395, 110, RED)]
     + [{"text": e, "x": x, "y": 1250, "size": 90, "vy": -160, "start": st, "end": min(st + 2.5, B3)} for x, st, e in emo],
   "sfx": [{"name": "shutter", "at": 0.3}] + [{"name": "pop", "at": a} for a in (0.5, 0.8, 1.3, 1.8, 2.4)]},
  {"id": "04", "duration": SPL, "svg": "scenes/04-split.svg", "motion": PUSH(1.0, 1.03, (0.45, 0.45)), "punch": False,
   "overlays": [HEAD, T("SHE PAID", 400, 60, GRN, x=240, max_w=420), T("FOR IT", 470, 68, GRN, x=240, max_w=420),
                T("IT'S THEIR", 400, 56, RED, x=698, max_w=420), T("HONEYMOON", 470, 50, RED, x=698, max_w=420)],
   "sfx": [{"name": "hit", "at": 0.5}]},
  {"id": "05", "duration": BTN, "image_of": "01", "motion": PUSH(1.03, 1.0, (0.45, 0.5)), "punch": False,
   "overlays": [{"type": "dim", "alpha": 105, "end": BTN - 0.3}, dict(HEAD, end=BTN - 0.3),
        {"type": "button", "text": "GUILTY", "x": 245, "y": 330, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": BTN - 0.3, "pop": False},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 330, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "end": BTN - 0.3, "pop": False},
        T("Send this to the friend who'd", 425, 40, x=400, end=BTN - 0.3),
        T("never swap 😭 · Follow ⚖️", 477, 40, x=400, end=BTN - 0.3)]
     + [dict(h, start=BTN - 0.3) for h in top + hook]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
