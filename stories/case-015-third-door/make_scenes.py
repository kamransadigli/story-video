"""Case #015 The Third Door (Monty Hall): scenes + two story files."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASE = "015"
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]

def chief_face(expr):
    brows = {"stern": '<path d="M144 116 L192 126 M208 126 L256 116" stroke="#bdbdbd" stroke-width="12" stroke-linecap="round"/>',
             "smirk": '<path d="M144 122 L192 126 M208 126 L256 122" stroke="#bdbdbd" stroke-width="12" stroke-linecap="round"/>',
             "brow":  '<path d="M144 120 L192 126 M208 116 C226 100 244 98 258 104" fill="none" stroke="#bdbdbd" stroke-width="12" stroke-linecap="round"/>'}[expr]
    mouth = {"stern": '<path d="M178 214 L222 214" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>',
             "smirk": '<path d="M178 214 C196 218 214 212 228 200" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>',
             "brow":  '<path d="M178 214 C196 218 214 212 228 204" fill="none" stroke="#15141f" stroke-width="5" stroke-linecap="round"/>'}[expr]
    return f'''
    <rect x="178" y="200" width="44" height="50" fill="#c88e64"/>
    <ellipse cx="200" cy="140" rx="82" ry="96" fill="#e0a87c" stroke="{INK}" stroke-width="5"/>
    <ellipse cx="119" cy="150" rx="13" ry="22" fill="#e0a87c" stroke="{INK}" stroke-width="4"/><ellipse cx="281" cy="150" rx="13" ry="22" fill="#e0a87c" stroke="{INK}" stroke-width="4"/>
    <path d="M122 120 C118 100 120 84 128 78 L130 120 Z M278 120 C282 100 280 84 272 78 L270 120 Z" fill="#cfcfcf" stroke="{INK}" stroke-width="3"/>
    <ellipse cx="170" cy="146" rx="15" ry="10" fill="#fff" stroke="{INK}" stroke-width="3"/><ellipse cx="230" cy="146" rx="15" ry="10" fill="#fff" stroke="{INK}" stroke-width="3"/>
    <circle cx="170" cy="147" r="6" fill="#2a1a10"/><circle cx="230" cy="147" r="6" fill="#2a1a10"/>
    {brows}
    <path d="M200 148 C194 172 193 182 202 185" fill="none" stroke="#c88e64" stroke-width="4" stroke-linecap="round"/>
    <path d="M150 200 C170 184 196 190 200 196 C204 190 230 184 250 200 C240 214 216 206 200 204 C184 206 160 214 150 200 Z" fill="#d8d8d8" stroke="{INK}" stroke-width="4"/>
    {mouth}
    <g stroke="#c0906a" stroke-width="3" fill="none" opacity="0.8"><path d="M140 168 l14 4 M246 172 l14 -4 M176 232 C190 238 210 238 224 232"/></g>
    <!-- police cap -->
    <path d="M114 80 C114 26 160 6 200 6 C240 6 286 26 286 80 Z" fill="#1f2f4a" stroke="{INK}" stroke-width="5"/>
    <rect x="108" y="70" width="184" height="26" rx="6" fill="#14203a" stroke="{INK}" stroke-width="4"/>
    <path d="M110 92 C150 112 250 112 290 92 L282 104 C246 124 154 124 118 104 Z" fill="#0e1628" stroke="{INK}" stroke-width="4"/>
    <circle cx="200" cy="44" r="16" fill="#e3b04b" stroke="{INK}" stroke-width="3"/><path d="M200 34 L204 42 L212 42 L206 48 L208 56 L200 51 L192 56 L194 48 L188 42 L196 42 Z" fill="#fff6c8"/>'''
def chief_bust(id_, expr):
    return f'''
  <symbol id="{id_}" viewBox="0 0 400 700" overflow="visible">
    <path d="M40 1600 L40 760 C40 360 110 262 168 248 L232 248 C290 262 360 360 360 760 L360 1600 Z" fill="#2a3e60" stroke="{INK}" stroke-width="5"/>
    <path d="M168 248 L200 320 L232 248 Z" fill="#cfe0ee" stroke="{INK}" stroke-width="4"/>
    <path d="M192 262 L208 262 L212 330 L200 344 L188 330 Z" fill="#14203a"/>
    <g fill="#e3b04b"><circle cx="200" cy="400" r="9"/><circle cx="200" cy="480" r="9"/><circle cx="200" cy="560" r="9"/></g>
    <path d="M90 300 L150 280 L150 300 L90 320 Z M310 300 L250 280 L250 300 L310 320 Z" fill="#e3b04b" stroke="{INK}" stroke-width="3"/>
    <path d="M110 400 L150 400 L150 440 L130 452 L110 440 Z" fill="#e3b04b" stroke="{INK}" stroke-width="3"/>
    {chief_face(expr)}
  </symbol>'''
chiefs = chief_bust("chiefStern", "stern") + chief_bust("chiefSmirk", "smirk") + chief_bust("chiefBrow", "brow")
headChief = f'''
  <symbol id="headChief" viewBox="0 0 400 420" overflow="visible">
    <path d="M88 300 C88 268 128 250 168 248 L232 248 C272 250 312 268 312 300 L330 420 L70 420 Z" fill="#2a3e60" stroke="{INK}" stroke-width="5"/>
    <path d="M168 248 L200 320 L232 248 Z" fill="#cfe0ee" stroke="{INK}" stroke-width="4"/>
    {chief_face("stern")}
  </symbol>'''

def door(x, num, open_=False):
    w, y, h = 260, 640, 520
    if not open_:
        return f'''<g><rect x="{x - 14}" y="{y - 14}" width="{w + 28}" height="{h + 14}" fill="#7a5a3a" stroke="{INK}" stroke-width="5"/>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#a8743e" stroke="{INK}" stroke-width="5"/>
      <rect x="{x + 26}" y="{y + 30}" width="{w - 52}" height="170" rx="6" fill="none" stroke="#7a4a24" stroke-width="5"/>
      <rect x="{x + 26}" y="{y + 240}" width="{w - 52}" height="250" rx="6" fill="none" stroke="#7a4a24" stroke-width="5"/>
      <circle cx="{x + w - 34}" cy="{y + 280}" r="14" fill="#e3b04b" stroke="{INK}" stroke-width="3"/>
      <rect x="{x + 70}" y="{y - 150}" width="{w - 140}" height="120" rx="14" fill="#f4f1ea" stroke="{INK}" stroke-width="5"/>
      <text x="{x + w/2}" y="{y - 56}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="{INK}">{num}</text></g>'''
    return f'''<g><rect x="{x - 14}" y="{y - 14}" width="{w + 28}" height="{h + 14}" fill="#7a5a3a" stroke="{INK}" stroke-width="5"/>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f6eedc"/>
      <path d="M{x} {y + h} L{x + w} {y + h} L{x + w} {y + h - 120} L{x} {y + h - 120} Z" fill="#d8c8a8"/>
      <rect x="{x + 40}" y="{y + 60}" width="110" height="90" fill="#bfe6fa" stroke="{INK}" stroke-width="4"/>
      <!-- empty chair -->
      <g transform="translate({x + 90} {y + 300})">
        <rect x="0" y="0" width="16" height="150" fill="#5a3a24" stroke="{INK}" stroke-width="3"/>
        <rect x="0" y="0" width="90" height="80" rx="6" fill="#8a5a34" stroke="{INK}" stroke-width="4"/>
        <rect x="0" y="80" width="120" height="20" fill="#8a5a34" stroke="{INK}" stroke-width="4"/>
        <rect x="104" y="100" width="12" height="100" fill="#5a3a24"/><rect x="4" y="100" width="12" height="100" fill="#5a3a24"/>
      </g>
      <ellipse cx="{x + w/2}" cy="{y + 200}" rx="120" ry="160" fill="#fff6dc" opacity="0.5" filter="url(#blur)"/>
      <path d="M{x + w} {y} L{x + w + 18} {y - 10} L{x + w + 18} {y + h + 10} L{x + w} {y + h} Z" fill="#a8743e" stroke="{INK}" stroke-width="4"/>
      <rect x="{x + 70}" y="{y - 150}" width="{w - 140}" height="120" rx="14" fill="#f4f1ea" stroke="{INK}" stroke-width="5"/>
      <text x="{x + w/2}" y="{y - 56}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="{INK}">{num}</text></g>'''

corridor = f'''
  <symbol id="corridor" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#ecdcb8"/>
    <rect x="0" y="0" width="1080" height="110" fill="#c9b48a"/>
    <g fill="#ffffff" filter="url(#glow)"><rect x="140" y="80" width="260" height="20" rx="10"/><rect x="620" y="80" width="260" height="20" rx="10"/></g>
    <rect x="0" y="1070" width="1080" height="850" fill="#8a6a4a"/>
    <g stroke="#6a4a2a" stroke-width="4">{"".join(f'<line x1="{x}" y1="1070" x2="{x - 160}" y2="1920"/>' for x in range(80, 1300, 180))}</g>
    <rect x="0" y="1050" width="1080" height="26" fill="#5a3a24"/>
    <ellipse cx="460" cy="760" rx="640" ry="560" fill="#fff6dc" opacity="0.45" filter="url(#blur)"/>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + chiefs + headChief + corridor + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
DX = [40, 330, 620]
def doors(open3=False): return door(DX[0], 1) + door(DX[1], 2) + door(DX[2], 3, open_=open3)
S = HERE / "scenes"
S.joinpath("01-face.svg").write_text(svg('''  <use href="#corridor" width="1080" height="1920"/>
  <use href="#headChief" x="-430" y="80" width="1940" height="2037"/>
  <ellipse cx="420" cy="760" rx="560" ry="640" fill="url(#lamp)" opacity="0.3"/>'''))
S.joinpath("02-doors.svg").write_text(svg(f'''  <use href="#corridor" width="1080" height="1920"/>
  {doors()}'''))
S.joinpath("03-pick.svg").write_text(svg(f'''  <use href="#corridor" width="1080" height="1920"/>
  {doors()}
  <rect x="0" y="0" width="1080" height="1920" fill="#2a1e14" opacity="0.18"/>
  <path d="M50 1160 L320 1160 L250 470 L120 470 Z" fill="#fff6c4" opacity="0.38"/>
  <g transform="translate(170 450) rotate(180)"><path d="M0 -60 L50 0 L20 0 L20 70 L-20 70 L-20 0 L-50 0 Z" fill="#ffd640" stroke="{INK}" stroke-width="6"/></g>'''))
S.joinpath("04-open.svg").write_text(svg(f'''  <use href="#corridor" width="1080" height="1920"/>
  {doors(open3=True)}
  <use href="#chiefSmirk" x="-70" y="960" width="400" height="700"/>'''))
S.joinpath("05-switch.svg").write_text(svg(f'''  <use href="#corridor" width="1080" height="1920"/>
  {doors(open3=True)}
  <use href="#chiefBrow" x="20" y="800" width="460" height="805"/>
  <path d="M360 1180 C440 1100 520 980 570 930" fill="none" stroke="{INK}" stroke-width="62" stroke-linecap="round"/>
  <path d="M360 1180 C440 1100 520 980 570 930" fill="none" stroke="#2a3e60" stroke-width="50" stroke-linecap="round"/>
  <circle cx="556" cy="920" r="30" fill="#e0a87c" stroke="{INK}" stroke-width="5"/>'''))
def card(y, letter, text, col):
    return f'''<g><rect x="60" y="{y}" width="800" height="190" rx="30" fill="#fbf7ef" stroke="{INK}" stroke-width="6"/>
      <circle cx="150" cy="{y + 95}" r="62" fill="{col}" stroke="{INK}" stroke-width="5"/>
      <text x="150" y="{y + 122}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="{INK}">{letter}</text>
      {text}</g>'''
def t1(y, s, size=64): return f'<text x="250" y="{y}" font-family="Oswald" font-weight="700" font-size="{size}" fill="{INK}">{s}</text>'
S.joinpath("06-options.svg").write_text(svg(f'''  <use href="#corridor" width="1080" height="1920"/>
  <rect width="1080" height="1920" fill="#f6eedc" opacity="0.6"/>
  {card(420, "A", t1(535, "Stay with Door 1"), "#ffd640")}
  {card(640, "B", t1(755, "Switch to Door 2"), "#ffd640")}
  {card(860, "C", t1(945, "Doesn't matter,", 58) + t1(1015, "it's 50/50", 58), "#ffd640")}'''))

def story(ending_line, ending_text):
    top = [{"text": f"CASE #{CASE}", "x": 175, "y": 190, "size": 46, "color": [255, 214, 64], "pop": False}]
    hook = {"text": "MOST PEOPLE GET THIS WRONG", "y": 345, "size": 84, "pop": False}
    return {
     "title": f"Case #{CASE}: The Third Door", "voice": "am_michael", "speed": 1.26,
     "music": "noir", "music_volume": 0.6, "ambience": "museum", "ambience_volume": 0.1,
     "fade": False, "vignette": 60,
     "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
     "lines": [
      {"at": 0.05, "text": "Most people get this wrong.", "caption_y": 1240},
      {"at": 1.55, "text": "The thief is behind one of three doors. You pick door one.", "caption_y": 1250},
      {"at": 4.8, "text": "The chief knows where the thief is. He always opens an empty door. Door three: empty.", "caption_y": 1250},
      {"at": 9.65, "text": f"Should you switch? A, stay. B, switch. C, it doesn't matter. {ending_line}", "caption_y": 1250}],
     "shots": [
      {"id": "01", "duration": 2.0, "svg": "scenes/01-face.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
       "overlays": top + [hook], "sfx": "hit"},
      {"id": "02", "duration": 2.0, "svg": "scenes/02-doors.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.44, 0.45], "c1": [0.44, 0.45], "ease": "linear"}, "punch": False,
       "overlays": top + [{"text": "The thief is behind", "y": 300, "size": 66}, {"text": "ONE door", "y": 390, "size": 80, "color": [255, 214, 64]}], "sfx": "whoosh"},
      {"id": "03", "duration": 2.0, "svg": "scenes/03-pick.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.44, 0.45], "c1": [0.4, 0.45]}, "punch": False,
       "overlays": top + [{"text": "You pick Door 1", "y": 310, "size": 80, "color": [255, 214, 64]}], "sfx": "hit"},
      {"id": "04", "duration": 3.0, "svg": "scenes/04-open.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.46, 0.45], "c1": [0.5, 0.45]}, "punch": False,
       "overlays": top + [{"text": "The chief knows.", "y": 290, "size": 58},
                          {"text": "He ALWAYS opens", "y": 360, "size": 62, "color": [255, 214, 64]},
                          {"text": "an empty door.", "y": 430, "size": 62, "color": [255, 214, 64]}],
       "sfx": [{"name": "creak", "at": 0.6}]},
      {"id": "05", "duration": 2.0, "svg": "scenes/05-switch.svg", "motion": {"z0": 1.0, "z1": 1.06, "c0": [0.45, 0.45], "c1": [0.47, 0.45]}, "punch": False,
       "overlays": top + [{"text": "Switch to Door 2?", "y": 330, "size": 84, "color": [255, 214, 64]}], "sfx": "whoosh"},
      {"id": "06", "duration": 2.0, "svg": "scenes/06-options.svg", "motion": {"z0": 1.0, "z1": 1.03, "c0": [0.44, 0.38], "c1": [0.44, 0.38], "ease": "linear"}, "punch": False,
       "overlays": top + [{"text": "A, B or C? 👇", "y": 300, "size": 76}], "sfx": "hit"},
      {"id": "07", "duration": 3.0, "image_of": "01", "motion": {"z0": 1.05, "z1": 1.0, "c0": [0.454, 0.42], "c1": [0.454, 0.42], "ease": "linear"}, "punch": False,
       "overlays": top + [{"text": "Send this to the smartest", "y": 290, "size": 54, "end": 2.7},
                          {"text": "person you know 😈", "y": 365, "size": 58, "color": [255, 214, 64], "end": 2.7},
                          {"text": ending_text[0], "y": 470, "size": 58, "start": 0.4, "end": 2.7},
                          {"text": ending_text[1], "y": 545, "size": 58, "start": 0.4, "end": 2.7},
                          dict(hook, start=2.7)], "sfx": "whoosh"}]}
(HERE / "story.json").write_text(json.dumps(story("Comment A, B or C. Answer in my Story tomorrow.", ["✅ Answer in my Story", "tomorrow"]), indent=2, ensure_ascii=False))
(HERE / "story-youtube.json").write_text(json.dumps(story("Comment A, B or C. Answer in the comments tomorrow.", ["✅ Answer in the", "comments tomorrow"]), indent=2, ensure_ascii=False))
print("ok")
