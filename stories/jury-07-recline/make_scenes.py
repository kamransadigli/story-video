"""JURY #7 The Recline: scenes + story. Made-up characters only."""
import json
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
BROWS = {"calm": '<path d="M150 122 L190 122 M210 122 L250 122" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "shock": '<path d="M148 106 C160 94 180 94 192 102 M208 102 C220 94 240 94 252 106" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "mad": '<path d="M148 116 L192 132 M208 132 L252 116" stroke="{c}" stroke-width="7" stroke-linecap="round"/>',
         "smug": '<path d="M150 112 C162 102 180 102 190 110 M210 124 L250 122" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'}
def eyes(iris, mood, brow):
    if mood == "closed":
        return ('<path d="M154 150 C162 160 180 160 188 150 M212 150 C220 160 238 160 246 150" fill="none" stroke="#15141f" stroke-width="6" stroke-linecap="round"/>'
                + BROWS["calm"].format(c=brow))
    ry, r = (19, 6) if mood == "shock" else (13, 7)
    lid = ('<path d="M152 142 L188 142 M212 142 L248 142" stroke="#15141f" stroke-width="6" stroke-linecap="round"/>' if mood in ("smug", "mad") else "")
    return (f'<ellipse cx="170" cy="148" rx="18" ry="{ry}" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="18" ry="{ry}" fill="#fff" stroke="#15141f" stroke-width="3"/>'
            f'<circle cx="170" cy="150" r="{r}" fill="{iris}"/><circle cx="230" cy="150" r="{r}" fill="{iris}"/><circle cx="172" cy="146" r="2.5" fill="#fff"/><circle cx="232" cy="146" r="2.5" fill="#fff"/>'
            + lid + BROWS[mood].format(c=brow))
MOUTH = {"smile": '<path d="M178 200 C190 212 210 212 222 200" fill="none" stroke="#9a4a4a" stroke-width="5" stroke-linecap="round"/>',
         "o": '<ellipse cx="200" cy="210" rx="20" ry="24" fill="#5a1a24" stroke="#15141f" stroke-width="4"/>',
         "frown": '<path d="M176 214 C188 202 212 202 224 214" fill="none" stroke="#8a3a3a" stroke-width="6" stroke-linecap="round"/>',
         "smirk": '<path d="M180 206 C196 210 212 206 224 196" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>'}
# him: 30s, short dark hair, stubble, over-ear headphones
HIM_F = '<path d="M122 122 C112 62 162 40 204 42 C250 44 292 66 280 124 C268 98 244 88 206 88 C170 88 140 98 122 122 Z" fill="#3a2418" stroke="#15141f" stroke-width="4"/>'
STUB = '<path d="M134 186 C150 238 250 238 266 186 C252 214 148 214 134 186 Z" fill="#6a4a38" opacity="0.28"/>'
CANS = ('<path d="M112 150 C100 10 300 10 288 150" fill="none" stroke="#2a2a36" stroke-width="16"/>'
        '<rect x="94" y="112" width="44" height="76" rx="18" fill="#ff7a4a" stroke="#15141f" stroke-width="5"/><rect x="262" y="112" width="44" height="76" rx="18" fill="#ff7a4a" stroke="#15141f" stroke-width="5"/>')
NECK_CANS = ('<path d="M128 262 C128 316 272 316 272 262" fill="none" stroke="#2a2a36" stroke-width="12"/>'
             '<rect x="104" y="250" width="44" height="60" rx="18" fill="#ff7a4a" stroke="#15141f" stroke-width="4"/><rect x="252" y="250" width="44" height="60" rx="18" fill="#ff7a4a" stroke="#15141f" stroke-width="4"/>')
def him(mood, mouth, extra=""): return face("#e8b48c", "#cc9670", "", HIM_F, eyes("#3a2a1a", mood, "#2a1a10"), MOUTH[mouth], STUB + extra)
# her: 25, long dark hair, coral sweater
HER_B = '<path d="M110 160 C94 64 150 34 204 34 C262 36 312 70 292 160 L300 300 L102 300 Z" fill="#24161a" stroke="#15141f" stroke-width="5"/>'
HER_F = '<path d="M120 140 C114 64 164 46 210 48 C256 50 290 76 282 140 C270 100 240 84 200 84 C164 86 136 104 120 140 Z" fill="#24161a" stroke="#15141f" stroke-width="4"/>'
def her(mood, mouth): return face("#a8724e", "#8c5c3c", HER_B, HER_F, eyes("#2a1a10", mood, "#1a1010"), MOUTH[mouth])
def head(id_, fc): return f'<symbol id="{id_}" viewBox="0 0 400 300" overflow="visible">{fc}</symbol>'

SEAT, SEAT_D = "#3a78c8", "#2a5a9a"
HIS, HIS_D = "#5ab88a", "#3a9a6a"   # his t-shirt
HERS, HERS_D = "#ff8a7a", "#e8685a"  # her sweater
def laptop_screen(w=220, h=170):
    """Cracked screen, drawn facing the viewer: origin = bottom-left of the screen."""
    return f'''<rect x="-10" y="{-h - 10}" width="{w + 20}" height="{h + 10}" rx="12" fill="#c8ccd6" stroke="{INK}" stroke-width="6"/>
      <rect x="4" y="{-h + 2}" width="{w - 8}" height="{h - 12}" rx="4" fill="#3a8ad8"/>
      <rect x="4" y="{-h + 2}" width="{w - 8}" height="{(h - 12) // 2}" fill="#7ac0ff" opacity="0.6"/>
      <g stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round">
        <path d="M{w * .3} {-h * .7} L{w * .05} {-h * .9} M{w * .3} {-h * .7} L{w * .55} {-h * .95} M{w * .3} {-h * .7} L{w * .9} {-h * .55}
                 M{w * .3} {-h * .7} L{w * .7} {-h * .1} M{w * .3} {-h * .7} L{w * .12} {-h * .15} M{w * .3} {-h * .7} L{w * .02} {-h * .5}"/>
        <path d="M{w * .45} {-h * .62} L{w * .5} {-h * .8} M{w * .55} {-h * .45} L{w * .7} {-h * .5} M{w * .22} {-h * .45} L{w * .3} {-h * .38}" stroke-width="3"/></g>
      <g stroke="#15141f" stroke-width="2" fill="none" opacity="0.5"><path d="M{w * .3} {-h * .7} L{w * .05} {-h * .9} M{w * .3} {-h * .7} L{w * .9} {-h * .55} M{w * .3} {-h * .7} L{w * .7} {-h * .1}"/></g>
      <circle cx="{w * .3}" cy="{-h * .7}" r="12" fill="#ffffff" stroke="#15141f" stroke-width="3"/>'''
def laptop(w=220, h=170):
    return (f'<rect x="-20" y="0" width="{w + 40}" height="22" rx="8" fill="#aab0bc" stroke="{INK}" stroke-width="6"/>' + laptop_screen(w, h))
SHARDS = '<g fill="#cfe8ff" stroke="#15141f" stroke-width="2"><path d="M0 0 L14 -6 L8 10 Z"/><path d="M30 18 L40 10 L42 24 Z"/><path d="M-26 22 L-14 16 L-18 30 Z"/></g>'

syms = (head("himZ", him("closed", "smile", CANS)) + head("himS", him("smug", "smirk", NECK_CANS))
        + head("herO", her("shock", "o")) + head("herM", her("mad", "frown")))
extra = f'''
  <symbol id="cabinSide" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#fff4e4"/>
    <path d="M0 0 L1080 0 L1080 470 C800 500 280 500 0 470 Z" fill="#ece2d2" stroke="#d2c6b2" stroke-width="6"/>
    <g stroke="#d2c6b2" stroke-width="5" fill="none"><path d="M0 330 C300 360 780 360 1080 330"/><path d="M360 30 L360 340 M720 30 L720 340"/></g>
    <g>{"".join(f'<rect x="{x}" y="380" width="70" height="34" rx="8" fill="#f8f2e8" stroke="#c8bca8" stroke-width="3"/><circle cx="{x + 20}" cy="397" r="7" fill="#9fd0ff"/>' for x in (160, 520, 880))}</g>
    {"".join(f'<rect x="{x}" y="560" width="150" height="210" rx="70" fill="#dcd2c2" stroke="#c4b8a4" stroke-width="6"/><rect x="{x + 20}" y="580" width="110" height="170" rx="55" fill="#8fd2ff" stroke="{INK}" stroke-width="4"/><ellipse cx="{x + 70}" cy="650" rx="34" ry="12" fill="#ffffff"/>' for x in (30, 470, 900))}
    <rect x="0" y="1290" width="1080" height="630" fill="#7a86a8"/><rect x="0" y="1290" width="1080" height="18" fill="#5a6488"/>
    <ellipse cx="520" cy="760" rx="620" ry="520" fill="#fff6d0" opacity="0.5" filter="url(#blur)"/>
  </symbol>
  <symbol id="button" viewBox="0 0 300 160" overflow="visible">
    <rect x="0" y="40" width="300" height="80" rx="34" fill="{SEAT_D}" stroke="{INK}" stroke-width="6"/>
    <rect x="70" y="54" width="160" height="52" rx="16" fill="#e8ecf4" stroke="{INK}" stroke-width="5"/>
    <path d="M118 96 L118 66 M118 96 L150 96 M118 66 L140 60" stroke="#3a3a48" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M160 72 L186 72 L178 64 M186 72 L178 80" stroke="#3a3a48" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + extra + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"

# ---- 01 side view: he reclines into her space; her laptop screen is crushed and cracked
RECL = 22
FRAME0 = f'''  <use href="#cabinSide" width="1080" height="1920"/>
  <!-- her seat (upright, behind him) -->
  <rect x="868" y="600" width="70" height="520" rx="26" fill="{SEAT}" stroke="{INK}" stroke-width="6"/>
  <rect x="640" y="1070" width="290" height="70" rx="20" fill="{SEAT}" stroke="{INK}" stroke-width="6"/>
  <path d="M780 1140 L780 1290" stroke="#8a90a0" stroke-width="16"/>
  <!-- her -->
  <path d="M700 1060 L700 880 C700 840 730 820 770 818 L820 818 C856 820 870 846 870 880 L870 1070 Z" fill="{HERS}" stroke="{INK}" stroke-width="6"/>
  <path d="M640 1030 L780 1030 L780 1080 L640 1080 Z" fill="#3a4a6a" stroke="{INK}" stroke-width="5"/>
  <path d="M640 1060 L610 1280" stroke="#3a4a6a" stroke-width="50" stroke-linecap="round"/><ellipse cx="596" cy="1290" rx="40" ry="16" fill="#ffffff" stroke="{INK}" stroke-width="4"/>
  <use href="#herO" x="586" y="572" width="400" height="300"/>
  <path d="M716 860 C690 820 680 790 690 760" fill="none" stroke="{HERS_D}" stroke-width="38" stroke-linecap="round"/>
  <path d="M862 860 C884 820 890 790 880 760" fill="none" stroke="{HERS_D}" stroke-width="38" stroke-linecap="round"/>
  <ellipse cx="692" cy="748" rx="22" ry="28" fill="#a8724e" stroke="{INK}" stroke-width="4"/><ellipse cx="878" cy="748" rx="22" ry="28" fill="#a8724e" stroke="{INK}" stroke-width="4"/>
  <!-- tray table + laptop (screen crushed by his seat) -->
  <rect x="500" y="984" width="250" height="18" rx="6" fill="#c8ccd6" stroke="{INK}" stroke-width="5"/>
  <g transform="translate(520 962)">{laptop(190, 190)}</g>
  <g transform="translate(560 790)">{SHARDS}</g>
  <!-- his seat, reclined -->
  <rect x="80" y="1070" width="330" height="70" rx="20" fill="{SEAT}" stroke="{INK}" stroke-width="6"/>
  <path d="M240 1140 L240 1290" stroke="#8a90a0" stroke-width="16"/>
  <g transform="rotate({RECL} 420 1090)">
    <rect x="392" y="520" width="76" height="590" rx="28" fill="{SEAT}" stroke="{INK}" stroke-width="6"/>
    <rect x="400" y="540" width="60" height="120" rx="20" fill="#f4f4f8" stroke="{INK}" stroke-width="4"/>
    <path d="M392 1060 L392 760 C392 730 370 716 340 716 L310 716 C280 716 266 736 266 766 L266 1070 Z" fill="{HIS}" stroke="{INK}" stroke-width="6"/>
    <use href="#himZ" x="132" y="510" width="400" height="300"/>
    <path d="M300 780 C300 880 330 960 372 990" fill="none" stroke="{HIS_D}" stroke-width="36" stroke-linecap="round"/>
    <ellipse cx="380" cy="996" rx="22" ry="18" fill="#e8b48c" stroke="{INK}" stroke-width="4"/>
  </g>
  <path d="M120 1030 L330 1030 L330 1080 L120 1080 Z" fill="#c8a878" stroke="{INK}" stroke-width="5"/>
  <path d="M130 1060 L100 1280" stroke="#c8a878" stroke-width="50" stroke-linecap="round"/><ellipse cx="86" cy="1290" rx="40" ry="16" fill="#3a3a48" stroke="{INK}" stroke-width="4"/>
  <g font-family="Oswald" font-weight="700" fill="#ffd640" stroke="{INK}" stroke-width="3"><text x="140" y="560" font-size="56" transform="rotate(-10 140 560)">z</text><text x="180" y="510" font-size="44" transform="rotate(-10 180 510)">z</text></g>'''
S.joinpath("01-crush.svg").write_text(svg(FRAME0))

# ---- 02 she holds up the cracked laptop; he shrugs and points at the recline button
S.joinpath("02-shrug.svg").write_text(svg(f'''  <use href="#cabinSide" width="1080" height="1920"/>
  <!-- him, left -->
  <path d="M60 1300 L60 900 C60 840 120 814 168 810 L292 810 C340 814 400 840 400 900 L400 1300 Z" fill="{HIS}" stroke="{INK}" stroke-width="6"/>
  <use href="#himS" x="30" y="570" width="400" height="300"/>
  <path d="M80 900 C30 860 20 800 40 760" fill="none" stroke="{HIS_D}" stroke-width="42" stroke-linecap="round"/>
  <path d="M30 760 C20 740 30 724 50 726 L80 734" fill="#e8b48c" stroke="{INK}" stroke-width="4"/><ellipse cx="44" cy="744" rx="30" ry="18" fill="#e8b48c" stroke="{INK}" stroke-width="4"/>
  <path d="M380 900 C430 960 440 1040 430 1100" fill="none" stroke="{HIS_D}" stroke-width="42" stroke-linecap="round"/>
  <ellipse cx="430" cy="1110" rx="24" ry="22" fill="#e8b48c" stroke="{INK}" stroke-width="4"/><path d="M436 1124 L444 1160" stroke="#e8b48c" stroke-width="14" stroke-linecap="round"/>
  <use href="#button" x="300" y="1130" width="300" height="160"/>
  <!-- her, right -->
  <path d="M590 1300 L590 960 C590 900 650 876 698 872 L822 872 C870 876 920 900 920 960 L920 1300 Z" fill="{HERS}" stroke="{INK}" stroke-width="6"/>
  <use href="#herM" x="560" y="630" width="400" height="300"/>
  <path d="M620 1010 C560 970 470 890 420 852" fill="none" stroke="{HERS_D}" stroke-width="40" stroke-linecap="round"/>
  <path d="M890 1010 C800 980 700 910 640 838" fill="none" stroke="{HERS_D}" stroke-width="40" stroke-linecap="round"/>
  <g transform="translate(390 836) rotate(-6)">{laptop(230, 190)}</g>
  <ellipse cx="420" cy="850" rx="24" ry="20" fill="#a8724e" stroke="{INK}" stroke-width="4"/><ellipse cx="640" cy="826" rx="24" ry="20" fill="#a8724e" stroke="{INK}" stroke-width="4"/>
  <g transform="translate(520 560) rotate(8)"><path d="M-130 -46 L110 -46 L150 0 L110 46 L-130 46 Z" fill="#fff8e0" stroke="{INK}" stroke-width="6"/><circle cx="108" cy="0" r="12" fill="#fff4e4" stroke="{INK}" stroke-width="4"/>
    <text x="-14" y="26" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="76" fill="#d22832">$1,200</text></g>
  <path d="M600 610 L600 650" stroke="{INK}" stroke-width="4"/>'''))

# ---- 03 split
S.joinpath("03-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#fff4e4"/>
  <clipPath id="cl"><rect x="20" y="300" width="440" height="900" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="300" width="440" height="900" rx="30"/></clipPath>
  <rect x="20" y="300" width="440" height="900" rx="30" fill="#b8e8b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="300" width="440" height="900" rx="30" fill="#ffb8b8" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)">
    <rect x="20" y="820" width="440" height="200" fill="{SEAT_D}" stroke="{INK}" stroke-width="6"/>
    <use href="#button" x="40" y="740" width="400" height="213"/>
    <path d="M300 520 C290 600 270 680 250 760" stroke="{HIS_D}" stroke-width="90" stroke-linecap="round" fill="none"/>
    <path d="M232 700 C214 740 206 780 214 820 C222 846 262 846 272 820 C282 790 282 750 276 712 Z" fill="#e8b48c" stroke="{INK}" stroke-width="5"/>
    <path d="M222 812 C232 826 256 826 264 812" fill="#f8d8c8" stroke="{INK}" stroke-width="3"/>
    <g stroke="#ffd640" stroke-width="8" stroke-linecap="round"><path d="M150 830 L120 812 M150 880 L112 886 M340 830 L370 812 M340 880 L378 886"/></g>
  </g>
  <g clip-path="url(#cr)"><g transform="translate(560 940)">{laptop(280, 230)}</g><g transform="translate(620 700) scale(1.3)">{SHARDS}</g></g>
  <text x="469" y="760" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))

S.joinpath("story-verdict.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="370" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #7: YOUR VERDICT ⚖️</text>
  <text x="540" y="450" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">He reclined and broke her laptop. Should he pay?</text>
  <rect x="80" y="620" width="920" height="200" rx="100" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="755" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#ffffff">GUILTY __%</text>
  <rect x="80" y="880" width="920" height="200" rx="100" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="1015" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="#ffffff">NOT GUILTY __%</text>
  <text x="540" y="1300" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="#ffd640">Do you recline your seat? 👇</text>
  <text x="540" y="1560" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="48" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

# ---------------------------------------------------------------- story
Y = [255, 214, 64]
RED = [255, 90, 90]
GRN = [110, 220, 120]
top = [{"text": "JURY #7", "x": 160, "y": 190, "size": 46, "color": Y, "pop": False}]
T = lambda text, y, size=92, color=None, **k: dict({"text": text, "y": y, "size": size, "max_w": 900, "pop": False}, **({"color": color} if color else {}), **k)
hook = [T("HE RECLINED AND", 300, 80), T("BROKE HER LAPTOP", 392, 76, Y)]
PUSH = lambda z0, z1, c=(0.45, 0.5), c1=None: {"z0": z0, "z1": z1, "c0": list(c), "c1": list(c1 or c), "ease": "linear"}
B1, B2, B3, END = 5.0, 4.0, 4.4, 3.5          # -> 16.9s
story = {
 "title": "Jury #7: The Recline", "voice": "am_michael", "speed": 0.9,
 "captions": False, "fade": False, "vignette": 40, "layout": {"cx": 470, "max_w": 880},
 "music_sections": [{"track": "drone", "from": 0.0, "to": 16.9, "fade_in": 0.05, "fade_out": 0.05, "gain": 0.7}],
 "music_volume": 0.5, "ambience": "cabin", "ambience_volume": 0.14,
 "lines": [
  {"at": 0.5, "text": "He reclined his seat… and broke her laptop.", "say": "He reclined his seat... and broke her laptop."},
  {"at": 5.2, "text": "She asked him to pay twelve hundred dollars."},
  {"at": 9.3, "text": "He said: “The seat reclines.”", "say": "He said: \"The seat reclines.\""},
  {"at": 13.9, "text": "Guilty, or not guilty?"}],
 "shots": [
  {"id": "01", "duration": B1, "svg": "scenes/01-crush.svg", "motion": PUSH(1.12, 1.18, (0.5, 0.48), (0.52, 0.49)), "punch": False,
   "overlays": top + hook, "sfx": [{"name": "clunk", "at": 0.0}, {"name": "glass", "at": 0.08}]},
  {"id": "02", "duration": B2, "svg": "scenes/02-shrug.svg", "motion": PUSH(1.0, 1.05), "punch": False,
   "overlays": top + [T("HE REFUSED", 300, 96), T("TO PAY $1,200", 400, 96, Y)]},
  {"id": "03", "duration": B3, "svg": "scenes/03-split.svg", "motion": PUSH(1.0, 1.04, (0.45, 0.45)), "punch": False,
   "overlays": [T("THE SEAT", 380, 60, GRN, x=240, max_w=420), T("RECLINES", 448, 60, GRN, x=240, max_w=420),
                T("HE DIDN'T EVEN", 384, 40, RED, x=698, max_w=430), T("LOOK BACK", 446, 56, RED, x=698, max_w=430)],
   "sfx": [{"name": "chime", "at": 0.0}]},
  {"id": "04", "duration": END, "image_of": "01", "motion": PUSH(1.18, 1.12, (0.52, 0.49), (0.5, 0.48)), "punch": False,
   "overlays": [{"type": "dim", "alpha": 95, "end": END - 0.3}] + top
     + [T("GUILTY or NOT GUILTY? 👇", 290, 54, Y, end=END - 0.3),
        {"type": "button", "text": "GUILTY", "x": 245, "y": 420, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": END - 0.3, "pop": False},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 420, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "end": END - 0.3, "pop": False},
        T("Send this to the friend", 528, 40, end=END - 0.3),
        T("who always reclines 😭 · Follow ⚖️", 582, 40, end=END - 0.3)]
     + [dict(h, start=END - 0.3) for h in hook],
   "sfx": [{"name": "hit", "at": 0.5}]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
