"""JURY #6 She Wasn't Sick (real case): cartoon recreation. No violence is shown.
Characters are generic cartoons and are not meant to look like the real people."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]

SKIN, SKIN_D = "#f2c6a4", "#dca484"
def face(skin, skin_d, hair_front, eyes, mouth, extra="", hair_back=""):
    return f'''{hair_back}
    <rect x="178" y="200" width="44" height="50" fill="{skin_d}"/>
    <ellipse cx="200" cy="140" rx="80" ry="94" fill="{skin}" stroke="{INK}" stroke-width="5"/>
    <ellipse cx="121" cy="150" rx="13" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="279" cy="150" rx="13" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/>
    {hair_front}{eyes}
    <path d="M200 146 C194 170 193 180 202 183" fill="none" stroke="{skin_d}" stroke-width="4" stroke-linecap="round"/>
    {mouth}{extra}'''
BROWS = {"neutral": '<path d="M150 120 L190 118 M210 118 L250 120" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "sad": '<path d="M150 124 L190 112 M210 112 L250 124" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "happy": '<path d="M150 116 C162 106 180 106 190 112 M210 112 C220 106 238 106 250 116" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'}
def eyes(iris, mood, brow):
    if mood == "happy":
        e = '<path d="M155 150 C162 138 180 138 187 150 M213 150 C220 138 238 138 245 150" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>'
    else:
        e = (f'<ellipse cx="170" cy="148" rx="18" ry="15" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="18" ry="15" fill="#fff" stroke="#15141f" stroke-width="3"/>'
             f'<circle cx="170" cy="150" r="8" fill="{iris}"/><circle cx="230" cy="150" r="8" fill="{iris}"/><circle cx="173" cy="146" r="3" fill="#fff"/><circle cx="233" cy="146" r="3" fill="#fff"/>'
             '<path d="M152 140 L146 134 M248 140 L254 134" stroke="#15141f" stroke-width="3" stroke-linecap="round"/>')
    return e + BROWS[mood].format(c=brow)
MOUTH = {"neutral": '<path d="M186 208 C194 212 206 212 214 208" fill="none" stroke="#9a4a4a" stroke-width="5" stroke-linecap="round"/>',
         "sad": '<path d="M184 212 C192 204 208 204 216 212" fill="none" stroke="#9a4a4a" stroke-width="5" stroke-linecap="round"/>',
         "happy": '<path d="M174 198 C186 222 214 222 226 198 Z" fill="#fff" stroke="#15141f" stroke-width="4"/>'}
# girl: shaved head (soft stubble shading), no glasses; thin feeding tube from the nose, taped on the cheek
BALD = '<path d="M124 120 C128 70 160 48 200 46 C240 48 272 70 276 120 C260 96 236 86 200 86 C164 86 140 96 124 120 Z" fill="#d8ac8a" opacity="0.55"/>'
TUBE = ('<path d="M192 176 C170 182 150 186 132 196 C116 206 112 230 118 260" fill="none" stroke="#f4f8ff" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M192 176 C170 182 150 186 132 196 C116 206 112 230 118 260" fill="none" stroke="#8ab0c8" stroke-width="2"/>'
        '<rect x="140" y="176" width="34" height="20" rx="4" fill="#fff7e8" stroke="#c8b8a0" stroke-width="2" transform="rotate(-12 157 186)"/>')
CHEEK = '<ellipse cx="156" cy="180" rx="14" ry="8" fill="#f0a0a0" opacity="0.35"/><ellipse cx="244" cy="180" rx="14" ry="8" fill="#f0a0a0" opacity="0.35"/>'
def girl(mood): return face(SKIN, SKIN_D, BALD, eyes("#4a6a3a", mood, "#b08a6a"), MOUTH[mood], CHEEK + TUBE)
# mom: auburn hair in a bun, no glasses, big smile
MOM_B = '<circle cx="200" cy="38" r="40" fill="#b0542a" stroke="#15141f" stroke-width="4"/>'
MOM_F = '<path d="M118 140 C108 70 156 44 202 44 C250 44 294 72 282 140 C272 110 250 92 200 90 C156 92 130 108 118 140 Z" fill="#c0602e" stroke="#15141f" stroke-width="4"/>'
def mom(): return face("#f4cdb0", "#e0ac8c", MOM_F, eyes("#3a3a6a", "happy", "#7a3a1a"), MOUTH["happy"], CHEEK, MOM_B)
def head(id_, fc): return f'<symbol id="{id_}" viewBox="0 0 400 300" overflow="visible">{fc}</symbol>'

PINK, PINK_D = "#ff86b8", "#d85a90"
TOP, TOP_D = "#8ac8f0", "#5a9ac8"
def chair_back():
    return f'''<path d="M362 900 L362 870 M558 900 L558 870" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
    <rect x="316" y="880" width="288" height="300" rx="24" fill="{PINK}" stroke="{INK}" stroke-width="6"/>'''
def chair_front():
    return f'''<ellipse cx="290" cy="1190" rx="30" ry="190" fill="#3a3a48" stroke="{INK}" stroke-width="6"/><ellipse cx="290" cy="1190" rx="14" ry="150" fill="none" stroke="{PINK}" stroke-width="6"/>
    <ellipse cx="630" cy="1190" rx="30" ry="190" fill="#3a3a48" stroke="{INK}" stroke-width="6"/><ellipse cx="630" cy="1190" rx="14" ry="150" fill="none" stroke="{PINK}" stroke-width="6"/>
    <rect x="296" y="1098" width="80" height="26" rx="12" fill="{PINK_D}" stroke="{INK}" stroke-width="5"/><rect x="544" y="1098" width="80" height="26" rx="12" fill="{PINK_D}" stroke="{INK}" stroke-width="5"/>
    <rect x="316" y="1170" width="288" height="36" rx="10" fill="{PINK_D}" stroke="{INK}" stroke-width="5"/>
    <path d="M380 1206 L370 1340 M540 1206 L550 1340" stroke="#9a9aa8" stroke-width="10"/>
    <rect x="340" y="1336" width="240" height="24" rx="8" fill="{PINK_D}" stroke="{INK}" stroke-width="5"/>'''
def girl_seated(hd):
    # torso, arms on the armrests, legs down to the footrest
    return f'''<path d="M340 1176 L340 1000 C340 966 372 950 410 948 L510 948 C548 950 580 966 580 1000 L580 1176 Z" fill="{TOP}" stroke="{INK}" stroke-width="6"/>
    <path d="M436 950 C446 972 474 972 484 950" fill="none" stroke="{INK}" stroke-width="4"/>
    <path d="M346 990 C320 1030 318 1080 336 1110" fill="none" stroke="{TOP_D}" stroke-width="44" stroke-linecap="round"/>
    <path d="M574 990 C600 1030 602 1080 584 1110" fill="none" stroke="{TOP_D}" stroke-width="44" stroke-linecap="round"/>
    <circle cx="338" cy="1112" r="22" fill="{SKIN}" stroke="{INK}" stroke-width="4"/><circle cx="582" cy="1112" r="22" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>
    <rect x="356" y="1150" width="208" height="70" rx="26" fill="#f6f0ff" stroke="{INK}" stroke-width="5"/>
    <rect x="378" y="1210" width="70" height="128" rx="20" fill="#f6f0ff" stroke="{INK}" stroke-width="5"/><rect x="472" y="1210" width="70" height="128" rx="20" fill="#f6f0ff" stroke="{INK}" stroke-width="5"/>
    <ellipse cx="410" cy="1340" rx="44" ry="18" fill="#ffffff" stroke="{INK}" stroke-width="4"/><ellipse cx="510" cy="1340" rx="44" ry="18" fill="#ffffff" stroke="{INK}" stroke-width="4"/>
    <use href="#{hd}" x="260" y="704" width="400" height="300"/>'''
def girl_chair(id_, hd):
    return f'<symbol id="{id_}" viewBox="0 0 1080 1920" overflow="visible">{chair_back()}{girl_seated(hd)}{chair_front()}</symbol>'

syms = (head("gN", girl("neutral")) + head("gS", girl("sad")) + head("momH", mom())
        + girl_chair("chairN", "gN") + girl_chair("chairS", "gS")
        + f'<symbol id="chairE" viewBox="0 0 1080 1920" overflow="visible">{chair_back()}<rect x="330" y="1140" width="260" height="40" fill="{PINK}" stroke="{INK}" stroke-width="5"/>{chair_front()}</symbol>')
extra = f'''
  <symbol id="room" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#ffe3cc"/>
    <g fill="#ffd3b4">{"".join(f'<rect x="{x}" y="0" width="45" height="1100"/>' for x in range(0, 1080, 90))}</g>
    <rect x="640" y="520" width="300" height="340" rx="12" fill="#cdeefc" stroke="#c08a5a" stroke-width="14"/><path d="M790 520 L790 860 M640 690 L940 690" stroke="#c08a5a" stroke-width="10"/>
    <path d="M640 520 C700 580 700 760 660 860 L640 860 Z M940 520 C880 580 880 760 920 860 L940 860 Z" fill="#ff9ab8" opacity="0.9"/>
    <rect x="80" y="560" width="160" height="200" rx="8" fill="#fff6e0" stroke="#c08a5a" stroke-width="10"/><circle cx="160" cy="640" r="40" fill="#ffd3e4"/><path d="M110 730 L150 680 L180 710 L210 680" stroke="#8ac0a0" stroke-width="10" fill="none"/>
    <rect x="0" y="1100" width="1080" height="820" fill="#e8b07a"/><rect x="0" y="1100" width="1080" height="24" fill="#c08a5a"/>
    <g stroke="#d8a06a" stroke-width="4">{"".join(f'<path d="M0 {y} L1080 {y}"/>' for y in range(1200, 1920, 100))}</g>
    <ellipse cx="540" cy="800" rx="640" ry="560" fill="#fff6d0" opacity="0.45" filter="url(#blur)"/>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + extra + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
MOM_BODY = f'''<path d="M300 1000 L300 780 C300 736 350 712 410 708 L510 708 C570 712 620 736 620 780 L620 1000 Z" fill="#ffd66a" stroke="{INK}" stroke-width="6"/>
  <use href="#momH" x="260" y="466" width="400" height="300"/>'''
MOM_HANDS = f'''<path d="M312 790 C296 860 310 930 360 968" fill="none" stroke="#f0c040" stroke-width="34" stroke-linecap="round"/>
  <path d="M608 790 C624 860 610 930 560 968" fill="none" stroke="#f0c040" stroke-width="34" stroke-linecap="round"/>
  <ellipse cx="372" cy="968" rx="34" ry="22" fill="#f4cdb0" stroke="{INK}" stroke-width="4"/><ellipse cx="548" cy="968" rx="34" ry="22" fill="#f4cdb0" stroke="{INK}" stroke-width="4"/>'''
S.joinpath("01-home.svg").write_text(svg(f'''  <use href="#room" width="1080" height="1920"/>
  <g transform="translate(460 470) scale(1.2) translate(-460 -470)">
  {MOM_BODY}
  <use href="#chairN" width="1080" height="1920"/>
  {MOM_HANDS}</g>'''))
# she stands up and walks away from the empty wheelchair
S.joinpath("02-stand.svg").write_text(svg(f'''  <use href="#room" width="1080" height="1920"/>
  <g transform="translate(30 230) scale(0.78)"><use href="#chairE" width="1080" height="1920"/></g>
  <g transform="translate(190 0)">
    <path d="M410 1060 L396 1300" stroke="#f6f0ff" stroke-width="62" stroke-linecap="round"/><path d="M500 1060 L538 1290" stroke="#f6f0ff" stroke-width="62" stroke-linecap="round"/>
    <path d="M410 1060 L396 1300 M500 1060 L538 1290" stroke="{INK}" stroke-width="4" fill="none" opacity="0"/>
    <ellipse cx="388" cy="1318" rx="46" ry="18" fill="#ffffff" stroke="{INK}" stroke-width="4"/><ellipse cx="552" cy="1306" rx="46" ry="18" fill="#ffffff" stroke="{INK}" stroke-width="4"/>
    <path d="M370 1080 L370 840 C370 806 396 790 420 788 L500 788 C524 790 550 806 550 840 L550 1080 Z" fill="{TOP}" stroke="{INK}" stroke-width="6"/>
    <path d="M376 830 C340 900 336 960 352 1010" fill="none" stroke="{TOP_D}" stroke-width="40" stroke-linecap="round"/>
    <path d="M544 830 C590 880 610 930 604 980" fill="none" stroke="{TOP_D}" stroke-width="40" stroke-linecap="round"/>
    <circle cx="354" cy="1014" r="20" fill="{SKIN}" stroke="{INK}" stroke-width="4"/><circle cx="604" cy="984" r="20" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>
    <use href="#gN" x="260" y="546" width="400" height="300"/>
  </g>'''))
S.joinpath("03-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#fff0e0"/>
  <clipPath id="cl"><rect x="20" y="300" width="440" height="900" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="300" width="440" height="900" rx="30"/></clipPath>
  <rect x="20" y="300" width="440" height="900" rx="30" fill="#b8e8b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="300" width="440" height="900" rx="30" fill="#ffb8b8" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><g transform="translate(-130 70) scale(0.80)"><use href="#chairS" width="1080" height="1920"/></g></g>
  <g clip-path="url(#cr)">
    <rect x="478" y="1060" width="440" height="140" fill="#9ad08a"/>
    <path d="M520 720 L698 560 L876 720 Z" fill="#c8605a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
    <rect x="540" y="716" width="316" height="350" fill="#fff4dc" stroke="{INK}" stroke-width="6"/>
    <rect x="566" y="760" width="74" height="74" fill="#cdeefc" stroke="{INK}" stroke-width="5"/><rect x="756" y="760" width="74" height="74" fill="#cdeefc" stroke="{INK}" stroke-width="5"/>
    <rect x="652" y="880" width="92" height="186" rx="6" fill="#a8683a" stroke="{INK}" stroke-width="5"/><circle cx="728" cy="976" r="6" fill="#ffd640"/>
    <g transform="translate(698 925) rotate(-12)"><rect x="-170" y="-20" width="340" height="40" fill="#ffd640" stroke="{INK}" stroke-width="4"/>
      <text x="0" y="12" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="28" fill="#15141f">POLICE LINE</text></g>
    <g transform="translate(698 1015) rotate(10)"><rect x="-170" y="-20" width="340" height="40" fill="#ffd640" stroke="{INK}" stroke-width="4"/>
      <text x="0" y="12" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="28" fill="#15141f">DO NOT CROSS</text></g>
  </g>
  <text x="469" y="760" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="340" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="66" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #6: WHAT REALLY HAPPENED ⚖️</text>
  <text x="540" y="410" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="38" fill="#e6d8c4">REAL CASE · MISSOURI</text>
  <text x="540" y="500" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="46" fill="#e6d8c4">You voted:</text>
  <rect x="100" y="530" width="420" height="120" rx="60" fill="#d22832" stroke="#15141f" stroke-width="6"/>
  <text x="310" y="610" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="56" fill="#ffffff">GUILTY __%</text>
  <rect x="560" y="530" width="420" height="120" rx="60" fill="#289646" stroke="#15141f" stroke-width="6"/>
  <text x="770" y="610" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="52" fill="#ffffff">NOT GUILTY __%</text>
  <rect x="80" y="720" width="920" height="200" rx="30" fill="#fbf6e6" stroke="#15141f" stroke-width="6"/>
  <text x="540" y="800" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="50" fill="#14141a">She got 10 years.</text>
  <text x="540" y="875" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="50" fill="#14141a">Her boyfriend got <tspan fill="#d22832">LIFE</tspan>.</text>
  <text x="540" y="1080" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="112" fill="#ffd640" stroke="#15141f" stroke-width="10" paint-order="stroke">SHE WAS FREED</text>
  <text x="540" y="1205" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="112" fill="#ffd640" stroke="#15141f" stroke-width="10" paint-order="stroke">IN 2023</text>
  <text x="540" y="1420" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="#ffffff">Fair or not? 👇</text>
  <text x="540" y="1585" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

# ---------------------------------------------------------------- story
Y = [255, 214, 64]
top = [{"text": "JURY #6 · REAL CASE", "x": 300, "y": 190, "size": 44, "color": Y, "pop": False}]
T = lambda text, y, size=92, color=None, **k: dict({"text": text, "y": y, "size": size, "max_w": 900, "pop": False}, **({"color": color} if color else {}), **k)
hook = [T("HER MOM SAID", 300), T("SHE WAS SICK", 400, color=Y)]
PUSH = lambda z0, z1, c=(0.45, 0.45), c1=None: {"z0": z0, "z1": z1, "c0": list(c), "c1": list(c1 or c), "ease": "linear"}
B1, B2, B3, END = 5.0, 4.0, 4.4, 3.5          # beat lengths -> total 16.9s
story = {
 "title": "Jury #6: She Wasn't Sick (real case)", "voice": "am_michael", "speed": 0.9,
 "captions": False, "fade": False, "vignette": 40, "layout": {"cx": 470, "max_w": 880},
 "music_sections": [{"track": "musicbox", "from": 0.0, "to": 5.0, "fade_out": 0.4},
                    {"track": "drone", "from": 9.0, "to": 16.9, "fade_in": 0.8, "fade_out": 0.6, "gain": 0.8}],
 "music_volume": 0.55, "ambience": "suburb", "ambience_volume": 0.05,
 "lines": [
  {"at": 0.4, "text": "Her mom told everyone she was sick."},
  {"at": 5.0, "text": "She wasn't."},
  {"at": 6.68, "text": "For years."},
  {"at": 9.0, "text": "So she had her mom killed."},
  {"at": 11.43, "text": "Victim… or murderer?", "say": "Victim... or murderer?"},
  {"at": 13.9, "text": "Guilty, or not guilty?"}],
 "shots": [
  {"id": "01", "duration": B1, "svg": "scenes/01-home.svg", "motion": PUSH(1.0, 1.06, (0.45, 0.5)), "punch": False, "overlays": top + hook},
  {"id": "02", "duration": B2, "svg": "scenes/02-stand.svg", "motion": PUSH(1.02, 1.08, (0.5, 0.5), (0.56, 0.5)), "punch": False,
   "overlays": top + [T("SHE WASN'T.", 300, 100, Y), T("FOR YEARS.", 405, 100)]},
  {"id": "03", "duration": B3, "svg": "scenes/03-split.svg", "motion": PUSH(1.0, 1.04, (0.45, 0.45)), "punch": False,
   "overlays": [T("SHE WAS", 380, 56, [110, 220, 120], x=240, max_w=420), T("A VICTIM", 445, 56, [110, 220, 120], x=240, max_w=420),
                T("SHE HAD HER", 380, 52, [255, 90, 90], x=698, max_w=420), T("MOM KILLED", 445, 56, [255, 90, 90], x=698, max_w=420)]},
  {"id": "04", "duration": END, "image_of": "01", "motion": PUSH(1.06, 1.0, (0.45, 0.5)), "punch": False,
   "overlays": [{"type": "dim", "alpha": 95, "end": END - 0.3}] + top
     + [T("GUILTY or NOT GUILTY? 👇", 290, 58, Y, end=END - 0.3),
        {"type": "button", "text": "GUILTY", "x": 245, "y": 420, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": END - 0.3, "pop": False},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 420, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "end": END - 0.3, "pop": False},
        T("Real outcome tomorrow 👀 · Follow ⚖️", 530, 36, end=END - 0.3)]
     + [dict(h, start=END - 0.3) for h in hook],
   "sfx": [{"name": "hit", "at": 0.5}]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
