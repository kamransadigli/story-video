"""JURY #5 Live TV (real case, 1984): cartoon recreation, nothing violent shown.
Characters are generic cartoons and are not meant to look like the real people."""
import json, math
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
BROWS = {"tense": '<path d="M148 120 L192 130 M208 130 L252 120" stroke="{c}" stroke-width="7" stroke-linecap="round"/>',
         "happy": '<path d="M150 120 C162 112 180 112 190 118 M210 118 C220 112 238 112 250 120" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "calm": '<path d="M150 124 L190 124 M210 124 L250 124" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "down": '<path d="M150 128 L190 126 M210 126 L250 128" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'}
def eyes(iris, mood, brow="#2a1a12", look=(0, 0)):
    dx, dy = look
    if mood == "happy":
        e = '<path d="M154 152 C162 140 180 140 188 152 M212 152 C220 140 238 140 246 152" fill="none" stroke="#15141f" stroke-width="6" stroke-linecap="round"/>'
        return e + BROWS["happy"].format(c=brow)
    return (f'<ellipse cx="170" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/>'
            f'<circle cx="{170 + dx}" cy="{150 + dy}" r="7" fill="{iris}"/><circle cx="{230 + dx}" cy="{150 + dy}" r="7" fill="{iris}"/>'
            f'<circle cx="{173 + dx}" cy="{146 + dy}" r="2.5" fill="#fff"/><circle cx="{233 + dx}" cy="{146 + dy}" r="2.5" fill="#fff"/>' + BROWS[mood].format(c=brow))
MOUTH = {"tight": '<path d="M180 208 L220 208" stroke="#7a3030" stroke-width="6" stroke-linecap="round"/>',
         "smile": '<path d="M168 194 C184 222 216 222 232 194 Z" fill="#fff" stroke="#15141f" stroke-width="4"/>',
         "flat": '<path d="M184 208 L216 208" stroke="#7a3030" stroke-width="5" stroke-linecap="round"/>',
         "soft": '<path d="M178 202 C192 212 208 212 222 202" fill="none" stroke="#7a3030" stroke-width="5" stroke-linecap="round"/>'}
CAP = ('<path d="M116 104 C116 40 164 22 202 22 C244 22 286 40 286 104 Z" fill="#c8302a" stroke="#15141f" stroke-width="5"/>'
       '<path d="M116 98 L330 98 C340 100 340 116 326 118 L116 118 Z" fill="#a82420" stroke="#15141f" stroke-width="5"/><rect x="176" y="44" width="50" height="36" rx="6" fill="#ffffff" opacity="0.9"/>')
STACHE = '<path d="M170 190 C182 180 196 182 200 186 C204 182 218 180 230 190 C220 198 208 196 200 192 C192 196 180 198 170 190 Z" fill="#5a3a22" stroke="#15141f" stroke-width="2"/>'
def dad(mood="tense", mouth="tight", look=(0, 0)): return face("#e0a882", "#c88e68", "", '<path d="M120 112 C118 140 122 160 130 170 L138 120 Z M280 112 C282 140 278 160 270 170 L262 120 Z" fill="#6a4426"/>' + CAP, eyes("#3a5a7a", mood, "#5a3a22", look), MOUTH[mouth], STACHE)
SON_F = ('<path d="M122 122 C110 60 160 36 204 38 C252 40 294 66 280 124 C268 98 242 86 210 88 C180 90 146 100 122 122 Z" fill="#9a5a2a" stroke="#15141f" stroke-width="4"/>'
         '<g fill="#c8805a" opacity="0.7"><circle cx="160" cy="176" r="4"/><circle cx="172" cy="184" r="4"/><circle cx="240" cy="176" r="4"/><circle cx="228" cy="184" r="4"/></g>')
def son(mood="happy", mouth="smile"): return face("#f0c4a0", "#d8a882", "", SON_F, eyes("#3a5a7a", mood, "#7a4a22"), MOUTH[mouth])
COP_CAP = ('<path d="M112 100 C112 50 160 34 202 34 C244 34 290 50 290 100 Z" fill="#1f2f5a" stroke="#15141f" stroke-width="5"/>'
           '<path d="M104 96 L298 96 L306 116 L96 116 Z" fill="#14203f" stroke="#15141f" stroke-width="4"/><path d="M190 52 L202 42 L214 52 L210 72 L194 72 Z" fill="#e8c040" stroke="#15141f" stroke-width="2"/>')
def cop(skin, sd): return face(skin, sd, "", COP_CAP, eyes("#2a1a10", "calm"), MOUTH["flat"])
SUSP = '<path d="M122 120 C116 60 166 40 206 42 C250 44 286 66 280 122 C268 96 244 86 206 86 C170 86 140 96 122 120 Z" fill="#8a7a6a" stroke="#15141f" stroke-width="4"/>'
def bust(id_, fc, top, under="", over=""):
    return f'''<symbol id="{id_}" viewBox="0 0 400 700" overflow="visible">
    <path d="M60 900 L60 330 C60 270 120 244 168 240 L232 240 C280 244 340 270 340 330 L340 900 Z" fill="{top}" stroke="{INK}" stroke-width="5"/>
    <path d="M168 240 C180 280 220 280 232 240" fill="none" stroke="{INK}" stroke-width="4"/>{under}{fc}{over}</symbol>'''
PLAID = ''.join(f'<path d="M{x} 260 L{x} 900" stroke="#3a5a9a" stroke-width="10" opacity="0.5"/>' for x in (100, 160, 240, 300)) + ''.join(f'<path d="M60 {y} L340 {y}" stroke="#3a5a9a" stroke-width="10" opacity="0.5"/>' for y in (340, 420, 500))
COPSHIRT = '<path d="M200 260 L200 900" stroke="#14203f" stroke-width="4"/><path d="M240 330 L280 322 L284 360 L244 366 Z" fill="#e8c040" stroke="#15141f" stroke-width="3"/>'
syms = (bust("dadTense", dad(look=(-6, 0)), "#5a8ad0", PLAID) + bust("dadTurn", dad(look=(6, 2)), "#5a8ad0", PLAID)
        + bust("dadSoft", dad("down", "soft"), "#5a8ad0", PLAID)
        + bust("sonHappy", son(), "#3aa860") + bust("sonSoft", son("calm", "soft"), "#3aa860")
        + bust("copA", cop("#c88e66", "#b07650"), "#2a4a8a", COPSHIRT) + bust("copB", cop("#f0c8a4", "#d8a882"), "#2a4a8a", COPSHIRT)
        + bust("suspect", face("#e8c4a0", "#d0a882", "", SUSP, eyes("#2a2a2a", "down", "#6a5a4a", (0, 6)), MOUTH["flat"]), "#9aa0a8"))
CAMERAMAN = f'''<symbol id="cameraman" viewBox="0 0 520 760" overflow="visible">
    <use href="#copB" x="40" y="60" width="400" height="700" opacity="0"/>
    <path d="M100 900 L100 400 C100 340 160 314 208 310 L272 310 C320 314 380 340 380 400 L380 900 Z" fill="#c8a040" stroke="{INK}" stroke-width="5"/>
    {face("#c48a62", "#a8724e", "", '<path d="M122 120 C116 60 166 40 206 42 C250 44 286 66 280 122 C268 96 244 86 206 86 C170 86 140 96 122 120 Z" fill="#2a1a12" stroke="#15141f" stroke-width="4"/>', eyes("#2a1a10", "calm", "#2a1a12", (-8, 0)), MOUTH["flat"]).replace('cx="200"', 'cx="200"')}
    <g transform="translate(20 120)"><rect x="0" y="0" width="300" height="150" rx="16" fill="#3a3a44" stroke="{INK}" stroke-width="6"/>
      <rect x="-90" y="30" width="110" height="90" rx="10" fill="#22222a" stroke="{INK}" stroke-width="6"/><circle cx="-90" cy="75" r="44" fill="#4a6aa8" stroke="{INK}" stroke-width="6"/><circle cx="-90" cy="75" r="20" fill="#9ac0ff"/>
      <rect x="40" y="-34" width="160" height="34" rx="8" fill="#22222a" stroke="{INK}" stroke-width="5"/>
      <circle cx="250" cy="40" r="18" fill="#ff2a2a" stroke="{INK}" stroke-width="4"/><text x="150" y="110" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="#ffffff">NEWS 9</text></g>
  </symbol>'''
NOISE = lambda sid, seed: f'''<filter id="{sid}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="{seed}"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="linear" slope="1.6" intercept="-0.1"/><feFuncG type="linear" slope="1.6" intercept="-0.1"/><feFuncB type="linear" slope="1.6" intercept="-0.1"/></feComponentTransfer></filter>'''
extra = f'''
  <filter id="bgBlur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="8"/></filter>
  {NOISE("static1", 3)}{NOISE("static2", 9)}
  <symbol id="airport80" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#f2d7a8"/>
    <rect x="0" y="0" width="1080" height="200" fill="#e8c890"/>
    <g fill="#fff6d8">{"".join(f'<rect x="{x}" y="40" width="180" height="40" rx="10"/>' for x in (60, 340, 620, 900))}</g>
    <rect x="0" y="300" width="1080" height="560" fill="#9fd6f4" stroke="#b07a40" stroke-width="14"/>
    {"".join(f'<path d="M{x} 300 L{x} 860" stroke="#b07a40" stroke-width="12"/>' for x in (270, 540, 810))}
    <g transform="translate(600 640)"><path d="M0 0 L360 -20 L380 10 L0 30 Z" fill="#ffffff" stroke="{INK}" stroke-width="4"/><path d="M150 0 L240 -90 L270 -90 L220 10 Z" fill="#e85a3a" stroke="{INK}" stroke-width="4"/><path d="M330 -20 L370 -70 L385 -70 L370 0 Z" fill="#e85a3a" stroke="{INK}" stroke-width="4"/></g>
    <rect x="0" y="860" width="1080" height="1060" fill="#d0743a"/>
    <g opacity="0.35">{"".join(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#f2b04a" transform="rotate(45 {x + 20} {y + 20})"/>' for x in range(-20, 1100, 120) for y in range(900, 1920, 120))}</g>
    <rect x="0" y="860" width="1080" height="24" fill="#8a4a24"/>
    <ellipse cx="540" cy="700" rx="700" ry="600" fill="#fff4d8" opacity="0.35" filter="url(#blur)"/>
  </symbol>
  <symbol id="payphone" viewBox="0 0 220 420">
    <rect x="0" y="0" width="220" height="420" rx="16" fill="#b8bec8" stroke="{INK}" stroke-width="6"/>
    <rect x="20" y="20" width="180" height="40" rx="6" fill="#2a5aa8"/><text x="110" y="50" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="28" fill="#ffffff">PHONE</text>
    <g fill="#e8ecf2" stroke="{INK}" stroke-width="3">{"".join(f'<rect x="{50 + c * 44}" y="{110 + r * 44}" width="34" height="34" rx="6"/>' for c in range(3) for r in range(4))}</g>
    <rect x="70" y="300" width="80" height="14" rx="7" fill="#5a5a66"/>
  </symbol>
  {CAMERAMAN}'''
(HERE / "scenes/_defs.svg").write_text(base + syms + extra + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
LIVE = lambda x, y, s=1: f'<g transform="translate({x} {y}) scale({s})"><rect width="150" height="60" rx="12" fill="#d22832" stroke="{INK}" stroke-width="5"/><circle cx="30" cy="30" r="12" fill="#ffffff"/><text x="92" y="44" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="38" fill="#ffffff">LIVE</text></g>'
S.joinpath("01-airport.svg").write_text(svg(f'''  <use href="#airport80" width="1080" height="1920"/>
  <use href="#cameraman" x="560" y="560" width="380" height="555"/>
  {LIVE(700, 575, 1.0)}
  <use href="#payphone" x="20" y="540" width="240" height="460"/>
  <use href="#dadTense" x="130" y="540" width="480" height="840"/>
  <path d="M210 900 C170 830 150 770 160 720" stroke="#5a8ad0" stroke-width="60" stroke-linecap="round" fill="none"/>
  <g transform="rotate(-20 170 700)"><rect x="140" y="630" width="64" height="150" rx="30" fill="#2a2a32" stroke="{INK}" stroke-width="4"/></g>
  <circle cx="164" cy="712" r="30" fill="#e0a882" stroke="{INK}" stroke-width="4"/>
  <path d="M110 760 C110 820 120 880 90 900" stroke="#2a2a32" stroke-width="6" fill="none"/>'''))
S.joinpath("02a-missing.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#cfa878"/>
  <g opacity="0.25">{"".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#6a4a2a"/>' for x in range(30, 1080, 70) for y in range(30, 1920, 70))}</g>
  <g transform="translate(170 470) rotate(-3)">
    <rect width="600" height="800" fill="#fbf6e6" stroke="{INK}" stroke-width="6"/>
    <circle cx="300" cy="18" r="14" fill="#d22832" stroke="{INK}" stroke-width="3"/>
    <text x="300" y="120" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="120" fill="#d22832">MISSING</text>
    <rect x="130" y="160" width="340" height="380" fill="#e8f0f6" stroke="{INK}" stroke-width="5"/>
    <svg x="130" y="160" width="340" height="380" viewBox="40 10 320 360"><use href="#sonHappy" width="400" height="700"/></svg>
    <text x="300" y="620" text-anchor="middle" font-family="Typewriter" font-size="56" fill="#14141a">AGE 11</text>
    <text x="300" y="690" text-anchor="middle" font-family="Typewriter" font-size="40" fill="#5a5a66">HAVE YOU SEEN ME?</text>
    <text x="300" y="750" text-anchor="middle" font-family="Typewriter" font-size="32" fill="#5a5a66">CALL POLICE</text></g>'''))
US = "M120 520 L180 430 L400 410 L640 420 L760 400 L840 360 L900 380 L900 450 L860 520 L880 600 L840 700 L800 760 L780 860 L740 840 L700 760 L600 760 L520 790 L440 760 L380 860 L340 820 L300 760 L200 730 L140 660 L110 590 Z"
S.joinpath("02b-map.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#bfe6f8"/>
  <g transform="translate(40 200) scale(0.92)"><path d="{US}" fill="#f6e2a8" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M110 590 L200 730 L300 760" fill="none" stroke="#e8c070" stroke-width="4"/>
    <circle cx="610" cy="740" r="18" fill="#d22832" stroke="{INK}" stroke-width="4"/><circle cx="170" cy="610" r="18" fill="#2a5aa8" stroke="{INK}" stroke-width="4"/>
    <path d="M600 732 C480 600 300 560 196 600" fill="none" stroke="#d22832" stroke-width="9" stroke-dasharray="22 14" stroke-linecap="round"/><path d="M190 602 L222 570 L230 616 Z" fill="#d22832" stroke="{INK}" stroke-width="3"/><text x="400" y="600" font-size="60">✈️</text>
    <text x="610" y="800" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="46" fill="#14141a">LOUISIANA</text>
    <text x="200" y="560" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="46" fill="#14141a">CALIFORNIA</text></g>'''))
S.joinpath("03a-hall.svg").write_text(svg(f'''  <use href="#airport80" width="1080" height="1920"/>
  <use href="#copA" x="120" y="520" width="300" height="525"/>
  <use href="#copB" x="460" y="540" width="300" height="525"/>
  <use href="#suspect" x="300" y="600" width="300" height="525"/>
  <g fill="#cfd6de" stroke="{INK}" stroke-width="4"><circle cx="420" cy="1060" r="18" fill="none" stroke-width="8"/><circle cx="470" cy="1060" r="18" fill="none" stroke-width="8"/></g>
  <use href="#payphone" x="10" y="760" width="200" height="380"/><use href="#dadTurn" x="20" y="780" width="340" height="595"/>
  <use href="#cameraman" x="700" y="640" width="320" height="470"/>
  {LIVE(760, 560, 0.85)}'''))
S.joinpath("03b-lens.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f2d7a8"/>
  <circle cx="470" cy="880" r="340" fill="#2a2a32" stroke="{INK}" stroke-width="10"/>
  <circle cx="470" cy="880" r="255" fill="#3a4a7a" stroke="#15141f" stroke-width="10"/>
  <circle cx="470" cy="880" r="160" fill="#5a7ad0"/><circle cx="420" cy="820" r="56" fill="#ffffff" opacity="0.6"/>
  {LIVE(335, 470, 1.8)}'''))
for n, f in (("1", "static1"), ("2", "static2")):
    S.joinpath(f"03c-static{n}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#bcbcbc"/><rect width="1080" height="1920" filter="url(#{f})"/>
  <g opacity="0.35">{"".join(f'<rect x="0" y="{y}" width="1080" height="10" fill="#ffffff"/>' for y in range(0, 1920, 40))}</g>
</svg>
''')
S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="300" width="440" height="900" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="300" width="440" height="900" rx="30"/></clipPath>
  <rect x="20" y="300" width="440" height="900" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="300" width="440" height="900" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><use href="#dadSoft" x="-10" y="560" width="380" height="665"/><use href="#sonSoft" x="190" y="680" width="290" height="508"/>
    <path d="M200 1000 C270 950 350 950 420 1000" stroke="#5a8ad0" stroke-width="50" stroke-linecap="round" fill="none"/><circle cx="426" cy="1004" r="26" fill="#e0a882" stroke="{INK}" stroke-width="4"/>
    <text x="320" y="640" font-size="64">❤️</text></g>
  <g clip-path="url(#cr)">
    <g transform="translate(520 860)"><rect width="360" height="70" fill="#8a2a2a" stroke="{INK}" stroke-width="5"/><rect y="70" width="360" height="70" fill="#2a4a8a" stroke="{INK}" stroke-width="5"/><rect y="140" width="360" height="70" fill="#2a6a3a" stroke="{INK}" stroke-width="5"/>
      <text x="180" y="48" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" fill="#e8c040">LAW</text><text x="180" y="118" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" fill="#e8c040">LAW</text><text x="180" y="188" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" fill="#e8c040">LAW</text></g>
    <g transform="translate(700 720) rotate(-30)"><rect x="-90" y="-40" width="180" height="80" rx="16" fill="#8a5a2a" stroke="{INK}" stroke-width="6"/><rect x="-14" y="40" width="28" height="200" rx="10" fill="#a86e3a" stroke="{INK}" stroke-width="6"/></g>
    <ellipse cx="700" cy="1150" rx="130" ry="30" fill="#8a5a2a" stroke="{INK}" stroke-width="5"/></g>
  <text x="469" y="760" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="340" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="74" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #5: THE REAL VERDICT ⚖️</text>
  <text x="540" y="410" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="38" fill="#e6d8c4">REAL CASE · LOUISIANA · 1984</text>
  <text x="540" y="500" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="46" fill="#e6d8c4">You voted:</text>
  <rect x="100" y="530" width="420" height="120" rx="60" fill="#d22832" stroke="#15141f" stroke-width="6"/>
  <text x="310" y="610" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="56" fill="#ffffff">GUILTY __%</text>
  <rect x="560" y="530" width="420" height="120" rx="60" fill="#289646" stroke="#15141f" stroke-width="6"/>
  <text x="770" y="610" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="52" fill="#ffffff">NOT GUILTY __%</text>
  <rect x="80" y="720" width="920" height="200" rx="30" fill="#fbf6e6" stroke="#15141f" stroke-width="6"/>
  <text x="540" y="800" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="52" fill="#14141a">The court: Manslaughter.</text>
  <text x="540" y="875" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="44" fill="#14141a">7-year SUSPENDED sentence + probation.</text>
  <text x="540" y="1080" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="#ffd640" stroke="#15141f" stroke-width="10" paint-order="stroke">HE NEVER WENT</text>
  <text x="540" y="1200" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="#ffd640" stroke="#15141f" stroke-width="10" paint-order="stroke">TO PRISON.</text>
  <text x="540" y="1420" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="56" fill="#ffffff">Did the judge get it right? 👇</text>
  <text x="540" y="1585" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">Real case every week ⚖️</text>
</svg>
''')

Y = [255, 214, 64]
top = [{"text": "JURY #5 · REAL CASE · 1984", "x": 440, "y": 190, "size": 40, "color": Y, "pop": False}]
hook = [{"text": "HE KILLED HIS", "y": 285, "size": 74, "max_w": 900, "pop": False},
        {"text": "SON'S KIDNAPPER", "y": 372, "size": 74, "max_w": 900, "color": Y, "pop": False},
        {"text": "ON LIVE TV", "y": 459, "size": 74, "max_w": 900, "color": Y, "pop": False}]
kid = [{"text": "HIS 11-YEAR-OLD SON", "y": 295, "size": 64, "max_w": 900}, {"text": "WAS KIDNAPPED", "y": 380, "size": 78, "max_w": 900, "color": Y}]
cams = [{"text": "THE CAMERAS SAW", "y": 295, "size": 66, "max_w": 900}, {"text": "EVERYTHING", "y": 380, "size": 80, "max_w": 900, "color": Y}]
nop = lambda L: [dict(x, pop=False) for x in L]
static = [{"id": f"03c{k}", "duration": 0.1, "motion": {"z0": 1.0, "z1": 1.0, "c0": [0.5, 0.5], "c1": [0.5, 0.5], "ease": "linear"}, "punch": False,
           "overlays": top + nop(cams), **({"svg": f"scenes/03c-static{k + 1}.svg"} if k < 2 else {"image_of": f"03c{k % 2}"})} for k in range(5)]
static[0]["flashes"] = [{"at": 0.0, "dur": 0.25}]
static[0]["sfx"] = [{"name": "static", "at": 0.0}]
story = {
 "title": "Jury #5: Live TV (real case, 1984)", "voice": "am_michael", "speed": 1.22,
 "music": "noir", "music_volume": 0.5, "chatter": True, "chatter_volume": 0.05, "ambience": "museum", "ambience_volume": 0.08,
 "fade": False, "vignette": 50, "silence": [[10.0, 10.5]],
 "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
 "lines": [
  {"at": 0.1, "text": "He killed his son's kidnapper, on live TV.", "caption_y": 1250},
  {"at": 3.05, "text": "A real case, from 1984. His eleven-year-old son was kidnapped.", "say": "A real case, from nineteen eighty-four. His eleven-year-old son was kidnapped.", "caption_y": 1250},
  {"at": 7.55, "text": "Police brought the kidnapper back. The father was waiting.", "caption_y": 1250},
  {"at": 10.55, "text": "He protected his child, but took the law into his own hands.", "caption_y": 1250},
  {"at": 13.95, "text": "You're the jury. Guilty, or not guilty?", "caption_y": 1250}],
 "shots": [
  {"id": "01", "duration": 3.0, "svg": "scenes/01-airport.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False, "overlays": top + hook, "sfx": [{"name": "ding", "at": 0.1}]},
  {"id": "02a", "duration": 2.2, "svg": "scenes/02a-missing.svg", "motion": {"z0": 1.0, "z1": 1.07, "c0": [0.44, 0.45], "c1": [0.44, 0.44]}, "punch": False,
   "overlays": top + kid, "sfx": [{"name": "whoosh", "at": 0}] + [{"name": "tick1", "at": 0.45 + k * 0.11} for k in range(8)]},
  {"id": "02b", "duration": 2.3, "svg": "scenes/02b-map.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.46, 0.4], "c1": [0.42, 0.4]}, "punch": False,
   "overlays": top + nop(kid) + [{"type": "circle", "x": 601, "y": 881, "rx": 70, "ry": 60, "width": 10, "start": 0.2, "draw": 0.4}], "sfx": "swoosh"},
  {"id": "03a", "duration": 1.75, "svg": "scenes/03a-hall.svg", "motion": {"z0": 1.0, "z1": 1.07, "c0": [0.45, 0.45], "c1": [0.45, 0.47]}, "punch": False,
   "overlays": top + cams, "sfx": [{"name": "shutter", "at": 0.3}, {"name": "shutter", "at": 0.8}]},
  {"id": "03b", "duration": 0.75, "svg": "scenes/03b-lens.svg", "motion": {"z0": 1.0, "z1": 1.15, "c0": [0.44, 0.42], "c1": [0.44, 0.42], "ease": "in"}, "punch": False,
   "overlays": top + nop(cams), "sfx": [{"name": "shutter", "at": 0.2}]},
 ] + static + [
  {"id": "04", "duration": 3.45, "svg": "scenes/04-split.svg", "motion": {"z0": 1.0, "z1": 1.04, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"text": "HE PROTECTED", "x": 240, "y": 380, "size": 50, "max_w": 430}, {"text": "HIS CHILD", "x": 240, "y": 445, "size": 62, "color": [110, 220, 120]},
                {"text": "HE TOOK", "x": 698, "y": 370, "size": 50, "start": 1.1}, {"text": "THE LAW", "x": 698, "y": 428, "size": 50, "start": 1.1},
                {"text": "INTO HIS", "x": 698, "y": 490, "size": 54, "color": [255, 90, 90], "start": 1.1}, {"text": "OWN HANDS", "x": 698, "y": 550, "size": 54, "color": [255, 90, 90], "start": 1.1}],
   "sfx": [{"name": "whoosh", "at": 0}]},
  {"id": "05", "duration": 3.0, "image_of": "01", "motion": {"z0": 1.06, "z1": 1.0, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"type": "dim", "alpha": 95, "end": 2.8}] + top
     + [{"type": "button", "text": "GUILTY", "x": 245, "y": 320, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": 2.8},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 320, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "start": 0.15, "end": 2.8},
        {"text": "Real case every week ⚖️ Follow", "y": 425, "size": 38, "start": 0.3, "end": 2.8},
        {"text": "Comment GUILTY or NOT GUILTY 👇", "y": 500, "size": 44, "start": 0.8, "end": 2.8},
        {"text": "Real verdict in my Story", "y": 575, "size": 50, "color": Y, "start": 1.4, "end": 2.8},
        {"text": "tomorrow 👀", "y": 640, "size": 50, "color": Y, "start": 1.4, "end": 2.8}]
     + [dict(h, start=2.8) for h in hook],
   "sfx": [{"name": "hit", "at": 0.05}, {"name": "hit", "at": 0.1}]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
