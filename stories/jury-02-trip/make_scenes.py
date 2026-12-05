"""JURY #2 The Canceled Trip: scenes + story."""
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
def eyes(iris="#3a2a1a", mood="neutral"):
    base_ = f'<ellipse cx="170" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/><circle cx="172" cy="150" r="7" fill="{iris}"/><circle cx="232" cy="150" r="7" fill="{iris}"/><circle cx="175" cy="146" r="2.5" fill="#fff"/><circle cx="235" cy="146" r="2.5" fill="#fff"/>'
    brows = {"neutral": '<path d="M150 126 L190 124 M210 124 L250 126" stroke="#2a1a12" stroke-width="6" stroke-linecap="round"/>',
             "determined": '<path d="M148 122 L192 132 M208 132 L252 122" stroke="#2a1a12" stroke-width="7" stroke-linecap="round"/>',
             "happy": '<path d="M150 122 C162 114 180 114 190 120 M210 120 C220 114 238 114 250 122" fill="none" stroke="#2a1a12" stroke-width="6" stroke-linecap="round"/>',
             "shocked": '<path d="M148 112 C162 102 180 102 190 110 M210 110 C220 102 238 102 252 112" fill="none" stroke="#2a1a12" stroke-width="6" stroke-linecap="round"/>',
             "sad": '<path d="M150 118 L190 128 M210 128 L250 118" stroke="#2a1a12" stroke-width="6" stroke-linecap="round"/>'}[mood]
    return base_ + brows
MOUTH = {"slight": '<path d="M180 204 C194 208 210 206 222 200" fill="none" stroke="#a8465a" stroke-width="5" stroke-linecap="round"/>',
         "smile": '<path d="M168 194 C184 222 216 222 232 194 Z" fill="#fff" stroke="#15141f" stroke-width="4"/>',
         "open": '<ellipse cx="200" cy="206" rx="20" ry="24" fill="#5a1a24" stroke="#15141f" stroke-width="4"/>',
         "cry": '<path d="M176 212 C190 198 210 198 224 212" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>'}
TEARS = '<path d="M168 166 C164 186 162 196 168 202 C174 196 172 186 168 166 Z M232 166 C228 186 226 196 232 202 C238 196 236 186 232 166 Z" fill="#9fdcff" stroke="#15141f" stroke-width="2"/>'

# her: 25, dark ponytail, mustard top
HER_HAIR_B = '<path d="M112 170 C98 70 150 34 204 34 C262 36 308 70 292 170 L280 230 L120 230 Z" fill="#2a1a12" stroke="#15141f" stroke-width="5"/><path d="M286 110 C340 120 350 200 320 260 C312 220 300 180 282 160 Z" fill="#2a1a12" stroke="#15141f" stroke-width="4"/>'
HER_HAIR_F = '<path d="M122 124 C118 62 166 46 210 48 C254 50 284 74 278 124 C264 92 236 82 204 84 C176 100 146 108 122 124 Z" fill="#2a1a12" stroke="#15141f" stroke-width="4"/>'
def her(mood="determined", mouth="slight", extra=""):
    return face("#d6a07a", "#bd8660", HER_HAIR_B, HER_HAIR_F, eyes("#4a2a18", mood), MOUTH[mouth], extra)
def bust(id_, fc, top):
    return f'''<symbol id="{id_}" viewBox="0 0 400 700" overflow="visible">
    <path d="M60 900 L60 330 C60 270 120 244 168 240 L232 240 C280 244 340 270 340 330 L340 900 Z" fill="{top}" stroke="{INK}" stroke-width="5"/>
    <path d="M168 240 C180 280 220 280 232 240" fill="none" stroke="{INK}" stroke-width="4"/>{fc}</symbol>'''
F1 = lambda mood, mouth, ex="": face("#8a5a3c", "#704630", "", '<path d="M118 130 C100 60 150 26 204 28 C256 30 304 60 284 132 C272 110 250 96 220 92 C190 96 150 100 118 130 Z" fill="#1a1416" stroke="#15141f" stroke-width="4"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="#1a1416"/>' for x, y in [(130, 70), (160, 46), (200, 36), (240, 46), (270, 70)]), eyes("#2a1a10", mood), MOUTH[mouth], ex)
F2 = lambda mood, mouth, ex="": face("#f2cfae", "#dfb48e", '<path d="M110 170 C94 60 150 26 204 26 C262 28 310 62 294 170 C304 230 290 270 264 280 L140 280 C114 270 98 230 110 170 Z" fill="#e8c86a" stroke="#15141f" stroke-width="5"/>', '<path d="M124 130 C120 62 168 44 212 46 C254 48 282 72 276 130 C264 96 238 84 210 86 C186 102 150 110 124 130 Z" fill="#e8c86a" stroke="#15141f" stroke-width="4"/>', eyes("#2a5a8a", mood), MOUTH[mouth], ex)
F3 = lambda mood, mouth, ex="": face("#e0a87c", "#c88e64", "", '<path d="M114 96 C114 40 160 20 200 20 C240 20 286 40 286 96 Z" fill="#2a6a9a" stroke="#15141f" stroke-width="5"/><path d="M110 92 L330 92 L330 108 L110 108 Z" fill="#1f4e72" stroke="#15141f" stroke-width="4"/>', eyes("#3a2a1a", mood), MOUTH[mouth], ex)
syms = (bust("herDet", her("determined", "slight"), "#e8a23a") + bust("herHappy", her("happy", "smile"), "#e8a23a")
        + bust("herSmile", her("happy", "slight"), "#e8a23a") + bust("herSad", her("sad", "slight"), "#e8a23a")
        + bust("f1Happy", F1("happy", "smile"), "#2f8a5a") + bust("f2Happy", F2("happy", "smile"), "#e86a9a") + bust("f3Happy", F3("happy", "smile"), "#7a5ab0")
        + bust("f1Shock", F1("shocked", "open"), "#2f8a5a") + bust("f2Shock", F2("shocked", "open"), "#e86a9a") + bust("f3Shock", F3("shocked", "open"), "#7a5ab0")
        + bust("f1Cry", F1("sad", "cry", TEARS), "#2f8a5a") + bust("f2Cry", F2("sad", "cry", TEARS), "#e86a9a") + bust("f3Cry", F3("sad", "cry", TEARS), "#7a5ab0"))
PHONE = f'''<symbol id="phoneCancel" viewBox="0 0 220 380" overflow="visible">
    <rect x="0" y="0" width="220" height="380" rx="28" fill="#1a1a22" stroke="{INK}" stroke-width="6"/>
    <rect x="12" y="20" width="196" height="340" rx="16" fill="#fbf7ef"/>
    <text x="110" y="80" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="26" fill="#2a3e60">BALI ✈️</text>
    <rect x="24" y="130" width="172" height="110" rx="10" fill="#d22832"/>
    <text x="110" y="178" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="30" fill="#fff">BOOKING</text>
    <text x="110" y="216" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="30" fill="#fff">CANCELLED</text>
    <g fill="#cfd6de"><rect x="30" y="270" width="160" height="12" rx="6"/><rect x="30" y="296" width="120" height="12" rx="6"/></g>
  </symbol>'''
herHead = f'''<symbol id="herHead" viewBox="0 0 400 420" overflow="visible">
    <path d="M88 300 C88 268 128 250 168 248 L232 248 C272 250 312 268 312 300 L330 420 L70 420 Z" fill="#e8a23a" stroke="{INK}" stroke-width="5"/>
    {her("determined", "slight")}
    <g transform="translate(96 168) rotate(-8)"><use href="#phoneCancel" width="74" height="128"/></g>
    <ellipse cx="128" cy="292" rx="22" ry="16" fill="#d6a07a" stroke="{INK}" stroke-width="4"/>
  </symbol>'''
room = f'''
  <symbol id="apartment" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#f6e2c4"/>
    <rect x="600" y="220" width="420" height="520" fill="#bfe6fa" stroke="#c9a24a" stroke-width="12"/>
    <path d="M810 220 L810 740 M600 480 L1020 480" stroke="#c9a24a" stroke-width="8"/>
    <g fill="#e86a9a" opacity="0.7"><circle cx="160" cy="300" r="22"/><circle cx="260" cy="280" r="18"/><circle cx="360" cy="310" r="22"/></g>
    <path d="M120 300 C200 330 300 270 400 310" fill="none" stroke="#c9a24a" stroke-width="4"/>
    <rect x="0" y="1180" width="1080" height="740" fill="#c9a676"/>
    <ellipse cx="540" cy="760" rx="700" ry="700" fill="#fff6dc" opacity="0.4" filter="url(#blur)"/>
  </symbol>
  <symbol id="airport" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#e8eef2"/>
    <rect x="40" y="200" width="1000" height="330" rx="10" fill="#1f2f4a" stroke="{INK}" stroke-width="5"/>
    <g font-family="Oswald" font-weight="700" font-size="40" fill="#ffd640">
      <text x="80" y="270">DEPARTURES</text><text x="80" y="340" fill="#ffffff">BALI   07:40   GATE 12</text>
      <text x="80" y="400" fill="#ffffff">TOKYO  08:15   GATE 3</text><text x="80" y="460" fill="#ffffff">DUBAI  09:00   GATE 9</text></g>
    <rect x="0" y="560" width="1080" height="620" fill="#bfe6fa"/>
    <g fill="#ffffff" opacity="0.8"><path d="M640 700 L860 660 L880 690 L660 730 Z"/></g>
    <rect x="0" y="1180" width="1080" height="740" fill="#cfd6de"/>
    <ellipse cx="540" cy="760" rx="700" ry="700" fill="#ffffff" opacity="0.4" filter="url(#blur)"/>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + PHONE + herHead + room + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
S.joinpath("01-face.svg").write_text(svg('''  <use href="#apartment" width="1080" height="1920"/>
  <circle cx="860" cy="520" r="360" fill="#ffd58a" opacity="0.3" filter="url(#blur)"/>
  <use href="#herHead" x="-430" y="80" width="1940" height="2037"/>
  <ellipse cx="420" cy="760" rx="560" ry="640" fill="url(#lamp)" opacity="0.3"/>'''))
S.joinpath("02-laptop.svg").write_text(svg(f'''  <use href="#apartment" width="1080" height="1920"/>
  <use href="#f1Happy" x="-20" y="560" width="300" height="525"/>
  <use href="#f2Happy" x="210" y="520" width="300" height="525"/>
  <use href="#herHappy" x="440" y="540" width="300" height="525"/>
  <use href="#f3Happy" x="660" y="580" width="280" height="490"/>
  <rect x="0" y="1000" width="1080" height="260" fill="#8a5a34" stroke="{INK}" stroke-width="5"/>
  <!-- laptop with Bali beach + PAID -->
  <path d="M260 1010 L700 1010 L720 1040 L240 1040 Z" fill="#9aa3a8" stroke="{INK}" stroke-width="5"/>
  <rect x="280" y="720" width="400" height="290" rx="14" fill="#2a2a32" stroke="{INK}" stroke-width="6"/>
  <rect x="298" y="738" width="364" height="254" fill="#8fd0f4"/>
  <rect x="298" y="880" width="364" height="112" fill="#f2dca8"/><path d="M298 860 L662 850 L662 880 L298 880 Z" fill="#3aa0c8"/>
  <g transform="translate(560 800)"><rect x="-4" y="0" width="8" height="90" fill="#5a3a24"/><path d="M0 0 C-40 -10 -60 10 -70 20 M0 0 C40 -10 60 10 70 20 M0 0 C-20 -30 -40 -30 -56 -20 M0 0 C20 -30 40 -30 56 -20" stroke="#2f8a3a" stroke-width="12" fill="none" stroke-linecap="round"/></g>
  <rect x="320" y="900" width="200" height="70" rx="10" fill="#2a9a4a" stroke="{INK}" stroke-width="4"/>
  <text x="420" y="948" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="#fff">PAID ✓</text>'''))
def bubble(x, y, w, text, mine, size=46):
    col = "#2f7cf6" if mine else "#e6e7ed"; tc = "#ffffff" if mine else "#14141a"
    return f'<rect x="{x}" y="{y}" width="{w}" height="96" rx="44" fill="{col}"/><text x="{x + 34}" y="{y + 63}" font-family="Inter, sans-serif" font-weight="600" font-size="{size}" fill="{tc}">{text}</text>'
S.joinpath("03-chat.svg").write_text(svg(f'''  <use href="#apartment" width="1080" height="1920"/>
  <rect width="1080" height="1920" fill="#fff6dc" opacity="0.4"/>
  <rect x="70" y="440" width="680" height="760" rx="56" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
  <rect x="96" y="470" width="628" height="700" rx="34" fill="#f4f6fa"/>
  <rect x="96" y="470" width="628" height="96" rx="34" fill="#ffffff"/>
  <text x="410" y="532" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="#14141a">BALI GANG 🌴 (4)</text>
  {bubble(150, 610, 550, "hey can u pay me back?", True, 40)}
  <text x="696" y="738" text-anchor="end" font-family="Inter, sans-serif" font-size="28" fill="#7a7e86">Seen by 3</text>
  {bubble(120, 770, 360, "next week 🙏", False)}
  {bubble(120, 900, 240, "soon!!", False)}
  <text x="410" y="1100" text-anchor="middle" font-family="Inter, sans-serif" font-size="32" fill="#9a9ea6">· · ·  no reply  · · ·</text>
  <!-- calendar -->
  <g transform="translate(770 470) rotate(6) scale(0.7)"><rect width="200" height="220" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="5"/><rect width="200" height="60" rx="12" fill="#d22832"/>
  <g stroke="#cfd6de" stroke-width="3">{"".join(f'<line x1="20" y1="{y}" x2="180" y2="{y}"/>' for y in (110, 150, 190))}</g></g>'''))
NAMES = {580: "PRIYA", 760: "SAM", 940: "JAY"}
def ticket_row(y):
    return (f'<rect x="200" y="{y}" width="520" height="140" rx="18" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
            f'<text x="230" y="{y + 60}" font-family="Oswald" font-weight="700" font-size="40" fill="#2a3e60">✈️ {NAMES[y]}</text>'
            f'<text x="230" y="{y + 110}" font-family="Inter, sans-serif" font-size="30" fill="#7a7e86">Passenger ticket</text>')
S.joinpath("04a-cancel.svg").write_text(svg(f'''  <use href="#apartment" width="1080" height="1920"/>
  <rect width="1080" height="1920" fill="#fff6dc" opacity="0.4"/>
  <rect x="140" y="420" width="640" height="800" rx="56" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
  <rect x="166" y="450" width="588" height="740" rx="34" fill="#f4f6fa"/>
  <text x="460" y="530" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="42" fill="#14141a">MY BOOKINGS · 11:58 PM</text>
  {ticket_row(580)}{ticket_row(760)}{ticket_row(940)}'''))
S.joinpath("04b-airport.svg").write_text(svg(f'''  <use href="#airport" width="1080" height="1920"/>
  <use href="#f1Shock" x="0" y="620" width="320" height="560"/>
  <use href="#f2Shock" x="290" y="600" width="320" height="560"/>
  <use href="#f3Shock" x="580" y="630" width="300" height="525"/>
  {"".join(f'<g transform="translate({x} 980) rotate(-8)"><rect width="70" height="120" rx="10" fill="#1a1a22" stroke="{INK}" stroke-width="4"/><rect x="8" y="12" width="54" height="96" fill="#d22832"/></g>' for x in (150, 440, 720))}'''))
S.joinpath("04c-plane.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#eef2f6"/>
  <ellipse cx="300" cy="760" rx="230" ry="320" fill="#bfe6fa" stroke="#cfd6de" stroke-width="40"/>
  <ellipse cx="300" cy="760" rx="230" ry="320" fill="none" stroke="{INK}" stroke-width="6"/>
  <g fill="#ffffff"><ellipse cx="260" cy="700" rx="90" ry="30"/><ellipse cx="340" cy="820" rx="70" ry="24"/></g>
  <use href="#herSmile" x="440" y="560" width="400" height="700"/>
  <rect x="380" y="1050" width="560" height="300" rx="40" fill="#2a4c7a" stroke="{INK}" stroke-width="6"/>
  <rect x="380" y="1050" width="80" height="300" rx="20" fill="#1f3a5e"/>'''))
S.joinpath("05-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="300" width="440" height="900" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="300" width="440" height="900" rx="30"/></clipPath>
  <rect x="20" y="300" width="440" height="900" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="300" width="440" height="900" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><use href="#herSad" x="40" y="560" width="380" height="665"/>
    <g transform="translate(300 860) rotate(-8)"><rect width="120" height="200" rx="16" fill="#1a1a22" stroke="{INK}" stroke-width="4"/><rect x="10" y="14" width="100" height="172" fill="#f4f6fa"/>
    <rect x="44" y="40" width="58" height="26" rx="13" fill="#2f7cf6"/><rect x="18" y="80" width="58" height="26" rx="13" fill="#e6e7ed"/><rect x="18" y="120" width="40" height="26" rx="13" fill="#e6e7ed"/></g></g>
  <g clip-path="url(#cr)"><use href="#f2Cry" x="500" y="600" width="260" height="455"/><use href="#f1Cry" x="640" y="640" width="260" height="455"/></g>
  <text x="469" y="760" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))

top = [{"text": "JURY #2", "x": 160, "y": 190, "size": 46, "color": [255, 214, 64], "pop": False}]
hook = [{"text": "SHE CANCELED HER", "y": 300, "size": 74, "max_w": 900, "pop": False}, {"text": "FRIENDS' TRIP", "y": 395, "size": 96, "max_w": 900, "color": [255, 214, 64], "pop": False}]
stamp = lambda y, st: {"text": "CANCELLED ✕", "x": 590, "y": y, "size": 40, "color": [220, 40, 50], "start": st}
story = {
 "title": "Jury #2: The Canceled Trip", "voice": "am_michael", "speed": 1.26,
 "music": "noir", "music_volume": 0.55, "ambience": "museum", "ambience_volume": 0.06,
 "chatter": True, "chatter_volume": 0.03,
 "fade": False, "vignette": 60,
 "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
 "lines": [
  {"at": 0.05, "text": "She canceled her friends' trip.", "caption_y": 1240},
  {"at": 1.45, "text": "She paid two thousand dollars for their tickets. Three months later… nobody had paid her back.", "say": "She paid two thousand dollars for their tickets. Three months later... nobody had paid her back.", "caption_y": 1250},
  {"at": 6.45, "text": "So the night before, she canceled their tickets.", "caption_y": 1250},
  {"at": 8.8, "text": "They never paid… but they were her best friends.", "say": "They never paid... but they were her best friends.", "caption_y": 1250},
  {"at": 11.15, "text": "You're the jury. Guilty, or not guilty? Send this to the friend who still owes you money.", "caption_y": 1250}],
 "shots": [
  {"id": "01", "duration": 2.0, "svg": "scenes/01-face.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False, "overlays": top + hook, "sfx": "hit"},
  {"id": "02", "duration": 1.6, "svg": "scenes/02-laptop.svg", "motion": {"z0": 1.0, "z1": 1.07, "c0": [0.45, 0.45], "c1": [0.45, 0.47]}, "punch": False, "fx": ["sway"],
   "overlays": top + [{"text": "She paid $2,000 for all 4", "y": 300, "size": 60, "max_w": 900}], "sfx": "whoosh"},
  {"id": "03", "duration": 2.8, "svg": "scenes/03-chat.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.42, 0.45], "c1": [0.42, 0.47]}, "punch": False,
   "overlays": top + [{"text": "3 months. Nobody paid.", "y": 300, "size": 64, "max_w": 900, "color": [255, 214, 64], "start": 1.4},
                      {"text": "MAR", "x": 840, "y": 512, "size": 34, "color": [255, 255, 255], "pop": False, "end": 0.9},
                      {"text": "APR", "x": 840, "y": 512, "size": 34, "color": [255, 255, 255], "pop": False, "start": 0.9, "end": 1.8},
                      {"text": "MAY", "x": 840, "y": 512, "size": 34, "color": [255, 255, 255], "pop": False, "start": 1.8}],
   "sfx": [{"name": "pop", "at": 0.1}, {"name": "pop", "at": 0.6}, {"name": "pop", "at": 1.1}]},
  {"id": "04a", "duration": 0.9, "svg": "scenes/04a-cancel.svg", "motion": {"z0": 1.0, "z1": 1.04, "c0": [0.44, 0.45], "c1": [0.44, 0.45], "ease": "linear"}, "punch": False,
   "overlays": top + [{"text": "So she canceled their tickets", "y": 300, "size": 56, "max_w": 900}, stamp(650, 0.1), stamp(830, 0.35), stamp(1010, 0.6)],
   "sfx": [{"name": "click", "at": 0.1}, {"name": "click", "at": 0.35}, {"name": "click", "at": 0.6}]},
  {"id": "04b", "duration": 0.75, "svg": "scenes/04b-airport.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "out"}, "punch": False, "overlays": top, "sfx": "whoosh"},
  {"id": "04c", "duration": 0.65, "svg": "scenes/04c-plane.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.48, 0.45], "c1": [0.5, 0.45], "ease": "out"}, "punch": False, "overlays": top, "sfx": "whoosh"},
  {"id": "05", "duration": 2.45, "svg": "scenes/05-split.svg", "motion": {"z0": 1.0, "z1": 1.04, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"text": "THEY NEVER", "x": 240, "y": 390, "size": 60}, {"text": "PAID", "x": 240, "y": 460, "size": 74, "color": [110, 220, 120]},
                {"text": "SHE RUINED", "x": 698, "y": 390, "size": 60}, {"text": "THE TRIP", "x": 698, "y": 460, "size": 70, "color": [255, 90, 90], "start": 0.9}], "sfx": "whoosh"},
  {"id": "06", "duration": 4.8, "image_of": "01", "motion": {"z0": 1.05, "z1": 1.0, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
   "overlays": top + [{"type": "button", "text": "GUILTY", "x": 245, "y": 320, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": 4.5},
                      {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 320, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "start": 0.15, "end": 4.5},
                      {"text": "New case every day ⚖️ Follow", "y": 425, "size": 38, "start": 0.3, "end": 4.5},
                      {"text": "Comment GUILTY or NOT GUILTY 👇", "y": 500, "size": 44, "start": 1.2, "end": 4.5},
                      {"text": "Send this to the friend", "y": 570, "size": 50, "color": [255, 214, 64], "start": 2.2, "end": 4.5},
                      {"text": "who still owes you 😭", "y": 635, "size": 50, "color": [255, 214, 64], "start": 2.2, "end": 4.5}]
              + [dict(h, start=4.5) for h in hook],
   "sfx": [{"name": "hit", "at": 0.0}, {"name": "hit", "at": 0.05}]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
