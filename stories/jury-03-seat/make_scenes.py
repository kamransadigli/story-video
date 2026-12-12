"""JURY #3 The Window Seat: scenes + story. Made-up characters only."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]

def face(skin, skin_d, hair_back, hair_front, eyes, mouth, extra="", turn=0):
    return f'''{hair_back}
    <rect x="178" y="200" width="44" height="50" fill="{skin_d}"/>
    <ellipse cx="200" cy="140" rx="80" ry="94" fill="{skin}" stroke="{INK}" stroke-width="5"/>
    <ellipse cx="{121 + turn * 0.6}" cy="150" rx="13" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="{279 + turn * 0.6}" cy="150" rx="13" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/>
    {hair_front}<g transform="translate({turn} 0)">{eyes}
    <path d="M200 146 C194 170 193 180 202 183" fill="none" stroke="{skin_d}" stroke-width="4" stroke-linecap="round"/>
    {mouth}</g>{extra}'''
BROWS = {"calm": '<path d="M150 124 L190 124 M210 124 L250 124" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "annoyed": '<path d="M148 118 L192 132 M208 132 L252 118" stroke="{c}" stroke-width="7" stroke-linecap="round"/>',
         "sad": '<path d="M150 116 L190 126 M210 126 L250 116" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'}
def eyes(iris, mood, brow="#2a1a12"):
    if mood == "cry":
        return ('<path d="M154 146 C162 158 180 158 188 146 M212 146 C220 158 238 158 246 146" fill="none" stroke="#15141f" stroke-width="6" stroke-linecap="round"/>'
                + BROWS["sad"].format(c=brow))
    lid = '<path d="M154 142 L186 142 M214 142 L246 142" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>' if mood == "annoyed" else ""
    return (f'<ellipse cx="170" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/>'
            f'<circle cx="170" cy="150" r="7" fill="{iris}"/><circle cx="230" cy="150" r="7" fill="{iris}"/><circle cx="173" cy="146" r="2.5" fill="#fff"/><circle cx="233" cy="146" r="2.5" fill="#fff"/>'
            + lid + BROWS[mood].format(c=brow))
MOUTH = {"calm": '<path d="M180 202 C192 208 208 208 220 202" fill="none" stroke="#a8465a" stroke-width="5" stroke-linecap="round"/>',
         "frown": '<path d="M176 212 C188 202 212 202 224 212" fill="none" stroke="#8a3a3a" stroke-width="6" stroke-linecap="round"/>',
         "wail": '<ellipse cx="200" cy="208" rx="26" ry="22" fill="#5a1a24" stroke="#15141f" stroke-width="4"/><path d="M186 220 C194 214 206 214 214 220" fill="#e86a7a"/>'}
TEARS = '<path d="M160 160 C154 186 152 200 160 208 C168 200 166 186 160 160 Z M240 160 C234 186 232 200 240 208 C248 200 246 186 240 160 Z" fill="#9fdcff" stroke="#15141f" stroke-width="2"/>'

# her: 25, short black bob, teal hoodie, headphones around neck
HER_B = '<path d="M112 168 C96 70 150 36 204 36 C262 38 310 72 292 168 L296 236 L108 236 Z" fill="#1c1418" stroke="#15141f" stroke-width="5"/>'
HER_F = '<path d="M120 140 C114 64 164 46 210 48 C256 50 290 76 282 140 C268 96 236 82 230 80 C200 104 160 118 120 140 Z" fill="#1c1418" stroke="#15141f" stroke-width="4"/>'
PHONES = ('<path d="M128 268 C128 318 272 318 272 268" fill="none" stroke="#2a2a32" stroke-width="12"/>'
          '<rect x="104" y="252" width="44" height="58" rx="18" fill="#f2f2f6" stroke="#15141f" stroke-width="4"/><rect x="252" y="252" width="44" height="58" rx="18" fill="#f2f2f6" stroke="#15141f" stroke-width="4"/>')
def her(turn=0, mood="calm"): return face("#c48a62", "#a8724e", HER_B, HER_F, eyes("#3a2214", mood), MOUTH["calm"], "", turn)
ARMS = ('<path d="M80 470 C140 430 260 450 320 500 L320 560 C250 520 140 510 80 540 Z" fill="#2f9a9a" stroke="#15141f" stroke-width="5"/>'
        '<path d="M320 470 C260 440 150 450 80 510 L80 570 C150 520 260 520 320 550 Z" fill="#37aeae" stroke="#15141f" stroke-width="5"/>'
        '<ellipse cx="300" cy="530" rx="26" ry="20" fill="#c48a62" stroke="#15141f" stroke-width="4"/><ellipse cx="100" cy="540" rx="26" ry="20" fill="#c48a62" stroke="#15141f" stroke-width="4"/>')
def bust(id_, fc, top, under="", over="", rot=0):
    return (f'''<symbol id="{id_}" viewBox="0 0 400 700" overflow="visible">
    <path d="M60 900 L60 330 C60 270 120 244 168 240 L232 240 C280 244 340 270 340 330 L340 900 Z" fill="{top}" stroke="{INK}" stroke-width="5"/>
    <path d="M168 240 C180 280 220 280 232 240" fill="none" stroke="{INK}" stroke-width="4"/>{under}<g transform="rotate({{rot}} 200 230)">{fc}</g>{over}</symbol>''').replace("{rot}", str(rot))
# boy: 6, curly brown hair, yellow t-shirt
BOY_F = ('<path d="M122 120 C110 60 160 36 204 38 C252 40 294 66 280 124 C266 100 240 90 210 92 C180 94 146 100 122 120 Z" fill="#6a3a1e" stroke="#15141f" stroke-width="4"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#6a3a1e"/>' for x, y in [(136, 76), (166, 52), (204, 44), (242, 52), (270, 78)]))
def boy(): return face("#e0a87c", "#c88e64", "", BOY_F, eyes("#3a2214", "cry"), MOUTH["wail"], TEARS)
# mom: 35, hair bun, coral top, annoyed
MOM_B = '<circle cx="200" cy="34" r="40" fill="#4a2a1a" stroke="#15141f" stroke-width="5"/>'
MOM_F = '<path d="M120 136 C112 60 166 44 206 46 C252 48 290 74 282 136 C276 100 250 76 206 74 C166 76 134 98 120 136 Z" fill="#4a2a1a" stroke="#15141f" stroke-width="4"/>'
def mom(): return face("#f0c6a2", "#d8a882", MOM_B, MOM_F, eyes("#4a3a20", "annoyed"), MOUTH["frown"])
syms = (bust("herArms", her(), "#37aeae", PHONES, ARMS)
        + "".join(bust(f"herT{n}", her(t), "#37aeae", PHONES, ARMS, rot=t * 0.2) for n, t in (("L", -26), ("R", 26)))
        + bust("boyCry", boy(), "#f2c230") + bust("momMad", mom(), "#e8685a"))
extra = f'''
  <filter id="bgBlur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="8"/></filter>
  <symbol id="cabin" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#f3ece0"/>
    <path d="M0 0 L1080 0 L1080 360 C760 300 320 300 0 380 Z" fill="#e6ddcf" stroke="#cfc4b2" stroke-width="6"/>
    <g stroke="#cfc4b2" stroke-width="5" fill="none"><path d="M0 230 C320 170 760 170 1080 220"/><path d="M360 40 L360 330 M720 30 L720 320"/></g>
    <g fill="#9fd0ff" stroke="#cfc4b2" stroke-width="3">{"".join(f'<circle cx="{x}" cy="400" r="9"/>' for x in (420, 470, 760, 810))}</g>
    <rect x="30" y="540" width="250" height="380" rx="120" fill="#dcd2c2" stroke="#c4b8a4" stroke-width="6"/>
    <rect x="60" y="580" width="190" height="300" rx="95" fill="#8fd2ff" stroke="{INK}" stroke-width="5"/>
    <g fill="#ffffff"><ellipse cx="130" cy="680" rx="60" ry="22"/><ellipse cx="180" cy="760" rx="50" ry="18"/></g>
    <rect x="60" y="580" width="190" height="300" rx="95" fill="#ffffff" opacity="0.18"/>
    <path d="M70 610 C80 600 100 590 120 586" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.7"/>
    <ellipse cx="160" cy="730" rx="420" ry="460" fill="#fff6d8" opacity="0.45" filter="url(#blur)"/>
  </symbol>
  <symbol id="seatBack" viewBox="0 0 400 700">
    <path d="M30 700 L30 120 C30 40 90 10 200 10 C310 10 370 40 370 120 L370 700 Z" fill="#2f62a8" stroke="{INK}" stroke-width="6"/>
    <path d="M70 140 C70 70 110 50 200 50 C290 50 330 70 330 140 L330 210 L70 210 Z" fill="#f4f4f8" stroke="{INK}" stroke-width="4"/>
  </symbol>
  <symbol id="pass" viewBox="0 0 760 440" overflow="visible">
    <rect width="760" height="440" rx="34" fill="#ffffff" stroke="{INK}" stroke-width="7"/>
    <path d="M0 34 C0 15 15 0 34 0 L726 0 C745 0 760 15 760 34 L760 96 L0 96 Z" fill="#2f62a8"/>
    <text x="40" y="66" font-family="Oswald" font-weight="700" font-size="42" fill="#ffffff">BOARDING PASS ✈️</text>
    <text x="40" y="150" font-family="Inter" font-weight="600" font-size="30" fill="#7a7a86">PASSENGER  N. KAPOOR</text>
    <text x="40" y="240" font-family="Oswald" font-weight="700" font-size="72" fill="#14141a">SEAT 14A · WINDOW</text>
    <path d="M40 280 L720 280" stroke="#cfd2da" stroke-width="4" stroke-dasharray="14 10"/>
    <rect x="40" y="306" width="300" height="104" rx="22" fill="#2a9a4a" stroke="{INK}" stroke-width="5"/>
    <text x="190" y="384" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff">+$80</text>
    <text x="370" y="350" font-family="Inter" font-weight="700" font-size="32" fill="#14141a">PAID EXTRA</text>
    <text x="370" y="394" font-family="Inter" font-weight="600" font-size="28" fill="#7a7a86">for the window</text>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + extra + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
FRAME0 = f'''  <use href="#cabin" width="1080" height="1920"/>
  <use href="#seatBack" x="90" y="540" width="460" height="805"/>
  <use href="#seatBack" x="480" y="720" width="380" height="665"/>
  <g transform="rotate(-8 790 900)"><use href="#momMad" x="600" y="520" width="380" height="665"/>
    <path d="M660 960 C620 940 590 925 565 915" stroke="#e8685a" stroke-width="52" stroke-linecap="round" fill="none"/><circle cx="560" cy="912" r="26" fill="#f0c6a2" stroke="{INK}" stroke-width="4"/><path d="M548 902 L520 884" stroke="#f0c6a2" stroke-width="15" stroke-linecap="round"/></g>
  <use href="#herArms" x="110" y="570" width="440" height="770"/>
  <use href="#boyCry" x="450" y="800" width="330" height="578"/>
  <path d="M520 1080 C490 1040 460 1000 440 975" stroke="#f2c230" stroke-width="44" stroke-linecap="round" fill="none"/>
  <path d="M520 1080 C490 1040 460 1000 440 975" stroke="{INK}" stroke-width="4" fill="none" opacity="0.4"/>
  <circle cx="436" cy="968" r="22" fill="#e0a87c" stroke="{INK}" stroke-width="4"/><path d="M426 956 L396 920" stroke="#e0a87c" stroke-width="13" stroke-linecap="round"/>
  <rect x="0" y="1310" width="1080" height="610" fill="#2f62a8" stroke="{INK}" stroke-width="6"/>
  <rect x="0" y="1310" width="1080" height="40" fill="#24508a"/>'''
S.joinpath("01-cabin.svg").write_text(svg(FRAME0))
S.joinpath("02-pass.svg").write_text(svg(f'''  <g filter="url(#bgBlur)"><use href="#cabin" width="1080" height="1920"/><use href="#herArms" x="300" y="500" width="400" height="700"/></g>
  <rect width="1080" height="1920" fill="#fff6e4" opacity="0.25"/>
  <g transform="translate(90 580) rotate(-4 380 220)"><use href="#pass" width="760" height="440"/></g>
'''))
for n, ref in (("c", "herArms"), ("l", "herTL"), ("r", "herTR")):
    S.joinpath(f"02{n}-no.svg").write_text(svg(f'''  <use href="#cabin" width="1080" height="1920"/>
  <use href="#seatBack" x="180" y="470" width="560" height="980"/>
  <use href="#{ref}" x="200" y="520" width="520" height="910"/>
  <rect x="0" y="1300" width="1080" height="620" fill="#2f62a8" stroke="{INK}" stroke-width="6"/>'''))
S.joinpath("03a-film.svg").write_text(svg(f'''  <use href="#cabin" width="1080" height="1920"/>
  <use href="#seatBack" x="300" y="560" width="440" height="770"/>
  <use href="#momMad" x="250" y="520" width="480" height="840"/>
  <g transform="rotate(-6 560 1000)"><rect x="440" y="820" width="250" height="420" rx="36" fill="#22222a" stroke="{INK}" stroke-width="7"/>
    <circle cx="490" cy="870" r="26" fill="#3a3a48" stroke="#8a8a9a" stroke-width="5"/><circle cx="490" cy="870" r="10" fill="#6a8aff"/>
    <circle cx="640" cy="872" r="14" fill="#ff3040"/><text x="565" y="1050" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="#ff3040">● REC</text></g>
  <ellipse cx="450" cy="1110" rx="40" ry="30" fill="#f0c6a2" stroke="{INK}" stroke-width="4"/><ellipse cx="700" cy="1080" rx="40" ry="30" fill="#f0c6a2" stroke="{INK}" stroke-width="4"/>
  <rect x="0" y="1300" width="1080" height="620" fill="#2f62a8" stroke="{INK}" stroke-width="6"/>'''))
S.joinpath("03b-post.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffd9a0"/>
  <g opacity="0.5" stroke="#ffb06a" stroke-width="60">{"".join(f'<path d="M470 800 L{470 + 1400 * __import__("math").cos(a / 10):.0f} {800 + 1400 * __import__("math").sin(a / 10):.0f}"/>' for a in range(0, 63, 4))}</g>
  <rect x="190" y="430" width="560" height="860" rx="60" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
  <rect x="214" y="460" width="512" height="800" rx="40" fill="#ffffff"/>
  <svg x="214" y="460" width="512" height="560" viewBox="100 540 620 680" preserveAspectRatio="xMidYMid slice"><use href="#cabin" width="1080" height="1920"/><use href="#seatBack" x="150" y="560" width="380" height="665"/><use href="#herArms" x="160" y="560" width="360" height="630"/></svg>
  <circle cx="470" cy="740" r="56" fill="#000000" opacity="0.45"/><path d="M452 712 L452 768 L500 740 Z" fill="#ffffff"/>
  <text x="240" y="1140" font-family="Inter" font-weight="700" font-size="30" fill="#14141a">She wouldn't give my son</text>
  <text x="240" y="1178" font-family="Inter" font-weight="700" font-size="30" fill="#14141a">her seat 😤</text>'''))
S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="300" width="440" height="900" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="300" width="440" height="900" rx="30"/></clipPath>
  <rect x="20" y="300" width="440" height="900" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="300" width="440" height="900" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><g transform="translate(40 640) rotate(-8 200 120) scale(0.52)"><use href="#pass" width="760" height="440"/></g>
    <rect x="70" y="900" width="340" height="160" rx="30" fill="#2a9a4a" stroke="{INK}" stroke-width="6"/>
    <text x="240" y="1010" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#ffffff">+$80</text></g>
  <g clip-path="url(#cr)"><use href="#boyCry" x="510" y="580" width="380" height="665"/></g>
  <text x="469" y="760" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="350" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #3: YOUR VERDICT ⚖️</text>
  <text x="540" y="430" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="44" fill="#e6d8c4">She refused to give a crying kid her window seat.</text>
  <svg x="390" y="470" width="300" height="300" viewBox="0 0 400 420"><use href="#herArms" width="400" height="700"/></svg>
  <rect x="80" y="840" width="920" height="170" rx="85" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="950" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="84" fill="#ffffff">GUILTY  __%</text>
  <rect x="80" y="1060" width="920" height="170" rx="85" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="1170" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="84" fill="#ffffff">NOT GUILTY  __%</text>
  <text x="540" y="1330" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="48" fill="#ffd640">Thank you, jury 👏 Case closed.</text>
  <text x="540" y="1585" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="44" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

Y = [255, 214, 64]
top = [{"text": "JURY #3", "x": 160, "y": 190, "size": 46, "color": Y, "pop": False}]
hook = [{"text": "SHE REFUSED TO GIVE", "y": 280, "size": 70, "max_w": 900, "pop": False},
        {"text": "A CRYING KID", "y": 368, "size": 90, "max_w": 900, "color": Y, "pop": False},
        {"text": "HER SEAT", "y": 458, "size": 90, "max_w": 900, "color": Y, "pop": False}]
paid = {"text": "SHE PAID EXTRA FOR IT", "y": 320, "size": 62, "max_w": 900, "color": Y}
film = {"text": "HIS MOM FILMED HER", "y": 300, "size": 76, "max_w": 900}
views = {"text": "12M VIEWS", "y": 395, "size": 96, "max_w": 900, "color": [255, 80, 80]}
Z = {"z0": 1.04, "z1": 1.04, "c0": [0.45, 0.42], "c1": [0.45, 0.42], "ease": "linear"}
shake = [("02c", 0.25), ("02l", 0.2), ("02r", 0.2), ("02l", 0.2), ("02r", 0.2), ("02c", 0.35)]
shake_shots = []
for k, (img, d) in enumerate(shake):
    sh = {"id": f"02s{k}", "duration": d, "motion": Z, "punch": False, "overlays": top + [dict(paid, pop=False)]}
    if k < 3:
        sh["svg"] = f"scenes/{img}-no.svg"
    else:
        sh["image_of"] = {"02l": "02s1", "02r": "02s2", "02c": "02s0"}[img]
    shake_shots.append(sh)
emo = [(170, 0.3), (800, 0.45), (260, 0.75), (720, 0.9), (420, 1.15), (860, 1.3), (200, 1.55), (640, 1.7)]
story = {
 "title": "Jury #3: The Window Seat", "voice": "am_michael", "speed": 1.1,
 "music": "noir", "music_volume": 0.5, "ambience": "cabin", "ambience_volume": 0.12,
 "fade": False, "vignette": 50,
 "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
 "lines": [
  {"at": 0.15, "text": "She refused to give a crying kid her seat.", "caption_y": 1250},
  {"at": 3.15, "text": "She paid extra for that window.", "caption_y": 1250},
  {"at": 6.15, "text": "His mom filmed her… and twelve million people saw it.", "say": "His mom filmed her... and twelve million people saw it.", "caption_y": 1250},
  {"at": 10.15, "text": "She paid for it… but he was just a kid.", "say": "She paid for it... but he was just a kid.", "caption_y": 1250},
  {"at": 13.15, "text": "You're the jury. Guilty, or not guilty?", "caption_y": 1250}],
 "shots": [
  {"id": "01", "duration": 3.0, "svg": "scenes/01-cabin.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": top + hook, "sfx": [{"name": "cry", "at": 0.05}]},
  {"id": "02", "duration": 1.6, "svg": "scenes/02-pass.svg", "motion": {"z0": 1.0, "z1": 1.08, "c0": [0.45, 0.42], "c1": [0.45, 0.43], "ease": "out"}, "punch": False,
   "overlays": top + [paid], "sfx": "swoosh"},
 ] + shake_shots + [
  {"id": "03a", "duration": 1.6, "svg": "scenes/03a-film.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.47, 0.45], "c1": [0.48, 0.47]}, "punch": False,
   "overlays": top + [film], "sfx": [{"name": "shutter", "at": 0.35}], "flashes": [{"at": 0.35, "dur": 0.15}]},
  {"id": "03b", "duration": 2.4, "svg": "scenes/03b-post.svg", "motion": {"z0": 1.0, "z1": 1.07, "c0": [0.44, 0.45], "c1": [0.44, 0.45], "ease": "out"}, "punch": False,
   "overlays": top + [dict(film, pop=False), dict(views, start=0.25), {"text": "👁 12M views", "y": 1045, "size": 62, "color": [255, 80, 80], "start": 0.25}]
     + [{"text": "😡", "x": x, "y": 1150, "size": 90, "vy": -380, "start": st, "end": st + 1.4} for x, st in emo],
   "sfx": [{"name": "swoosh", "at": 0}, {"name": "pop", "at": 0.25}, {"name": "pop", "at": 0.55}, {"name": "pop", "at": 0.85}, {"name": "pop", "at": 1.15}]},
  {"id": "04", "duration": 3.0, "svg": "scenes/04-split.svg", "motion": {"z0": 1.0, "z1": 1.04, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"text": "SHE PAID", "x": 240, "y": 390, "size": 64}, {"text": "FOR IT", "x": 240, "y": 460, "size": 70, "color": [110, 220, 120]},
                {"text": "HE WAS", "x": 698, "y": 390, "size": 64, "start": 1.0}, {"text": "JUST A KID", "x": 698, "y": 460, "size": 64, "color": [255, 90, 90], "max_w": 440, "start": 1.0}],
   "sfx": [{"name": "whoosh", "at": 0}, {"name": "cry", "at": 1.0}]},
  {"id": "05", "duration": 3.8, "image_of": "01", "motion": {"z0": 1.06, "z1": 1.0, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"type": "dim", "alpha": 120, "end": 3.5}] + top
     + [{"type": "button", "text": "GUILTY", "x": 245, "y": 320, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": 3.5},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 320, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "start": 0.15, "end": 3.5},
        {"text": "New case every day ⚖️ Follow", "y": 425, "size": 38, "start": 0.3, "end": 3.5},
        {"text": "Comment GUILTY or NOT GUILTY 👇", "y": 500, "size": 44, "start": 0.9, "end": 3.5},
        {"text": "Send this to the friend", "y": 575, "size": 50, "color": Y, "start": 1.8, "end": 3.5},
        {"text": "who'd never swap 😭", "y": 640, "size": 50, "color": Y, "start": 1.8, "end": 3.5}]
     + [dict(h, start=3.5) for h in hook],
   "sfx": [{"name": "hit", "at": 0.15}, {"name": "hit", "at": 0.2}]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
