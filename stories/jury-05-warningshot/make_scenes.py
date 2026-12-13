"""JURY #5 The Warning Shot (real case): cartoon recreation. Nobody is shot; no gun is shown.
Characters are generic cartoons and are not meant to look like the real people."""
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
BROWS = {"scared": '<path d="M150 118 L190 110 M210 110 L250 118" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "angry": '<path d="M148 116 L192 132 M208 132 L252 116" stroke="{c}" stroke-width="8" stroke-linecap="round"/>',
         "stern": '<path d="M150 124 L190 128 M210 128 L250 124" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'}
def eyes(iris, mood, brow):
    big = 15 if mood == "scared" else 12
    r = 6 if mood == "scared" else 7
    return (f'<ellipse cx="170" cy="148" rx="17" ry="{big}" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="17" ry="{big}" fill="#fff" stroke="#15141f" stroke-width="3"/>'
            f'<circle cx="170" cy="149" r="{r}" fill="{iris}"/><circle cx="230" cy="149" r="{r}" fill="{iris}"/><circle cx="172" cy="145" r="2.5" fill="#fff"/><circle cx="232" cy="145" r="2.5" fill="#fff"/>'
            + BROWS[mood].format(c=brow))
MOUTH = {"scared": '<path d="M182 208 C190 200 210 200 218 208 C210 214 190 214 182 208 Z" fill="#5a1a24" stroke="#15141f" stroke-width="4"/>',
         "angry": '<path d="M176 212 C190 202 210 202 224 212" fill="none" stroke="#7a3030" stroke-width="6" stroke-linecap="round"/>',
         "stern": '<path d="M182 208 L218 208" stroke="#7a3030" stroke-width="6" stroke-linecap="round"/>'}
# her: early 30s, short curly bob, green top (generic cartoon)
HER_F = ('<path d="M114 150 C96 70 150 32 204 32 C262 34 310 70 290 150 C282 120 270 100 250 92 C220 84 180 84 152 92 C132 100 120 120 114 150 Z" fill="#2a1a14" stroke="#15141f" stroke-width="4"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#2a1a14"/>' for x, y in [(118, 120), (128, 80), (160, 54), (200, 44), (240, 54), (272, 80), (284, 120), (110, 160), (292, 160)]))
def her(): return face("#9a6440", "#80502e", "", HER_F, eyes("#2a1a10", "scared", "#1a1010"), MOUTH["scared"])
HUS_F = '<path d="M122 118 C116 60 166 40 206 42 C250 44 286 66 280 120 C268 96 244 86 206 86 C170 86 140 96 122 118 Z" fill="#3a2a1e" stroke="#15141f" stroke-width="4"/>'
def husband(): return face("#c48a62", "#a8724e", "", HUS_F, eyes("#2a1a10", "angry", "#2a1a12"), MOUTH["angry"], '<path d="M140 190 C150 236 250 236 260 190 C250 216 150 216 140 190 Z" fill="#4a3a30" opacity="0.4"/>')
JUD_F = ('<path d="M118 130 C110 80 130 60 150 56 M282 130 C290 80 270 60 250 56" stroke="#e8e8ee" stroke-width="22" fill="none" stroke-linecap="round"/>'
         '<path d="M150 70 C170 62 230 62 250 70" stroke="#d8c0a8" stroke-width="3" fill="none"/>'
         '<g fill="none" stroke="#3a3a48" stroke-width="5"><rect x="146" y="134" width="50" height="34" rx="10"/><rect x="204" y="134" width="50" height="34" rx="10"/><path d="M196 150 L204 150"/></g>')
def judge(): return face("#e8bc98", "#d0a07c", "", JUD_F, eyes("#3a4a6a", "stern", "#c8c8d0"), MOUTH["stern"])
def bust(id_, fc, top, under=""):
    return f'''<symbol id="{id_}" viewBox="0 0 400 700" overflow="visible">
    <path d="M60 900 L60 330 C60 270 120 244 168 240 L232 240 C280 244 340 270 340 330 L340 900 Z" fill="{top}" stroke="{INK}" stroke-width="5"/>
    <path d="M168 240 C180 280 220 280 232 240" fill="none" stroke="{INK}" stroke-width="4"/>{under}{fc}</symbol>'''
ROBE = '<path d="M168 244 L200 300 L232 244" fill="#ffffff" stroke="#15141f" stroke-width="3"/>'
syms = (bust("herScared", her(), "#3aa880", '<path d="M120 420 C160 380 240 380 280 420" stroke="#2a8a68" stroke-width="10" fill="none"/>')
        + bust("husAngry", husband(), "#8a3a3a") + bust("judgeB", judge(), "#1a1a22", ROBE))
HOLE = lambda x, y, s=1: (f'<g transform="translate({x} {y}) scale({s})"><g fill="#e8e0d0" opacity="0.85"><circle cx="-30" cy="-20" r="18"/><circle cx="26" cy="-28" r="14"/><circle cx="-8" cy="-44" r="12"/><circle cx="34" cy="10" r="10"/></g>'
                          f'<path d="M0 0 L-34 -22 M0 0 L30 -30 M0 0 L38 14 M0 0 L-26 28 M0 0 L6 38" stroke="#6a5a48" stroke-width="3"/>'
                          f'<circle r="14" fill="#2a2420" stroke="#15141f" stroke-width="3"/><circle r="6" fill="#0a0808"/></g>')
extra = f'''
  <symbol id="kitch" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#fbe7b8"/>
    <rect x="620" y="240" width="380" height="400" rx="10" fill="#cfeefc" stroke="#b07a40" stroke-width="14"/><path d="M810 240 L810 640 M620 440 L1000 440" stroke="#b07a40" stroke-width="10"/>
    <path d="M620 240 C680 300 680 460 640 640 L620 640 Z M1000 240 C940 300 940 460 980 640 L1000 640 Z" fill="#f08a6a" opacity="0.9"/>
    <rect x="60" y="260" width="400" height="200" rx="10" fill="#e8a860" stroke="{INK}" stroke-width="5"/><path d="M260 260 L260 460" stroke="{INK}" stroke-width="4"/>
    <g fill="#fff8e8" stroke="#e8cfa0" stroke-width="3">{"".join(f'<rect x="{x}" y="{y}" width="90" height="90"/>' for x in range(0, 1080, 90) for y in (860, 950))}</g>
    <rect x="0" y="1040" width="1080" height="880" fill="#d89a5a"/><rect x="0" y="1040" width="1080" height="30" fill="#b07a40"/>
    <ellipse cx="760" cy="500" rx="520" ry="520" fill="#fff6c8" opacity="0.4" filter="url(#blur)"/>
  </symbol>
  <symbol id="court" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#e8c898"/>
    {"".join(f'<rect x="{x}" y="200" width="60" height="760" fill="#d8b480" stroke="#b08a58" stroke-width="4"/>' for x in (80, 300, 700, 920))}
    <circle cx="500" cy="330" r="90" fill="#f2d68a" stroke="#b08a58" stroke-width="8"/><path d="M500 270 L500 390 M450 300 L550 300 M450 300 L430 350 M550 300 L570 350" stroke="#8a6a38" stroke-width="7" fill="none"/>
    <rect x="0" y="960" width="1080" height="960" fill="#a86e3a"/>
    <ellipse cx="540" cy="600" rx="700" ry="600" fill="#fff4d8" opacity="0.3" filter="url(#blur)"/>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + extra + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
S.joinpath("01-kitchen.svg").write_text(svg(f'''  <use href="#kitch" width="1080" height="1920"/>
  {HOLE(740, 700, 1.4)}
  <use href="#herScared" x="40" y="530" width="520" height="910"/>'''))
S.joinpath("02-hole.svg").write_text(svg(f'''  <use href="#kitch" width="1080" height="1920"/>
  <rect x="0" y="0" width="1080" height="1040" fill="#fbe7b8"/>
  <rect x="560" y="340" width="300" height="700" fill="#f6d8a0" stroke="#b07a40" stroke-width="16"/>
  <rect x="580" y="360" width="260" height="680" fill="#e8c088"/>
  <use href="#husAngry" x="530" y="430" width="360" height="630"/>
  {HOLE(270, 640, 3.0)}'''))
for n, rot in (("up", -40), ("down", 0)):
    S.joinpath(f"03{n}-court.svg").write_text(svg(f'''  <use href="#court" width="1080" height="1920"/>
  <use href="#judgeB" x="300" y="480" width="360" height="630"/>
  <rect x="40" y="900" width="900" height="300" fill="#8a5a2a" stroke="{INK}" stroke-width="6"/><rect x="40" y="900" width="900" height="40" fill="#6a4420" stroke="{INK}" stroke-width="5"/>
  <g transform="translate(640 900) rotate({rot})"><rect x="-14" y="-200" width="28" height="180" rx="10" fill="#a86e3a" stroke="{INK}" stroke-width="6"/><rect x="-80" y="-240" width="160" height="70" rx="16" fill="#6a4420" stroke="{INK}" stroke-width="6"/></g>
  <ellipse cx="640" cy="905" rx="90" ry="18" fill="#5a3818" stroke="{INK}" stroke-width="4"/>
  <g transform="translate(130 960) rotate(-4)"><rect width="400" height="220" fill="#fbf6e6" stroke="{INK}" stroke-width="5"/>
    <text x="200" y="50" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="36" fill="#14141a">SENTENCE</text>
    <g fill="#cfd2da"><rect x="30" y="80" width="340" height="12" rx="6"/><rect x="30" y="108" width="280" height="12" rx="6"/></g></g>'''))
S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="300" width="440" height="900" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="300" width="440" height="900" rx="30"/></clipPath>
  <rect x="20" y="300" width="440" height="900" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="300" width="440" height="900" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><use href="#herScared" x="20" y="520" width="420" height="735"/></g>
  <g clip-path="url(#cr)"><rect x="478" y="300" width="440" height="900" fill="#fbe7b8" opacity="0.5"/>{HOLE(698, 820, 2.6)}</g>
  <text x="469" y="760" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="340" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="66" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #5: WHAT REALLY HAPPENED ⚖️</text>
  <text x="540" y="410" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="38" fill="#e6d8c4">REAL CASE · FLORIDA</text>
  <text x="540" y="500" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="46" fill="#e6d8c4">You voted:</text>
  <rect x="100" y="530" width="420" height="120" rx="60" fill="#d22832" stroke="#15141f" stroke-width="6"/>
  <text x="310" y="610" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="56" fill="#ffffff">GUILTY __%</text>
  <rect x="560" y="530" width="420" height="120" rx="60" fill="#289646" stroke="#15141f" stroke-width="6"/>
  <text x="770" y="610" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="52" fill="#ffffff">NOT GUILTY __%</text>
  <rect x="80" y="720" width="920" height="200" rx="30" fill="#fbf6e6" stroke="#15141f" stroke-width="6"/>
  <text x="540" y="800" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="50" fill="#14141a">She won an appeal.</text>
  <text x="540" y="875" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="46" fill="#14141a">In 2015 she took a plea deal.</text>
  <text x="540" y="1080" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="112" fill="#ffd640" stroke="#15141f" stroke-width="10" paint-order="stroke">FREED AFTER</text>
  <text x="540" y="1205" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="112" fill="#ffd640" stroke="#15141f" stroke-width="10" paint-order="stroke">3 YEARS</text>
  <text x="540" y="1420" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="#ffffff">Was 20 years fair? 👇</text>
  <text x="540" y="1585" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

Y = [255, 214, 64]
RED = [255, 80, 80]
top = [{"text": "JURY #5 · REAL CASE", "x": 300, "y": 190, "size": 44, "color": Y, "pop": False}]
hook = [{"text": "SHE FIRED A", "y": 280, "size": 70, "max_w": 920, "pop": False},
        {"text": "WARNING SHOT.", "y": 362, "size": 70, "max_w": 920, "pop": False},
        {"text": "SHE GOT 20 YEARS.", "y": 455, "size": 82, "max_w": 920, "color": Y, "pop": False}]
law = [{"text": "THE LAW: 20 YEARS,", "y": 295, "size": 70, "max_w": 920, "color": Y}, {"text": "NO EXCEPTIONS", "y": 380, "size": 70, "max_w": 920}]
nop = lambda L: [dict(x, pop=False) for x in L]
FIX = lambda z0, z1: {"z0": z0, "z1": z1, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}
story = {
 "title": "Jury #5: The Warning Shot (real case)", "voice": "am_michael", "speed": 1.1,
 "music": "noir", "music_volume": 0.5, "ambience": "museum", "ambience_volume": 0.08,
 "fade": False, "vignette": 50,
 "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
 "lines": [
  {"at": 0.1, "text": "She fired one warning shot. Nobody got hurt. She got twenty years.", "caption_y": 1250},
  {"at": 4.6, "text": "Real case, Florida. She said her husband was attacking her.", "caption_y": 1250},
  {"at": 8.3, "text": "Self-defense… or a crime? Guilty, or not guilty?", "say": "Self-defense... or a crime? Guilty, or not guilty?", "caption_y": 1250}],
 "shots": [
  {"id": "01", "duration": 1.7, "svg": "scenes/01-kitchen.svg", "motion": FIX(1.0, 1.04), "punch": False, "overlays": top + hook, "sfx": [{"name": "thud", "at": 0.0}]},
  {"id": "02", "duration": 1.25, "svg": "scenes/02-hole.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.4, 0.4], "c1": [0.44, 0.42]}, "punch": False,
   "overlays": top + [{"text": "NOBODY WAS HURT", "y": 300, "size": 72, "max_w": 920, "color": Y}], "sfx": "swoosh"},
  {"id": "03u", "duration": 0.55, "svg": "scenes/03up-court.svg", "motion": FIX(1.0, 1.0), "punch": False, "overlays": top + law},
  {"id": "03d", "duration": 2.5, "svg": "scenes/03down-court.svg", "motion": FIX(1.0, 1.05), "punch": False,
   "overlays": top + nop(law) + [{"text": "20 YEARS", "x": 330, "y": 1080, "size": 110, "color": [230, 30, 40], "start": 0.05}],
   "sfx": [{"name": "hit", "at": 0.0}, {"name": "hit", "at": 0.05}], "flashes": [{"at": 0.0, "dur": 0.12}]},
  {"id": "04", "duration": 4.0, "svg": "scenes/04-split.svg", "motion": FIX(1.0, 1.04), "punch": False,
   "overlays": [{"text": "SELF-DEFENSE", "x": 240, "y": 420, "size": 50, "max_w": 430, "color": [110, 220, 120]},
                {"text": "SHE FIRED", "x": 698, "y": 390, "size": 62, "start": 2.95}, {"text": "A GUN", "x": 698, "y": 460, "size": 70, "color": [255, 90, 90], "start": 2.95}],
   "sfx": [{"name": "whoosh", "at": 0}, {"name": "whoosh", "at": 2.95}]},
  {"id": "05", "duration": 4.0, "image_of": "01", "motion": FIX(1.04, 1.0), "punch": False,
   "overlays": [{"type": "dim", "alpha": 95, "end": 3.7}] + top
     + [{"type": "button", "text": "GUILTY", "x": 245, "y": 320, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": 3.7},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 320, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "start": 0.15, "end": 3.7},
        {"text": "New case every day ⚖️ Follow", "y": 425, "size": 38, "start": 0.3, "end": 3.7},
        {"text": "Comment GUILTY or NOT GUILTY 👇", "y": 500, "size": 44, "start": 0.7, "end": 3.7},
        {"text": "Real outcome tomorrow 👀", "y": 580, "size": 54, "color": Y, "start": 1.3, "end": 3.7}]
     + [dict(h, start=3.7) for h in hook],
   "sfx": [{"name": "pop", "at": 0.0}, {"name": "pop", "at": 0.15}]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
