"""JURY #3 The Bot: scenes + story. All names/usernames are made up."""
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
BROWS = {"neutral": '<path d="M150 126 L190 124 M210 124 L250 126" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "happy": '<path d="M150 120 C162 112 180 112 190 118 M210 118 C220 112 238 112 250 120" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "confused": '<path d="M148 112 C162 102 180 104 190 112 M210 124 L252 120" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "sad": '<path d="M150 118 L190 128 M210 128 L250 118" stroke="{c}" stroke-width="6" stroke-linecap="round"/>',
         "focus": '<path d="M150 128 L190 130 M210 130 L250 128" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'}
def eyes(iris, mood, brow="#2a1a12"):
    if mood == "laugh":
        e = '<path d="M154 152 C162 138 180 138 188 152 M212 152 C220 138 238 138 246 152" fill="none" stroke="#15141f" stroke-width="6" stroke-linecap="round"/>'
        return e + BROWS["happy"].format(c=brow)
    e = (f'<ellipse cx="170" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/><ellipse cx="230" cy="148" rx="16" ry="12" fill="#fff" stroke="#15141f" stroke-width="3"/>'
         f'<circle cx="{168 if mood == "focus" else 172}" cy="{153 if mood in ("focus", "sad") else 150}" r="7" fill="{iris}"/><circle cx="{228 if mood == "focus" else 232}" cy="{153 if mood in ("focus", "sad") else 150}" r="7" fill="{iris}"/>'
         '<circle cx="175" cy="146" r="2.5" fill="#fff"/><circle cx="235" cy="146" r="2.5" fill="#fff"/>')
    return e + BROWS[mood].format(c=brow)
MOUTH = {"laugh": '<path d="M164 190 C180 232 220 232 236 190 Z" fill="#5a1a24" stroke="#15141f" stroke-width="4"/><path d="M170 192 L230 192 L226 202 L174 202 Z" fill="#fff"/>',
         "smile": '<path d="M174 198 C190 214 212 214 226 198" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>',
         "flat": '<path d="M178 206 C188 202 196 208 206 204 C214 201 220 204 224 204" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>',
         "sad": '<path d="M178 212 C190 202 210 202 222 212" fill="none" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>',
         "focus": '<path d="M184 206 L216 206" stroke="#8a3a3a" stroke-width="5" stroke-linecap="round"/>'}

# creator: 24, long dark-brown hair with a pink streak, gold hoops, lilac top
CR_B = '<path d="M108 160 C92 64 148 30 204 30 C264 32 312 66 296 160 C312 240 300 300 286 330 L114 330 C100 300 90 240 108 160 Z" fill="#3a2418" stroke="#15141f" stroke-width="5"/>'
CR_F = ('<path d="M120 132 C112 58 166 40 214 42 C258 44 288 70 282 132 C270 98 240 80 196 82 C172 96 146 110 120 132 Z" fill="#3a2418" stroke="#15141f" stroke-width="4"/>'
        '<path d="M150 70 C140 90 132 110 126 130" stroke="#ff7ab0" stroke-width="10" fill="none" stroke-linecap="round"/>')
HOOPS = '<circle cx="121" cy="182" r="12" fill="none" stroke="#e8b830" stroke-width="5"/><circle cx="279" cy="182" r="12" fill="none" stroke="#e8b830" stroke-width="5"/>'
def creator(mood, mouth): return face("#c98e66", "#b07650", CR_B, CR_F, eyes("#3a2214", mood), MOUTH[mouth], HOOPS)
# grandpa: 81, bald top, white side hair + mustache, reading glasses
GP_F = ('<path d="M122 120 C116 140 118 160 126 170 L138 166 C134 150 134 134 140 118 Z M278 120 C284 140 282 160 274 170 L262 166 C266 150 266 134 260 118 Z" fill="#f2f2f2" stroke="#15141f" stroke-width="3"/>'
        '<path d="M160 86 C176 80 190 80 200 84 M206 84 C220 80 236 82 244 88" fill="none" stroke="#c99a78" stroke-width="3" stroke-linecap="round"/>'
        '<path d="M150 100 C180 92 220 92 250 100" fill="none" stroke="#c99a78" stroke-width="3" stroke-linecap="round"/>')
GP_X = ('<path d="M170 186 C182 178 196 180 200 184 C204 180 218 178 230 186 C222 196 208 194 200 190 C192 194 178 196 170 186 Z" fill="#f2f2f2" stroke="#15141f" stroke-width="3"/>'
        '<g fill="none" stroke="#5a3a24" stroke-width="5"><rect x="146" y="130" width="50" height="38" rx="14"/><rect x="204" y="130" width="50" height="38" rx="14"/><path d="M196 146 L204 146 M146 144 L126 140 M254 144 L274 140"/></g>'
        '<path d="M150 172 C156 178 164 178 170 174 M230 174 C236 178 244 178 250 172" fill="none" stroke="#c99a78" stroke-width="3"/>')
def grandpa(mood, mouth): return face("#e8bc98", "#d0a07c", "", GP_F, eyes("#4a6a8a", mood, "#e0e0e0"), MOUTH[mouth], GP_X)
def bust(id_, fc, top, collar=""):
    return f'''<symbol id="{id_}" viewBox="0 0 400 700" overflow="visible">
    <path d="M60 900 L60 330 C60 270 120 244 168 240 L232 240 C280 244 340 270 340 330 L340 900 Z" fill="{top}" stroke="{INK}" stroke-width="5"/>
    <path d="M168 240 C180 280 220 280 232 240" fill="none" stroke="{INK}" stroke-width="4"/>{collar}{fc}</symbol>'''
CARDI = '<path d="M168 244 L200 330 L232 244 M200 330 L200 900" fill="none" stroke="#15141f" stroke-width="4"/><g fill="#d8c8a0" stroke="#15141f" stroke-width="2"><circle cx="212" cy="380" r="7"/><circle cx="212" cy="440" r="7"/><circle cx="212" cy="500" r="7"/></g>'
syms = (bust("crLaugh", creator("laugh", "laugh"), "#b48ce0") + bust("crConf", creator("confused", "flat"), "#b48ce0")
        + bust("gpSmile", grandpa("happy", "smile"), "#7a8a4a", CARDI) + bust("gpFocus", grandpa("focus", "focus"), "#7a8a4a", CARDI)
        + bust("gpSad", grandpa("sad", "sad"), "#7a8a4a", CARDI))
extra_defs = f'''
  <filter id="bgBlur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="9"/></filter>
  <filter id="avBlur"><feGaussianBlur stdDeviation="5"/></filter>
  <symbol id="blurAvatar" viewBox="0 0 100 100">
    <clipPath id="avClip"><circle cx="50" cy="50" r="48"/></clipPath>
    <g clip-path="url(#avClip)"><rect width="100" height="100" fill="#a8b8a0"/>
      <g filter="url(#avBlur)"><rect x="0" y="0" width="100" height="45" fill="#cfe0f0"/><circle cx="52" cy="44" r="20" fill="#e2b896"/><path d="M14 110 C16 76 34 66 52 66 C70 66 88 76 90 110 Z" fill="#6a5a8a"/><path d="M34 34 C40 22 64 22 70 34" fill="#e8e8e8"/></g></g>
    <circle cx="50" cy="50" r="48" fill="none" stroke="{INK}" stroke-width="3"/>
  </symbol>
  <symbol id="room" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#f7d6e0"/>
    <rect x="0" y="120" width="1080" height="18" fill="#c58cff"/><rect x="0" y="116" width="1080" height="26" fill="#c58cff" opacity="0.35" filter="url(#blur)"/>
    <rect x="640" y="300" width="340" height="420" rx="16" fill="#fff4dc" stroke="#e8b878" stroke-width="10"/>
    <circle cx="810" cy="470" r="90" fill="#ffd36a" opacity="0.8"/>
    <path d="M90 520 L330 520 M90 680 L330 680" stroke="#c99a68" stroke-width="14" stroke-linecap="round"/>
    <g><rect x="110" y="440" width="40" height="80" fill="#7ac0e8"/><rect x="160" y="460" width="34" height="60" fill="#ff9ac0"/><circle cx="250" cy="490" r="30" fill="#8ad08a"/>
       <rect x="120" y="610" width="60" height="70" fill="#ffd36a"/><path d="M240 680 C230 620 260 600 270 640 C290 600 310 630 300 680 Z" fill="#4aa860"/></g>
    <rect x="0" y="1180" width="1080" height="740" fill="#e8b8a8"/>
    <ellipse cx="540" cy="760" rx="700" ry="700" fill="#fff6e8" opacity="0.35" filter="url(#blur)"/>
  </symbol>
  <symbol id="kitchen2" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#fbe3a8"/>
    <rect x="80" y="230" width="380" height="430" rx="10" fill="#cfeefc" stroke="#b07a40" stroke-width="14"/><path d="M270 230 L270 660 M80 445 L460 445" stroke="#b07a40" stroke-width="10"/>
    <path d="M80 230 C140 300 140 460 100 660 L80 660 Z M460 230 C400 300 400 460 440 660 L460 660 Z" fill="#f08a6a" opacity="0.9"/>
    <g fill="#fff8e8" stroke="#e8cfa0" stroke-width="3">{"".join(f'<rect x="{x}" y="{y}" width="90" height="90"/>' for x in range(560, 1080, 90) for y in (700, 790))}</g>
    <rect x="560" y="300" width="460" height="200" rx="10" fill="#c98a50" stroke="{INK}" stroke-width="5"/><path d="M790 300 L790 500" stroke="{INK}" stroke-width="4"/>
    <path d="M620 640 C620 590 700 590 700 640 L710 690 L610 690 Z" fill="#e85a4a" stroke="{INK}" stroke-width="4"/>
    <rect x="0" y="1140" width="1080" height="780" fill="#c98a50"/>
    <ellipse cx="300" cy="500" rx="500" ry="500" fill="#fff6c8" opacity="0.4" filter="url(#blur)"/>
  </symbol>
  <symbol id="cPanel" viewBox="0 0 840 560">
    <rect x="0" y="0" width="840" height="560" rx="40" fill="#ffffff" stroke="#d8dae2" stroke-width="4"/>
    <rect x="380" y="16" width="80" height="8" rx="4" fill="#cfd2da"/>
    <text x="420" y="66" text-anchor="middle" font-family="Inter" font-weight="700" font-size="34" fill="#14141a">Comments</text>
    <path d="M0 88 L840 88" stroke="#eceef3" stroke-width="3"/>
    {"".join(f'''<g transform="translate(0 {96 + k * 154})">
      <use href="#blurAvatar" x="30" y="24" width="96" height="96"/>
      <text x="150" y="58" font-family="Inter" font-weight="700" font-size="32" fill="#22222c">@harold.m1943 <tspan fill="#9a9aa6" font-weight="400">2h</tspan></text>
      <text x="150" y="118" font-family="Inter" font-weight="600" font-size="52" fill="#14141a">very nice video 👍👍</text>
      <text x="770" y="68" text-anchor="middle" font-size="42">❤️</text>
      <text x="770" y="112" text-anchor="middle" font-family="Inter" font-weight="700" font-size="30" fill="#5a5a66">12</text></g>''' for k in range(3))}
  </symbol>
  <symbol id="miniPhone" viewBox="0 0 260 460" overflow="visible">
    <rect width="260" height="460" rx="34" fill="#1a1a22" stroke="{INK}" stroke-width="6"/>
    <rect x="14" y="24" width="232" height="412" rx="20" fill="#ffffff"/>
    {"".join(f'<g transform="translate(26 {70 + k * 120})"><circle cx="26" cy="26" r="24" fill="#a8b8a0"/><rect x="62" y="6" width="120" height="14" rx="7" fill="#9a9aa6"/><text x="62" y="62" font-family="Inter" font-weight="600" font-size="22" fill="#14141a">very nice 👍👍</text></g>' for k in range(3))}
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + extra_defs + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
BLUR_ROOM = '<g filter="url(#bgBlur)"><use href="#room" width="1080" height="1920"/><circle cx="160" cy="820" r="170" fill="none" stroke="#fffbe8" stroke-width="40"/><use href="#crLaugh" x="560" y="640" width="400" height="700"/></g>'
S.joinpath("01-comments.svg").write_text(svg(f'''  {BLUR_ROOM}
  <rect width="1080" height="1920" fill="#fff4e4" opacity="0.25"/>
  <use href="#cPanel" x="60" y="520" width="840" height="560"/>'''))
S.joinpath("02-creator.svg").write_text(svg(f'''  <use href="#room" width="1080" height="1920"/>
  <circle cx="770" cy="560" r="230" fill="#fffbe8" opacity="0.5" filter="url(#blur)"/>
  <circle cx="770" cy="560" r="200" fill="none" stroke="#fffbe8" stroke-width="44"/><circle cx="770" cy="560" r="200" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="770" cy="560" r="222" fill="none" stroke="{INK}" stroke-width="4"/>
  <use href="#crLaugh" x="450" y="560" width="420" height="735"/>
  <path d="M510 980 C460 940 420 900 380 870" stroke="#b48ce0" stroke-width="56" stroke-linecap="round" fill="none"/>
  <path d="M510 980 C460 940 420 900 380 870" stroke="{INK}" stroke-width="5" fill="none" opacity="0.5"/>
  <circle cx="372" cy="862" r="30" fill="#c98e66" stroke="{INK}" stroke-width="4"/><path d="M352 852 L318 836" stroke="#c98e66" stroke-width="16" stroke-linecap="round"/><path d="M352 852 L318 836" stroke="{INK}" stroke-width="3" opacity="0.4"/>
  <path d="M190 1130 L150 1300 M190 1130 L230 1300 M190 1130 L190 1300" stroke="#2a2a32" stroke-width="10"/>
  <use href="#miniPhone" x="60" y="640" width="260" height="460"/>'''))
S.joinpath("03-views.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe08a"/>
  <g opacity="0.5" stroke="#ffb84a" stroke-width="60">{"".join(f'<path d="M470 800 L{470 + 1400 * __import__("math").cos(a / 10)} {800 + 1400 * __import__("math").sin(a / 10)}"/>' for a in range(0, 63, 4))}</g>
  <rect x="190" y="430" width="560" height="860" rx="60" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>
  <rect x="214" y="460" width="512" height="800" rx="40" fill="#f7d6e0"/>
  <svg x="214" y="460" width="512" height="560" viewBox="250 500 600 660" preserveAspectRatio="xMidYMid slice"><use href="#room" width="1080" height="1920"/><use href="#crLaugh" x="330" y="560" width="420" height="735"/></svg>
  <rect x="214" y="900" width="512" height="360" fill="#ffffff"/>
  <text x="470" y="1210" text-anchor="middle" font-family="Inter" font-weight="700" font-size="40" fill="#5a5a66">views</text>'''))
S.joinpath("04a-thread.svg").write_text(svg(f'''  {BLUR_ROOM}
  <rect width="1080" height="1920" fill="#fff4e4" opacity="0.3"/>
  <use href="#cPanel" x="60" y="420" width="840" height="560"/>
  <rect x="62" y="620" width="836" height="358" fill="#ffffff" opacity="0.8"/>'''))
S.joinpath("04b-kitchen.svg").write_text(svg(f'''  <use href="#kitchen2" width="1080" height="1920"/>
  <use href="#gpFocus" x="430" y="470" width="440" height="770"/>
  <rect x="0" y="1100" width="1080" height="120" fill="#a86e3a" stroke="{INK}" stroke-width="5"/>
  <g transform="translate(130 470) rotate(-6) scale(0.9)">
    <rect width="380" height="640" rx="44" fill="#1a1a22" stroke="{INK}" stroke-width="7"/><rect x="18" y="34" width="344" height="572" rx="26" fill="#ffffff"/>
    <text x="190" y="96" text-anchor="middle" font-family="Inter" font-weight="700" font-size="30" fill="#14141a">Add a comment</text>
    <rect x="40" y="130" width="300" height="170" rx="20" fill="#f1f2f6" stroke="#cfd2da" stroke-width="3"/>
    <text x="60" y="200" font-family="Inter" font-weight="600" font-size="38" fill="#14141a">very nice</text><text x="60" y="254" font-family="Inter" font-weight="600" font-size="38" fill="#14141a">video 👍👍</text>
    <rect x="70" y="360" width="240" height="110" rx="55" fill="#2f7cf6" stroke="{INK}" stroke-width="4"/>
    <text x="190" y="432" text-anchor="middle" font-family="Inter" font-weight="700" font-size="50" fill="#ffffff">POST</text>
  </g>
  <path d="M700 870 C640 866 580 862 520 860" stroke="#7a8a4a" stroke-width="60" stroke-linecap="round" fill="none"/>
  <circle cx="508" cy="856" r="32" fill="#e8bc98" stroke="{INK}" stroke-width="4"/><path d="M488 840 L456 818" stroke="#e8bc98" stroke-width="20" stroke-linecap="round"/><path d="M488 840 L456 818" stroke="{INK}" stroke-width="3" opacity="0.4"/>'''))
S.joinpath("05-deleted.svg").write_text(svg(f'''  <use href="#kitchen2" width="1080" height="1920"/>
  <use href="#gpSad" x="290" y="420" width="420" height="735"/>
  <rect x="0" y="1100" width="1080" height="120" fill="#a86e3a" stroke="{INK}" stroke-width="5"/>
  <g transform="translate(250 760)"><rect width="440" height="400" rx="40" fill="#1a1a22" stroke="{INK}" stroke-width="7"/><rect x="18" y="22" width="404" height="356" rx="24" fill="#f4f5f8"/>
    <circle cx="220" cy="140" r="70" fill="#d8dae2"/><circle cx="220" cy="120" r="26" fill="#ffffff"/><path d="M176 186 C180 158 260 158 264 186" fill="#ffffff"/>
    <text x="220" y="290" text-anchor="middle" font-family="Inter" font-weight="700" font-size="44" fill="#14141a">Account deleted</text>
    <text x="220" y="340" text-anchor="middle" font-family="Inter" font-weight="400" font-size="30" fill="#7a7a86">@harold.m1943</text></g>'''))
S.joinpath("06-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#f4ecdc"/>
  <clipPath id="cl"><rect x="20" y="300" width="440" height="900" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="300" width="440" height="900" rx="30"/></clipPath>
  <rect x="20" y="300" width="440" height="900" rx="30" fill="#b8e4b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="300" width="440" height="900" rx="30" fill="#f6b4b4" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><circle cx="110" cy="620" r="120" fill="none" stroke="#fffbe8" stroke-width="30" opacity="0.9"/>
    <use href="#crConf" x="50" y="560" width="380" height="665"/>
    <g transform="translate(290 850) rotate(-8)"><use href="#miniPhone" width="140" height="248"/></g></g>
  <g clip-path="url(#cr)"><rect x="478" y="300" width="440" height="900" fill="#fbe3a8" opacity="0.2"/>
    <use href="#gpSad" x="520" y="600" width="360" height="630"/>
    <rect x="478" y="1040" width="440" height="160" fill="#a86e3a" stroke="{INK}" stroke-width="5"/>
    <path d="M820 1000 L860 1000 L856 1046 L824 1046 Z" fill="#ffffff" stroke="{INK}" stroke-width="4"/></g>
  <text x="469" y="760" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="350" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #3: YOUR VERDICT ⚖️</text>
  <text x="540" y="430" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="44" fill="#e6d8c4">She mocked a "bot". He was an 81-year-old grandpa.</text>
  <svg x="390" y="470" width="300" height="300" viewBox="0 0 400 420"><use href="#gpSad" width="400" height="700"/></svg>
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
hook = [{"text": "EVERYONE THOUGHT", "y": 300, "size": 74, "max_w": 900, "pop": False},
        {"text": "HE WAS A BOT", "y": 400, "size": 100, "max_w": 900, "color": Y, "pop": False}]
views = ["1.2K", "48K", "760K", "2.3M"]
emo = [(150, 0.15), (820, 0.3), (260, 0.55), (700, 0.7), (420, 0.95), (880, 1.1), (180, 1.25)]
GS = {"type": "card", "user": "@sam.m_22", "initial": "S", "avatar": [90, 130, 210], "bg": [255, 247, 214], "border": [240, 200, 90], "w": 840, "x": 480, "size": 46, "slide_dx": 900}
story = {
 "title": "Jury #3: The Bot", "voice": "am_michael", "speed": 1.28,
 "music_sections": [{"track": "playful", "from": 0, "to": 6.6, "fade_out": 0.08}, {"track": "piano", "from": 7.2, "to": 17.0, "fade_in": 0.6, "gain": 0.9}],
 "music_volume": 0.5, "fade": False, "vignette": 50,
 "layout": {"cx": 470, "max_w": 880, "cap_chars": 14},
 "lines": [
  {"at": 0.05, "text": "Everyone thought he was a bot.", "caption_y": 1250},
  {"at": 1.45, "text": "Same comment, three times, every video.", "caption_y": 1250},
  {"at": 3.66, "text": "So she made fun of him, and it got five million views.", "caption_y": 1250},
  {"at": 6.7, "text": "Then his grandson replied. He was eighty-one. He thought his comments didn't send.", "speed": 1.24, "caption_y": 1250},
  {"at": 10.95, "text": "He deleted his account.", "speed": 1.18, "caption_y": 1250},
  {"at": 12.3, "text": "You're the jury. Guilty, or not guilty? Send this to the friend who comments three times.", "speed": 1.32, "caption_y": 1250}],
 "shots": [
  {"id": "01", "duration": 2.0, "svg": "scenes/01-comments.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.444, 0.42], "c1": [0.444, 0.42], "ease": "linear"}, "punch": False,
   "overlays": top + hook, "sfx": [{"name": "pop", "at": 0.05}, {"name": "pop", "at": 0.3}, {"name": "pop", "at": 0.55}]},
  {"id": "02", "duration": 2.9, "svg": "scenes/02-creator.svg", "motion": {"z0": 1.0, "z1": 1.07, "c0": [0.45, 0.45], "c1": [0.43, 0.46]}, "punch": False, "fx": ["sway"],
   "overlays": top + [{"text": "So she made fun of him", "y": 300, "size": 64, "max_w": 900, "start": 0.2}], "sfx": [{"name": "swoosh", "at": 0}, {"name": "pop", "at": 0.6}]},
  {"id": "03", "duration": 1.7, "svg": "scenes/03-views.svg", "motion": {"z0": 1.0, "z1": 1.08, "c0": [0.44, 0.45], "c1": [0.44, 0.45], "ease": "out"}, "punch": False,
   "overlays": top + [{"text": "5 million views", "y": 300, "size": 76, "color": Y, "start": 0.9}]
     + [{"text": "👁 " + v, "y": 1080, "size": 100, "color": [30, 30, 40], "stroke": 0, "pop": False, "start": k * 0.22, "end": (k + 1) * 0.22} for k, v in enumerate(views)]
     + [{"text": "👁 5M", "y": 1080, "size": 120, "color": Y, "start": 0.88}]
     + [{"text": "😂", "x": x, "y": 1150, "size": 90, "vy": -420, "start": st, "end": st + 1.3} for x, st in emo],
   "sfx": [{"name": "swoosh", "at": 0}] + [{"name": "tick1", "at": k * 0.22} for k in range(4)] + [{"name": "ding", "at": 0.88}, {"name": "pop", "at": 0.3}, {"name": "pop", "at": 0.7}, {"name": "pop", "at": 1.1}]},
  {"id": "04a", "duration": 2.0, "svg": "scenes/04a-thread.svg", "motion": {"z0": 1.0, "z1": 1.03, "c0": [0.444, 0.45], "c1": [0.444, 0.45], "ease": "linear"}, "punch": False,
   "overlays": top + [dict(GS, lines=["@harold.m1943 is my grandpa.", "He's 81."], y=850, start=0.15),
                      dict(GS, lines=["He thought his comments", "didn't send. 💔"], y=1075, start=0.85),
                      {"text": "It was his grandpa", "y": 300, "size": 72, "color": Y, "start": 0.4}],
   "sfx": [{"name": "pop", "at": 0.15}, {"name": "pop", "at": 0.85}]},
  {"id": "04b", "duration": 2.3, "svg": "scenes/04b-kitchen.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.45, 0.45], "c1": [0.42, 0.46]}, "punch": False,
   "overlays": top + [{"text": "It was his grandpa", "y": 300, "size": 72, "color": Y, "pop": False}]
     + [{"type": "circle", "x": 340, "y": 823, "rx": 136, "ry": 70, "width": 12, "color": [255, 60, 90], "start": st, "draw": 0.22, "end": st + 0.45} for st in (0.5, 1.05, 1.6)]
     + [{"text": f"×{k + 1}", "x": 600, "y": 740, "size": 80, "color": [255, 90, 110], "start": st, "end": st + 0.55} for k, st in enumerate((0.5, 1.05, 1.6))],
   "sfx": [{"name": "click", "at": st} for st in (0.5, 1.05, 1.6)]},
  {"id": "05", "duration": 1.0, "svg": "scenes/05-deleted.svg", "motion": {"z0": 1.0, "z1": 1.05, "c0": [0.45, 0.48], "c1": [0.45, 0.5], "ease": "out"}, "punch": False,
   "overlays": top + [{"text": "He deleted his account", "y": 300, "size": 64, "max_w": 900}], "sfx": "swoosh"},
  {"id": "06", "duration": 1.6, "svg": "scenes/06-split.svg", "motion": {"z0": 1.0, "z1": 1.04, "c0": [0.45, 0.45], "c1": [0.45, 0.45], "ease": "linear"}, "punch": False,
   "overlays": [{"text": "IT LOOKED", "x": 240, "y": 390, "size": 60}, {"text": "LIKE A BOT", "x": 240, "y": 460, "size": 62, "color": [110, 220, 120]},
                {"text": "SHE", "x": 698, "y": 370, "size": 54, "start": 0.15}, {"text": "HUMILIATED", "x": 698, "y": 432, "size": 52, "max_w": 460, "start": 0.15}, {"text": "HIM", "x": 698, "y": 500, "size": 70, "color": [255, 90, 90], "start": 0.15}],
   "sfx": [{"name": "whoosh", "at": 0}, {"name": "hit", "at": 0.4}, {"name": "hit", "at": 0.45}]},
  {"id": "07", "duration": 3.5, "image_of": "01", "motion": {"z0": 1.05, "z1": 1.0, "c0": [0.444, 0.42], "c1": [0.444, 0.42], "ease": "linear"}, "punch": False,
   "overlays": [{"type": "dim", "alpha": 120, "end": 3.2}] + top
     + [{"type": "button", "text": "GUILTY", "x": 245, "y": 320, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": 3.2},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 320, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "start": 0.15, "end": 3.2},
        {"text": "New case every day ⚖️ Follow", "y": 425, "size": 38, "start": 0.3, "end": 3.2},
        {"text": "Comment GUILTY or NOT GUILTY 👇", "y": 500, "size": 44, "start": 0.6, "end": 3.2},
        {"text": "Send this to the friend", "y": 575, "size": 50, "color": Y, "start": 1.3, "end": 3.2},
        {"text": "who comments 3 times 😭", "y": 640, "size": 50, "color": Y, "start": 1.3, "end": 3.2}]
     + [dict(h, start=3.2) for h in hook],
   "sfx": [{"name": "pop", "at": 0.0}, {"name": "pop", "at": 0.15}]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
