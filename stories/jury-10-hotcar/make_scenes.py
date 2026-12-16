"""JURY #10 The Hot Car: scenes + story. Made-up characters only. The dog is safe and happy in every shot."""
import json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
# same face/eye/mouth/bust helpers as Jury #4 (The $0 Tip)
src = (HERE.parent / "jury-04-tip/make_scenes.py").read_text()
exec(src[src.index("def face("):src.index("# her: 25")])
exec(src[src.index("def bust("):src.index("JACKET =")])

# her: 25, auburn wavy hair, freckles, green t-shirt, determined
HB = src[src.index("HER_B = '") + 9:src.index("'\nHER_F")].replace("#d8a648", "#a8481e")
HF = ('<path d="M120 134 C112 58 168 40 214 42 C258 44 288 70 282 134 C270 96 236 80 210 80 C206 104 170 120 120 134 Z" fill="#a8481e" stroke="#15141f" stroke-width="4"/>')
FRECK = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#c07850"/>' for x, y in [(150, 176), (160, 168), (168, 180), (232, 168), (242, 178), (250, 170)])
def woman(mood="confident", mouth="flat", look=(0, 0)): return face("#f2c8a8", "#dcac88", HB, HF, eyes("#3a6a4a", mood, "#7a3010", look), MOUTH[mouth], FRECK)
# owner: 40s, balding with brown sides, mustache, blue polo, furious
OW_F = ('<path d="M118 150 C112 110 120 90 136 82 L144 150 Z M282 150 C288 110 280 90 264 82 L256 150 Z" fill="#6a4a30" stroke="#15141f" stroke-width="3"/>'
        '<path d="M150 70 C180 56 220 56 250 70" stroke="#e0a880" stroke-width="5" fill="none"/>')
MUST = '<path d="M168 186 C180 176 196 180 200 186 C204 180 220 176 232 186 C222 196 178 196 168 186 Z" fill="#5a3a24" stroke="#15141f" stroke-width="3"/>'
def owner(mood="annoyed", mouth="open", look=(-5, 0)): return face("#e8b48c", "#cc9670", "", OW_F, eyes("#3a2a1a", mood, "#4a3020", look), MOUTH[mouth], MUST)
POLO = '<path d="M160 246 L200 290 L240 246" fill="#ffffff" stroke="#15141f" stroke-width="3"/><circle cx="200" cy="300" r="5" fill="#ffffff"/>'
GREEN, GREEN_D = "#4aaa6a", "#3a8a54"
syms = (bust("herD", woman(), GREEN) + bust("herHug", woman("calm", "smirk"), GREEN)
        + bust("ownMad", owner(), "#3a6ac0", POLO) + bust("ownSmug", owner("confident", "smirk", (0, 0)), "#3a6ac0", POLO))

DOG = f'''<symbol id="dog" viewBox="0 0 300 260" overflow="visible">
    <path d="M250 170 C290 150 300 120 288 104" stroke="#d89a38" stroke-width="22" stroke-linecap="round" fill="none"/>
    <ellipse cx="160" cy="190" rx="110" ry="70" fill="#e8b450" stroke="{INK}" stroke-width="5"/>
    <ellipse cx="110" cy="110" rx="86" ry="78" fill="#f0c060" stroke="{INK}" stroke-width="5"/>
    <path d="M40 80 C10 100 14 170 46 176 C62 150 60 110 52 86 Z M180 80 C210 100 206 170 174 176 C158 150 160 110 168 86 Z" fill="#c8862a" stroke="{INK}" stroke-width="4"/>
    <ellipse cx="110" cy="146" rx="44" ry="30" fill="#fff0d0"/>
    <path d="M80 104 C86 94 98 94 104 104 M118 104 C124 94 136 94 142 104" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
    <ellipse cx="111" cy="134" rx="14" ry="10" fill="{INK}"/>
    <path d="M92 150 C102 162 120 162 130 150" fill="none" stroke="{INK}" stroke-width="4"/>
    <path d="M102 156 C102 182 122 182 122 156 Z" fill="#ff7a8a" stroke="{INK}" stroke-width="3"/>
    <rect x="62" y="176" width="96" height="16" rx="8" fill="#e83a4a" stroke="{INK}" stroke-width="3"/><circle cx="110" cy="198" r="9" fill="#ffd640" stroke="{INK}" stroke-width="2"/>
  </symbol>'''
CRACK = lambda cx, cy, s=1: (f'<g transform="translate({cx} {cy}) scale({s})" stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round">'
                             + "".join(f'<path d="M0 0 L{90 * math.cos(a):.0f} {60 * math.sin(a):.0f}"/>' for a in [0.2, 1.1, 2.0, 2.9, 3.7, 4.6, 5.5])
                             + '<path d="M-30 -14 L-10 -30 L24 -22 L34 10 L8 30 L-26 22 Z" stroke-width="4"/></g>'
                             + f'<g transform="translate({cx} {cy}) scale({s})"><path d="M-14 -8 L6 -16 L16 4 L-4 14 Z" fill="#2a3a4a" opacity="0.6"/></g>')
SHARDS = lambda x, y: "".join(f'<path d="M{x + dx} {y + dy} l14 -10 l6 16 Z" fill="#cfeeff" stroke="{INK}" stroke-width="2"/>' for dx, dy in [(0, 0), (40, 14), (90, -4), (130, 12), (180, 2), (60, -18), (150, -16)])
def car(win_smashed=True):
    w = CRACK(578, 866, 1.25) if win_smashed else ""
    return f'''<g>
    <path d="M200 1180 L200 980 C200 950 220 930 250 926 L330 920 L400 820 C410 806 430 800 450 800 L680 800 C700 800 716 808 726 822 L800 920 L860 930 C890 936 900 960 900 990 L900 1180 Z" fill="#e84a4a" stroke="{INK}" stroke-width="7"/>
    <path d="M350 920 L420 832 C426 824 434 820 444 820 L480 820 L480 920 Z" fill="#bfe6ff" stroke="{INK}" stroke-width="5"/>
    <path d="M500 820 L670 820 C682 820 690 824 698 834 L760 920 L500 920 Z" fill="#9ad0f0" stroke="{INK}" stroke-width="5"/>{w}
    <path d="M220 1000 L880 1000" stroke="#c83a3a" stroke-width="6"/><rect x="520" y="960" width="50" height="14" rx="7" fill="#c83a3a" stroke="{INK}" stroke-width="3"/>
    <circle cx="320" cy="1180" r="64" fill="#2a2a32" stroke="{INK}" stroke-width="6"/><circle cx="320" cy="1180" r="26" fill="#c8ccd6"/>
    <circle cx="780" cy="1180" r="64" fill="#2a2a32" stroke="{INK}" stroke-width="6"/><circle cx="780" cy="1180" r="26" fill="#c8ccd6"/></g>'''
extra = DOG + f'''
  <symbol id="lot" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#bfe6ff"/>
    <circle cx="130" cy="560" r="80" fill="#ffd640" stroke="#ffb020" stroke-width="10"/>
    <g stroke="#ffb020" stroke-width="10" stroke-linecap="round">{"".join(f'<path d="M{130 + 100 * math.cos(a / 4 * math.pi):.0f} {560 + 100 * math.sin(a / 4 * math.pi):.0f} L{130 + 130 * math.cos(a / 4 * math.pi):.0f} {560 + 130 * math.sin(a / 4 * math.pi):.0f}"/>' for a in range(8))}</g>
    <rect x="0" y="700" width="1080" height="330" fill="#f2dcb4"/><rect x="0" y="700" width="1080" height="70" fill="#e86a4a"/>
    <text x="540" y="752" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="50" fill="#ffffff">SUPERMARKET</text>
    <g fill="#cfeeff" stroke="#b08a58" stroke-width="5">{"".join(f'<rect x="{x}" y="800" width="160" height="180"/>' for x in (40, 300, 560, 820))}</g>
    <rect x="0" y="1030" width="1080" height="890" fill="#d8c4a4"/>
    <g stroke="#ffffff" stroke-width="10">{"".join(f'<path d="M{x} 1060 L{x - 60} 1300"/>' for x in (120, 520, 960))}</g>
    <ellipse cx="540" cy="900" rx="700" ry="600" fill="#fff8d8" opacity="0.35" filter="url(#blur)"/>
  </symbol>
  <symbol id="sign95" viewBox="0 0 280 200" overflow="visible">
    <rect x="128" y="150" width="24" height="200" fill="#8a8a96" stroke="{INK}" stroke-width="4"/>
    <rect x="0" y="0" width="280" height="160" rx="20" fill="#2a2a36" stroke="{INK}" stroke-width="6"/>
    <text x="140" y="124" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="118" fill="#ff4a3a">95°F</text>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + extra + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
FG = f'<rect x="0" y="1320" width="1080" height="600" fill="#c8b290"/><path d="M0 1320 L1080 1320" stroke="#a8946e" stroke-width="8"/><rect x="0" y="1330" width="1080" height="24" fill="#ffd640" opacity="0.8"/>'
BAG = lambda x, y: (f'<g transform="translate({x} {y})"><path d="M0 0 L120 0 L130 170 L-10 170 Z" fill="#d8a868" stroke="{INK}" stroke-width="5"/>'
                    f'<path d="M30 0 C30 -30 90 -30 90 0" fill="none" stroke="{INK}" stroke-width="5"/>'
                    f'<circle cx="40" cy="-14" r="22" fill="#5ab060" stroke="{INK}" stroke-width="3"/><rect x="70" y="-60" width="22" height="80" rx="10" fill="#e8b860" stroke="{INK}" stroke-width="3" transform="rotate(14 80 -20)"/></g>')
HOLD = f'''<use href="#dog" x="40" y="900" width="300" height="260"/>
  <path d="M50 960 C60 1060 140 1110 230 1100" fill="none" stroke="{GREEN_D}" stroke-width="44" stroke-linecap="round"/>
  <ellipse cx="236" cy="1098" rx="30" ry="24" fill="#f2c8a8" stroke="{INK}" stroke-width="4"/>
  <path d="M320 960 C330 1010 310 1050 270 1070" fill="none" stroke="{GREEN_D}" stroke-width="44" stroke-linecap="round"/>
  <ellipse cx="262" cy="1070" rx="28" ry="22" fill="#f2c8a8" stroke="{INK}" stroke-width="4"/>'''
FRAME0 = f'''  <use href="#lot" width="1080" height="1920"/>
  <use href="#sign95" x="360" y="500" width="280" height="200"/>
  {car()}
  {SHARDS(470, 1250)}
  <use href="#herD" x="0" y="640" width="360" height="630"/>
  {HOLD}
  <use href="#ownMad" x="610" y="560" width="360" height="630"/>
  <path d="M690 860 C700 900 700 930 692 950" stroke="#3a6ac0" stroke-width="44" stroke-linecap="round" fill="none"/>
  <ellipse cx="690" cy="956" rx="24" ry="20" fill="#e8b48c" stroke="{INK}" stroke-width="4"/><path d="M674 950 L640 930" stroke="#e8b48c" stroke-width="13" stroke-linecap="round"/>
  {BAG(790, 1090)}
  {FG}'''
S.joinpath("01-lot.svg").write_text(svg(FRAME0))
S.joinpath("02-ac.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#bfe6ff"/>
  <path d="M0 440 L1080 440 L1080 700 L0 700 Z" fill="#cfeeff"/><circle cx="820" cy="520" r="50" fill="#ffd640"/>
  <path d="M0 640 C300 600 780 600 1080 640 L1080 1920 L0 1920 Z" fill="#d8d2c8" stroke="{INK}" stroke-width="6"/>
  <rect x="80" y="660" width="760" height="230" rx="30" fill="#1e3a6a" stroke="{INK}" stroke-width="7"/>
  <text x="460" y="830" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="150" fill="#7ad8ff">AC ON ❄️</text>
  {"".join(f'<g transform="translate({x} 960)"><rect width="200" height="110" rx="20" fill="#8a8a96" stroke="{INK}" stroke-width="5"/>' + "".join(f'<path d="M14 {y} L186 {y}" stroke="#4a4a56" stroke-width="8"/>' for y in (24, 46, 68, 90)) + '</g>' for x in (120, 520))}
  <g fill="none" stroke="#7ad8ff" stroke-width="8" stroke-linecap="round">{"".join(f'<path d="M{x} 1080 C{x - 20} 1130 {x + 20} 1170 {x} 1220"/>' for x in (160, 220, 280, 560, 620, 680))}</g>
  <text x="430" y="1060" text-anchor="middle" font-size="64">❄️</text>
  <use href="#dog" x="150" y="1100" width="240" height="208"/>
  <g transform="translate(620 1090) rotate(-12)"><rect width="150" height="230" rx="44" fill="#2a2a36" stroke="{INK}" stroke-width="6"/>
    <circle cx="75" cy="70" r="40" fill="#4adf6a" stroke="{INK}" stroke-width="4"/><text x="75" y="80" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="26" fill="#14141a">START</text>
    <circle cx="45" cy="160" r="20" fill="#8a8a96"/><circle cx="105" cy="160" r="20" fill="#8a8a96"/>
    <rect x="58" y="-60" width="34" height="70" rx="8" fill="#c8ccd6" stroke="{INK}" stroke-width="4"/></g>
  <ellipse cx="720" cy="1280" rx="60" ry="44" fill="#e8b48c" stroke="{INK}" stroke-width="4"/>'''))
PHOTO = ('<svg x="100" y="720" width="400" height="300" viewBox="0 560 900 675" preserveAspectRatio="xMidYMid slice"><use href="#lot" width="1080" height="1920"/>'
         + car() + '<use href="#herD" x="0" y="640" width="360" height="630"/>' + HOLD + '</svg>')
POST = (f'<circle cx="140" cy="690" r="22" fill="#3a6ac0"/><text x="176" y="700" font-family="Inter" font-weight="700" font-size="28" fill="#14141a">@mike_d</text>' + PHOTO
        + '<text x="120" y="1070" font-family="Inter" font-weight="800" font-size="36" fill="#14141a">SHE BROKE MY CAR 😡</text>'
        + '<text x="300" y="1190" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#e02838">👁 7M</text>')
S.joinpath("03-post.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe0b0"/>
  <g opacity="0.45" stroke="#ffb870" stroke-width="60">{"".join(f'<path d="M420 900 L{420 + 1500 * math.cos(a / 10):.0f} {900 + 1500 * math.sin(a / 10):.0f}"/>' for a in range(0, 63, 4))}</g>
  <use href="#ownSmug" x="560" y="520" width="400" height="700"/>
  <g transform="rotate(-4 300 940)"><rect x="80" y="620" width="440" height="640" rx="56" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
    <rect x="100" y="646" width="400" height="588" rx="38" fill="#ffffff"/>{POST}
    <ellipse cx="516" cy="960" rx="34" ry="42" fill="#e8b48c" stroke="{INK}" stroke-width="4"/></g>
  <g transform="translate(560 1000) rotate(6)"><path d="M0 0 L300 0 L300 250 L0 250 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>
    <text x="150" y="56" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="#14141a">REPAIR BILL</text>
    <path d="M20 76 L280 76" stroke="#cfd2da" stroke-width="4" stroke-dasharray="10 8"/>
    <text x="150" y="200" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="120" fill="#d22832">$800</text></g>
  <rect x="0" y="1320" width="1080" height="600" fill="#f2c88a"/>'''))
S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="320" width="440" height="880" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="320" width="440" height="880" rx="30"/></clipPath>
  <rect x="20" y="320" width="440" height="880" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="320" width="440" height="880" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><g transform="translate(60 0)"><use href="#herHug" x="0" y="600" width="360" height="630"/>{HOLD}</g>
    <text x="370" y="690" font-size="70">❤️</text></g>
  <g clip-path="url(#cr)"><g transform="translate(698 640) scale(0.95) translate(-590 -866)">{car()}</g>
    <g transform="translate(540 1000) rotate(-6)"><rect width="300" height="130" rx="20" fill="#ffffff" stroke="{INK}" stroke-width="6"/>
      <text x="150" y="108" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#d22832">$800</text></g></g>
  <text x="469" y="560" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="370" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="76" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #10: YOUR VERDICT ⚖️</text>
  <text x="540" y="450" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">She smashed his window to save his dog. The AC was on.</text>
  <rect x="80" y="620" width="920" height="200" rx="100" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="755" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#ffffff">GUILTY __%</text>
  <rect x="80" y="880" width="920" height="200" rx="100" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="1015" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="#ffffff">NOT GUILTY __%</text>
  <text x="540" y="1300" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="#ffd640">Should she pay the $800? 👇</text>
  <text x="540" y="1560" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="48" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

# ---------------------------------------------------------------- story
Y = [255, 214, 64]
RED = [255, 90, 90]
GRN = [110, 220, 120]
top = [{"text": "JURY #10", "x": 170, "y": 190, "size": 46, "color": Y, "pop": False}]
T = lambda text, y, size=80, color=None, **k: dict({"text": text, "y": y, "size": size, "max_w": 880, "pop": False}, **({"color": color} if color else {}), **k)
hook = [T("SHE SMASHED HIS", 272, 74), T("CAR WINDOW TO", 352, 74), T("SAVE HIS DOG", 434, 80, Y)]
PUSH = lambda z0, z1, c=(0.45, 0.5), c1=None: {"z0": z0, "z1": z1, "c0": list(c), "c1": list(c1 or c), "ease": "linear"}
HEAD = T("GUILTY or NOT GUILTY? 👇", 222, 56, Y)
B1, B2, B3, SPL, BTN = 5.0, 4.0, 4.0, 2.3, 1.6          # -> 16.9s
emo = [(150, 0.9, "😡"), (820, 1.2, "😡"), (230, 1.6, "🐶"), (780, 2.0, "😡"), (120, 2.5, "😡"), (840, 2.8, "🐶")]
story = {
 "title": "Jury #10: The Hot Car", "voice": "am_michael", "speed": 0.9,
 "captions": False, "fade": False, "vignette": 30, "layout": {"cx": 470, "max_w": 880},
 "music_sections": [{"track": "drone", "from": 0.0, "to": 16.9, "fade_in": 0.05, "fade_out": 0.05, "gain": 0.55}],
 "music_volume": 0.5, "ambience": "suburb", "ambience_volume": 0.12,
 "lines": [
  {"at": 0.4, "text": "She smashed a stranger's car window to save his dog."},
  {"at": 5.2, "text": "He says the AC was on."},
  {"at": 9.3, "text": "He wants eight hundred dollars."},
  {"at": 13.5, "text": "Guilty, or not guilty?"}],
 "shots": [
  {"id": "01", "duration": B1, "svg": "scenes/01-lot.svg", "motion": PUSH(1.0, 1.06, (0.45, 0.5)), "punch": False,
   "overlays": top + hook, "sfx": [{"name": "glass", "at": 0.05}, {"name": "bark", "at": 4.1}]},
  {"id": "02", "duration": B2, "svg": "scenes/02-ac.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.47)), "punch": False,
   "overlays": top + [T("HE SAYS", 290, 90), T("THE AC WAS ON", 395, 84, [120, 210, 255])],
   "sfx": [{"name": "ac", "at": 0.9}]},
  {"id": "03", "duration": B3, "svg": "scenes/03-post.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.48)), "punch": False,
   "overlays": top + [T("HE WANTS $800.", 285, 84), T("7M VIEWS", 395, 110, RED)]
     + [{"text": e, "x": x, "y": 1250, "size": 90, "vy": -160, "start": st, "end": min(st + 2.5, B3)} for x, st, e in emo],
   "sfx": [{"name": "kaching", "at": 0.6}] + [{"name": "pop", "at": a} for a in (1.0, 1.3, 1.7, 2.1, 2.6)]},
  {"id": "04", "duration": SPL, "svg": "scenes/04-split.svg", "motion": PUSH(1.0, 1.03, (0.45, 0.45)), "punch": False,
   "overlays": [HEAD, T("SHE SAVED", 400, 60, GRN, x=240, max_w=420), T("A LIFE", 470, 68, GRN, x=240, max_w=420),
                T("IT WASN'T", 400, 60, RED, x=698, max_w=420), T("HER CAR", 470, 68, RED, x=698, max_w=420)],
   "sfx": [{"name": "hit", "at": 0.5}]},
  {"id": "05", "duration": BTN, "image_of": "01", "motion": PUSH(1.03, 1.0, (0.45, 0.5)), "punch": False,
   "overlays": [{"type": "dim", "alpha": 105, "end": BTN - 0.3}, dict(HEAD, end=BTN - 0.3),
        {"type": "button", "text": "GUILTY", "x": 245, "y": 330, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": BTN - 0.3, "pop": False},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 330, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "end": BTN - 0.3, "pop": False},
        T("Send this to your dog-lover", 425, 40, end=BTN - 0.3),
        T("friend 🐶 · Follow ⚖️", 477, 40, end=BTN - 0.3)]
     + [dict(h, start=BTN - 0.3) for h in top + hook]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
