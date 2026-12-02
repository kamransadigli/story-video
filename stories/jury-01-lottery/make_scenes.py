"""JURY #1 The Lottery Ticket: scenes + story (same file for Instagram and YouTube)."""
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
def arm(path, color, w=46):
    return f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="{w+10}" stroke-linecap="round"/><path d="{path}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'

TICKET = f'''<symbol id="ticket" viewBox="0 0 220 120" overflow="visible">
    <rect x="0" y="0" width="220" height="120" rx="8" fill="#fff6c8" stroke="{INK}" stroke-width="5"/>
    <rect x="0" y="0" width="220" height="30" rx="6" fill="#e3243f"/>
    <text x="110" y="23" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="22" fill="#fff">LOTTO</text>
    <g font-family="Oswald" font-weight="700" font-size="24" fill="{INK}"><text x="16" y="64">07 13 22</text><text x="16" y="96">31 38 42</text></g>
    <path d="M168 44 L204 44 L204 104 L168 104 Z" fill="none" stroke="#9a8a6a" stroke-width="3" stroke-dasharray="6 5"/>
  </symbol>'''
# cleaner: 40s, tired but kind eyes, light blue uniform, hair bun with scarf
cleaner_face = face("#c98f66", "#b07a52",
    '<path d="M112 170 C98 70 150 34 204 34 C262 36 308 70 292 170 C300 210 290 232 270 236 L130 236 C112 232 102 210 112 170 Z" fill="#2a1a12" stroke="#15141f" stroke-width="5"/><ellipse cx="200" cy="34" rx="48" ry="34" fill="#2a1a12" stroke="#15141f" stroke-width="4"/>',
    '<path d="M122 120 C120 66 166 50 210 52 C254 54 284 76 278 122 C262 92 236 84 200 86 C170 86 140 96 122 120 Z" fill="#2a1a12" stroke="#15141f" stroke-width="4"/>'
    '<path d="M128 70 C160 46 240 46 272 70 L266 86 C236 66 164 66 134 86 Z" fill="#5aa0c8" stroke="#15141f" stroke-width="4"/>',
    '<ellipse cx="170" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/>'
    '<circle cx="171" cy="150" r="7.5" fill="#4a2a18"/><circle cx="231" cy="150" r="7.5" fill="#4a2a18"/><circle cx="174" cy="146" r="2.6" fill="#fff"/><circle cx="234" cy="146" r="2.6" fill="#fff"/>'
    '<path d="M154 142 C162 136 180 136 188 142 M212 142 C220 136 238 136 246 142" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>'
    '<path d="M156 166 C166 172 178 172 186 166 M214 166 C222 172 234 172 244 166" fill="none" stroke="#9a6a4a" stroke-width="3" stroke-linecap="round"/>'
    '<path d="M150 124 C162 118 178 118 190 122 M210 122 C222 118 238 118 250 124" fill="none" stroke="#2a1a12" stroke-width="5" stroke-linecap="round"/>',
    '<path d="M180 204 C192 210 208 210 220 204" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>')
uniform = f'''<path d="M88 300 C88 258 128 240 168 238 L232 238 C272 240 312 258 312 300 L330 900 L70 900 Z" fill="#8ec4e0" stroke="{INK}" stroke-width="5"/>
    <path d="M168 238 L200 290 L232 238 L250 256 L200 310 L150 256 Z" fill="#ffffff" stroke="{INK}" stroke-width="4"/>
    <path d="M120 420 L280 420 L300 900 L100 900 Z" fill="#f4f1ea" stroke="{INK}" stroke-width="4"/>
    <rect x="160" y="520" width="80" height="60" rx="6" fill="none" stroke="#9aa3a8" stroke-width="4"/>'''
cleanerBust = f'''<symbol id="cleanerBust" viewBox="0 0 400 700" overflow="visible">{uniform}{cleaner_face}</symbol>'''
cleanerHead = f'''<symbol id="cleanerHead" viewBox="0 0 400 420" overflow="visible">
    <path d="M88 300 C88 268 128 250 168 248 L232 248 C272 250 312 268 312 300 L330 420 L70 420 Z" fill="#8ec4e0" stroke="{INK}" stroke-width="5"/>
    <path d="M168 248 L200 296 L232 248 L248 262 L200 314 L152 262 Z" fill="#ffffff" stroke="{INK}" stroke-width="4"/>
    {cleaner_face}
    <!-- hand holding the ticket by her cheek -->
    <ellipse cx="128" cy="214" rx="20" ry="16" fill="#c98f66" stroke="{INK}" stroke-width="4"/>
    <g transform="translate(104 174) rotate(-8)"><use href="#ticket" x="0" y="0" width="76" height="41"/></g>
    <ellipse cx="114" cy="212" rx="10" ry="12" fill="#c98f66" stroke="{INK}" stroke-width="3"/>
  </symbol>'''
# rich couple
man_face = face("#f0c49b", "#dcab82", "",
    '<path d="M124 116 C114 50 160 30 204 32 C254 34 290 58 278 118 C266 84 236 74 200 76 C170 76 140 88 124 116 Z" fill="#9a9a9a" stroke="#15141f" stroke-width="4"/>',
    '<ellipse cx="170" cy="146" rx="15" ry="11" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="146" rx="15" ry="11" fill="#fff" stroke="#15141f" stroke-width="3"/><circle cx="172" cy="148" r="6" fill="#3a2a1a"/><circle cx="232" cy="148" r="6" fill="#3a2a1a"/><path d="M148 120 L192 132 M208 132 L252 120" stroke="#6a6a6a" stroke-width="9" stroke-linecap="round"/>',
    '<path d="M168 200 C186 186 214 186 232 200 C220 214 180 214 168 200 Z" fill="#7a1a24" stroke="#15141f" stroke-width="4"/>')
woman_face = face("#f2cfae", "#dfb48e",
    '<path d="M108 170 C94 60 150 26 204 26 C262 28 310 62 294 170 C304 220 290 250 264 258 L140 258 C114 250 98 220 108 170 Z" fill="#e8c86a" stroke="#15141f" stroke-width="5"/>',
    '<path d="M124 130 C120 62 168 44 212 46 C254 48 282 72 276 130 C264 96 238 84 210 86 C186 102 150 110 124 130 Z" fill="#e8c86a" stroke="#15141f" stroke-width="4"/>',
    '<ellipse cx="170" cy="148" rx="15" ry="11" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="15" ry="11" fill="#fff" stroke="#15141f" stroke-width="3"/><circle cx="170" cy="150" r="6" fill="#2a5a8a"/><circle cx="230" cy="150" r="6" fill="#2a5a8a"/><path d="M150 124 L192 132 M208 132 L250 124" stroke="#8a6a2a" stroke-width="6" stroke-linecap="round"/>',
    '<path d="M176 206 C192 198 208 198 224 206" fill="none" stroke="#c8102e" stroke-width="6" stroke-linecap="round"/>',
    '<circle cx="121" cy="176" r="8" fill="#ffffff" stroke="#15141f" stroke-width="2"/><circle cx="279" cy="176" r="8" fill="#ffffff" stroke="#15141f" stroke-width="2"/>')
def bust(id_, fc, coat, extra=""):
    return f'''<symbol id="{id_}" viewBox="0 0 400 700" overflow="visible">
    <path d="M60 900 L60 330 C60 270 120 244 168 240 L232 240 C280 244 340 270 340 330 L340 900 Z" fill="{coat}" stroke="{INK}" stroke-width="5"/>{extra}{fc}</symbol>'''
richMan = bust("richMan", man_face, "#2a2a36", f'<path d="M168 240 L200 330 L232 240 Z" fill="#f4f1ea" stroke="{INK}" stroke-width="4"/><path d="M192 252 L208 252 L212 320 L200 336 L188 320 Z" fill="#7a1a24"/>')
pearls = "".join(f'<circle cx="{200 + 46 * __import__("math").cos(a):.0f}" cy="{262 + 24 * __import__("math").sin(a):.0f}" r="7" fill="#ffffff" stroke="{INK}" stroke-width="2"/>' for a in [i * 0.35 for i in range(0, 10)])
richWoman = bust("richWoman", woman_face, "#7a1a4a", f'<path d="M160 240 C180 280 220 280 240 240" fill="#f2cfae" stroke="{INK}" stroke-width="4"/>{pearls}')

mansion = f'''
  <linearGradient id="marbleW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf6ec"/><stop offset="1" stop-color="#ece0c8"/></linearGradient>
  <symbol id="kitchen" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="url(#marbleW)"/>
    <rect x="60" y="200" width="520" height="560" fill="#bfe6fa" stroke="#c9a24a" stroke-width="14"/>
    <path d="M320 200 L320 760 M60 480 L580 480" stroke="#c9a24a" stroke-width="10"/>
    <g fill="#ffffff" filter="url(#glow)"><ellipse cx="820" cy="180" rx="90" ry="30"/></g>
    <path d="M820 120 L820 160" stroke="#c9a24a" stroke-width="6"/>
    <rect x="620" y="300" width="380" height="420" fill="#f4ecdc" stroke="{INK}" stroke-width="5"/>
    <g stroke="{INK}" stroke-width="4" fill="#efe6d4"><rect x="640" y="320" width="160" height="180"/><rect x="820" y="320" width="160" height="180"/></g>
    <rect x="0" y="900" width="1080" height="80" fill="#e8dcc4" stroke="{INK}" stroke-width="5"/>
    <rect x="0" y="980" width="1080" height="940" fill="#d8c4a0"/>
    <g stroke="#c4ae86" stroke-width="4">{"".join(f'<line x1="{x}" y1="980" x2="{x-160}" y2="1920"/>' for x in range(80,1300,180))}</g>
    <ellipse cx="540" cy="700" rx="700" ry="700" fill="#fff6dc" opacity="0.4" filter="url(#blur)"/>
  </symbol>
  <symbol id="office" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#e8d4b0"/>
    <rect x="40" y="220" width="1000" height="560" fill="#7a4a2a" stroke="{INK}" stroke-width="5"/>
    <g stroke="#5a3418" stroke-width="8">{"".join(f'<line x1="40" y1="{y}" x2="1040" y2="{y}"/>' for y in (400, 590))}</g>
    <g stroke="{INK}" stroke-width="3">{"".join(f'<rect x="{x}" y="{y}" width="34" height="{h}" fill="{c}"/>' for x, y, h, c in [(70,250,140,"#8c2a2a"),(110,270,120,"#2a5c8c"),(150,250,140,"#c9a24a"),(600,260,130,"#3d6b4f"),(640,250,140,"#8c2a2a"),(90,440,140,"#2a5c8c"),(700,450,130,"#c9a24a"),(740,430,150,"#3d6b4f")])}</g>
    <text x="540" y="720" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="54" fill="#e3b04b">LAW OFFICE</text>
    <rect x="0" y="1100" width="1080" height="820" fill="#5a3a24"/>
    <ellipse cx="540" cy="800" rx="700" ry="700" fill="#fff6dc" opacity="0.35" filter="url(#blur)"/>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + TICKET + cleanerBust + cleanerHead + richMan + richWoman + mansion + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
S.joinpath("01-face.svg").write_text(svg('''  <use href="#kitchen" width="1080" height="1920"/>
  <circle cx="860" cy="560" r="360" fill="#ffd58a" opacity="0.35" filter="url(#blur)"/>
  <use href="#cleanerHead" x="-430" y="80" width="1940" height="2037"/>
  <ellipse cx="420" cy="760" rx="560" ry="640" fill="url(#lamp)" opacity="0.3"/>'''))
S.joinpath("02-trash.svg").write_text(svg(f'''  <use href="#kitchen" width="1080" height="1920"/>
  <use href="#cleanerBust" x="40" y="420" width="560" height="980"/>
  <!-- trash bin -->
  <path d="M600 760 L880 760 L850 1100 L630 1100 Z" fill="#9aa3a8" stroke="{INK}" stroke-width="6"/>
  <rect x="580" y="730" width="320" height="40" rx="10" fill="#7a848e" stroke="{INK}" stroke-width="5"/>
  <g fill="#e8e0cc" stroke="{INK}" stroke-width="3"><path d="M640 730 C660 690 700 700 700 730 Z"/><path d="M780 730 C800 700 840 700 840 730 Z"/></g>
  <!-- arm reaching in, ticket lifted and glowing -->
  {arm("M400 760 C500 720 580 660 650 600", "#8ec4e0")}
  <circle cx="660" cy="590" r="26" fill="#c98f66" stroke="{INK}" stroke-width="4"/>
  <circle cx="700" cy="560" r="160" fill="#ffe14a" opacity="0.45" filter="url(#blur)"/>
  <g transform="translate(660 500) rotate(-10)"><use href="#ticket" width="200" height="109"/></g>
  <g stroke="#ffd640" stroke-width="8" stroke-linecap="round"><path d="M760 440 L790 400 M840 500 L890 480 M640 450 L620 410"/></g>'''))
S.joinpath("03-phone.svg").write_text(svg(f'''  <use href="#kitchen" width="1080" height="1920"/>
  <rect width="1080" height="1920" fill="#fff6dc" opacity="0.3"/>
  <g transform="translate(92 56) scale(0.8) rotate(-4 460 840)">
    <rect x="200" y="380" width="520" height="900" rx="60" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
    <rect x="230" y="430" width="460" height="800" rx="30" fill="#fbf7ef"/>
    <text x="460" y="510" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="#2a3e60">WINNING NUMBERS</text>
    <g font-family="Oswald" font-weight="700" font-size="46" text-anchor="middle">
      {"".join(f'<circle cx="{280 + i*72}" cy="590" r="32" fill="#ffd640" stroke="{INK}" stroke-width="4"/><text x="{280 + i*72}" y="606" fill="{INK}">{n}</text>' for i, n in enumerate(["07", "13", "22", "31", "38", "42"]))}
    </g>
    <g transform="translate(260 660)"><use href="#ticket" width="400" height="218"/></g>
    <g fill="#2a9a4a" font-family="Oswald" font-weight="700" font-size="40">{"".join(f'<text x="{285 + i*72}" y="920" text-anchor="middle">✓</text>' for i in range(6))}</g>
    <text x="460" y="1050" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="96" fill="#2a9a4a">$1,000,000</text>
    <text x="460" y="1120" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="#c8102e">JACKPOT WINNER</text>
  </g>'''))
S.joinpath("04-office.svg").write_text(svg(f'''  <use href="#office" width="1080" height="1920"/>
  <use href="#richMan" x="40" y="520" width="440" height="770"/>
  <use href="#richWoman" x="440" y="540" width="420" height="735"/>
  {arm("M140 900 C220 800 300 760 400 740", "#2a2a36", 50)}
  <path d="M400 740 L470 724" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M400 740 L468 725" stroke="#f0c49b" stroke-width="14" stroke-linecap="round"/>
  <circle cx="396" cy="742" r="26" fill="#f0c49b" stroke="{INK}" stroke-width="4"/>
  <rect x="0" y="1180" width="1080" height="100" fill="#7a4a2a" stroke="{INK}" stroke-width="6"/>
  <g transform="translate(620 1110) rotate(6)"><rect width="200" height="80" fill="#f4f1ea" stroke="{INK}" stroke-width="4"/><text x="100" y="52" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="32" fill="#c8102e">LAWSUIT</text></g>'''))
S.joinpath("05-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <rect x="20" y="300" width="440" height="900" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="300" width="440" height="900" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <clipPath id="cl"><rect x="20" y="300" width="440" height="900" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="300" width="440" height="900" rx="30"/></clipPath>
  <g clip-path="url(#cl)"><use href="#richWoman" x="160" y="560" width="340" height="595"/><use href="#richMan" x="-40" y="560" width="360" height="630"/></g>
  <g clip-path="url(#cr)"><use href="#cleanerBust" x="498" y="560" width="400" height="700"/></g>
  <text x="469" y="760" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))

story = {
 "title": "Jury #1: The Lottery Ticket", "voice": "am_michael", "speed": 1.18,
 "music": "noir", "music_volume": 0.55, "ambience": "museum", "ambience_volume": 0.08,
 "fade": False, "vignette": 60,
 "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
 "lines": [
  {"at": 0.05, "text": "She kept the million-dollar ticket.", "caption_y": 1240},
  {"at": 1.75, "text": "She found it in the trash of the rich family she cleans for. They threw it away by mistake. Now they want it back.", "caption_y": 1250},
  {"at": 8.35, "text": "It was theirs… but they threw it away.", "say": "It was theirs... but they threw it away.", "caption_y": 1250},
  {"at": 10.4, "text": "You're the jury. Guilty, or not guilty? Comment your verdict. Send this to the friend who'd keep it.", "caption_y": 1250}],
 "shots": []}
top = [{"text": "JURY #1", "x": 160, "y": 190, "size": 46, "color": [255, 214, 64], "pop": False}]
hook = [{"text": "SHE KEPT THE", "y": 300, "size": 84, "pop": False}, {"text": "$1,000,000 TICKET", "y": 400, "size": 74, "color": [255, 214, 64], "pop": False}]
story["shots"] = [
  {"id": "01", "duration": 2.0, "svg": "scenes/01-face.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
   "overlays": top + hook, "sfx": "hit"},
  {"id": "02", "duration": 2.6, "svg": "scenes/02-trash.svg", "motion": {"z0": 1.0, "z1": 1.1, "c0": [0.5, 0.42], "c1": [0.56, 0.36], "ease": "out"}, "punch": False,
   "overlays": top + [{"text": "Found in their trash", "y": 300, "size": 76}], "sfx": "whoosh"},
  {"id": "03", "duration": 1.8, "svg": "scenes/03-phone.svg", "motion": {"z0": 1.0, "z1": 1.08, "c0": [0.43, 0.46], "c1": [0.43, 0.5], "ease": "out"}, "punch": False,
   "overlays": top + [{"text": "It was the winner", "y": 300, "size": 80, "color": [255, 214, 64]}], "sfx": [{"name": "ding", "at": 0.5}]},
  {"id": "04", "duration": 1.8, "svg": "scenes/04-office.svg", "motion": {"z0": 1.0, "z1": 1.07, "c0": [0.45, 0.45], "c1": [0.45, 0.43]}, "punch": False, "fx": ["sway"],
   "overlays": top + [{"text": "Now they want it back", "y": 300, "size": 76}], "sfx": "hit"},
  {"id": "05", "duration": 2.1, "svg": "scenes/05-split.svg", "motion": {"z0": 1.0, "z1": 1.04, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"text": "IT WAS", "x": 240, "y": 390, "size": 62, "color": [255, 255, 255]}, {"text": "THEIRS", "x": 240, "y": 460, "size": 70, "color": [255, 90, 90]},
                {"text": "THEY THREW", "x": 698, "y": 390, "size": 58, "color": [255, 255, 255]}, {"text": "IT AWAY", "x": 698, "y": 460, "size": 70, "color": [110, 220, 120], "start": 0.9}],
   "sfx": "whoosh"},
  {"id": "06", "duration": 5.7, "image_of": "01", "motion": {"z0": 1.05, "z1": 1.0, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
   "overlays": top + [{"type": "button", "text": "GUILTY", "x": 245, "y": 330, "w": 400, "h": 130, "bg": [210, 40, 50], "size": 60, "end": 5.4},
                      {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 330, "w": 400, "h": 130, "bg": [40, 150, 70], "size": 56, "start": 0.15, "end": 5.4},
                      {"text": "Comment GUILTY or NOT GUILTY 👇", "y": 475, "size": 44, "start": 1.5, "end": 5.4},
                      {"text": "Send this to the friend", "y": 545, "size": 50, "color": [255, 214, 64], "start": 2.6, "end": 5.4},
                      {"text": "who'd keep it 😈", "y": 610, "size": 50, "color": [255, 214, 64], "start": 2.6, "end": 5.4}]
              + [dict(h, start=5.4) for h in hook],
   "sfx": [{"name": "hit", "at": 0.0}, {"name": "hit", "at": 0.05}]}]
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
