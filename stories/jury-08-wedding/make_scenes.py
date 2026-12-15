"""JURY #8 The $50 Wedding Gift: scenes + story. Made-up characters only."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#15141f"
base = (HERE.parent / "ice-doesnt-lie/scenes/_defs.svg").read_text().rstrip()[:-len("</defs>")]
# same face/eye/mouth/bust helpers as Jury #4 (The $0 Tip)
src = (HERE.parent / "jury-04-tip/make_scenes.py").read_text()
exec(src[src.index("def face("):src.index("# her: 25")])
exec(src[src.index("def bust("):src.index("JACKET =")])

# bride: late 20s, auburn updo, veil, white dress, annoyed, eyes down on her phone
BR_B = ('<path d="M96 120 C60 300 40 520 30 700 L370 700 C360 520 340 300 304 120 Z" fill="#ffffff" opacity="0.55" stroke="#d8d8e8" stroke-width="4"/>'
        '<circle cx="200" cy="40" r="48" fill="#b0502a" stroke="#15141f" stroke-width="5"/>')
BR_F = ('<path d="M120 136 C112 60 166 42 206 44 C252 46 292 72 282 136 C276 100 250 78 206 76 C166 78 134 98 120 136 Z" fill="#c0602e" stroke="#15141f" stroke-width="4"/>'
        '<g fill="#ffffff" stroke="#15141f" stroke-width="3"><circle cx="160" cy="40" r="10"/><circle cx="182" cy="26" r="10"/><circle cx="206" cy="22" r="10"/><circle cx="230" cy="28" r="10"/><circle cx="250" cy="42" r="10"/></g>')
PEARLS = '<circle cx="121" cy="178" r="7" fill="#ffffff" stroke="#15141f" stroke-width="2"/><circle cx="279" cy="178" r="7" fill="#ffffff" stroke="#15141f" stroke-width="2"/>'
def bride(): return face("#f4cdb0", "#e0ac8c", BR_B, BR_F, eyes("#3a6a4a", "annoyed", "#8a3a1a", (0, 6)), MOUTH["pursed"], PEARLS)
DRESS = ('<path d="M60 900 L60 360 C60 320 90 300 130 296 C160 330 240 330 270 296 C310 300 340 320 340 360 L340 900 Z" fill="#ffffff" stroke="#15141f" stroke-width="5"/>'
         '<g fill="none" stroke="#e0dce8" stroke-width="4">' + "".join(f'<path d="M{x} 380 C{x + 10} 400 {x + 20} 380 {x + 30} 400"/>' for x in range(90, 300, 40)) + '</g>')
# guest: late 20s, short black hair, navy suit, smug
G_F = '<path d="M124 118 C118 62 166 44 204 44 C246 44 286 64 278 120 C266 96 242 86 204 86 C170 86 140 96 124 118 Z" fill="#1a1414" stroke="#15141f" stroke-width="4"/>'
def guest(): return face("#7a4a2e", "#5e3820", "", G_F, eyes("#2a1a10", "confident", "#1a1010"), MOUTH["smirk"])
SUIT = ('<path d="M150 250 L200 360 L250 250 L300 262 L330 330 L330 900 L70 900 L70 330 L100 262 Z" fill="#2a3a6a" stroke="#15141f" stroke-width="5"/>'
        '<path d="M168 246 L200 360 L232 246 Z" fill="#ffffff" stroke="#15141f" stroke-width="3"/><path d="M192 262 L208 262 L214 350 L200 372 L186 350 Z" fill="#e85a8a" stroke="#15141f" stroke-width="3"/>')
syms = bust("brideB", bride(), "#ffffff", "", "") + bust("guestB", guest(), "#2a3a6a", SUIT)
syms = syms.replace('<path d="M60 900 L60 330 C60 270 120 244 168 240 L232 240 C280 244 340 270 340 330 L340 900 Z" fill="#ffffff"', DRESS + '<path d="M0 0" fill="#ffffff"', 1)

def bubble(lines, x, y, w, size, sent=True):
    h = len(lines) * size * 1.15 + 40
    fill, col = ("#2f86ff", "#ffffff") if sent else ("#e9e9ef", "#14141a")
    t = "".join(f'<text x="{x + 30}" y="{y + 30 + size * 0.9 + i * size * 1.15:.0f}" font-family="Inter" font-weight="700" font-size="{size}" fill="{col}">{l}</text>' for i, l in enumerate(lines))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="40" fill="{fill}"/>{t}'
def phone(x, y, w, h, inner):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="56" fill="#1a1a22" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="{x + 20}" y="{y + 26}" width="{w - 40}" height="{h - 52}" rx="38" fill="#ffffff"/>'
            f'<rect x="{x + w / 2 - 60}" y="{y + 36}" width="120" height="26" rx="13" fill="#1a1a22"/>{inner}')
BILL50 = lambda: (f'<rect width="320" height="150" rx="10" fill="#9ad49a" stroke="{INK}" stroke-width="5"/><rect x="14" y="14" width="292" height="122" rx="8" fill="none" stroke="#3a7a3a" stroke-width="4"/>'
                  f'<circle cx="160" cy="75" r="44" fill="#bfe6bf" stroke="#3a7a3a" stroke-width="4"/>'
                  f'<text x="160" y="104" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#1f5a2a">50</text>'
                  f'<text x="44" y="60" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="#1f5a2a">$50</text>'
                  f'<text x="276" y="128" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="#1f5a2a">$50</text>')
extra = f'''
  <symbol id="venue" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#fff0e6"/>
    <path d="M140 1200 L140 520 C140 300 940 300 940 520 L940 1200" fill="none" stroke="#f0d4c0" stroke-width="40"/>
    <g>{"".join(f'<circle cx="{540 + 400 * __import__("math").cos(a / 20 * 3.1416)}" cy="{520 - 300 * __import__("math").sin(a / 20 * 3.1416)}" r="{26 + (a % 3) * 6}" fill="{["#ffb0c8", "#ffffff", "#ffd0a0"][a % 3]}" stroke="#e89ab0" stroke-width="3"/>' for a in range(0, 21))}</g>
    <path d="M0 140 C200 220 400 180 540 230 C700 180 880 220 1080 140" fill="none" stroke="#c8b8a0" stroke-width="3"/>
    <g fill="#fff3a0">{"".join(f'<circle cx="{x}" cy="{150 + 60 * __import__("math").sin(x / 180 * 3.1416) + 40}" r="10"/>' for x in range(30, 1080, 70))}</g>
    <rect x="0" y="1200" width="1080" height="720" fill="#f2dcc8"/>
    <ellipse cx="540" cy="760" rx="640" ry="560" fill="#fff8e0" opacity="0.5" filter="url(#blur)"/>
  </symbol>
  <symbol id="plate200" viewBox="0 0 400 300" overflow="visible">
    <ellipse cx="200" cy="170" rx="190" ry="110" fill="#ffffff" stroke="{INK}" stroke-width="6"/><ellipse cx="200" cy="170" rx="160" ry="90" fill="none" stroke="#e8b840" stroke-width="8"/>
    <ellipse cx="200" cy="170" rx="120" ry="64" fill="#f6f6fa" stroke="#d8d8e0" stroke-width="3"/>
    <path d="M140 170 C150 130 250 130 260 170 Z" fill="#c8704a" stroke="{INK}" stroke-width="4"/><circle cx="180" cy="148" r="10" fill="#5ab060"/><circle cx="214" cy="144" r="8" fill="#e84a5a"/>
    <path d="M150 180 C190 196 230 196 262 180" stroke="#f0c040" stroke-width="6" fill="none"/>
  </symbol>
  <symbol id="tent200" viewBox="0 0 420 260" overflow="visible">
    <path d="M10 250 L30 20 L390 20 L410 250 Z" fill="#fffaf0" stroke="{INK}" stroke-width="6"/><path d="M40 34 L380 34 L396 236 L24 236 Z" fill="none" stroke="#e8b840" stroke-width="4"/>
    <text x="210" y="150" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="128" fill="#d22832">$200</text>
    <text x="210" y="214" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="50" fill="#14141a">PER GUEST</text>
  </symbol>
  <symbol id="card50" viewBox="0 0 440 400" overflow="visible">
    <path d="M10 60 L220 20 L220 380 L10 380 Z" fill="#fbe6ee" stroke="{INK}" stroke-width="5"/><path d="M220 20 L430 60 L430 380 L220 380 Z" fill="#ffffff" stroke="{INK}" stroke-width="5"/>
    <text x="115" y="190" text-anchor="middle" font-size="80">💍</text>
    <text x="115" y="280" text-anchor="middle" font-family="Marker" font-size="30" fill="#b0506a">Congrats!</text>
    <g transform="translate(60 150) rotate(-8)">{BILL50()}</g>
  </symbol>'''
(HERE / "scenes/_defs.svg").write_text(base + syms + extra + "\n</defs>")

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">\n{body}\n  <rect width="1080" height="1920" filter="url(#grit)"/>\n</svg>\n'
S = HERE / "scenes"
FG = (f'<rect x="0" y="1300" width="1080" height="620" fill="#ffffff"/><path d="M0 1300 L1080 1300" stroke="{INK}" stroke-width="6"/>'
      f'<rect x="0" y="1300" width="1080" height="40" fill="#ffd6e4"/>'
      + "".join(f'<circle cx="{x}" cy="1300" r="{22 + (x // 70) % 3 * 6}" fill="{["#ffb0c8", "#ffffff", "#ffd0a0"][(x // 70) % 3]}" stroke="#e89ab0" stroke-width="3"/>' for x in range(20, 1100, 70)))
CHAT = (f'<text x="310" y="790" text-anchor="middle" font-family="Inter" font-weight="700" font-size="34" fill="#14141a">Ryan 🎁</text>'
        f'<path d="M90 816 L530 816" stroke="#e0e0e8" stroke-width="3"/>'
        + bubble(["Thanks for coming! 😊"], 100, 836, 380, 30, sent=True).replace('fill="#2f86ff"', 'fill="#8ac0ff"')
        + bubble(["You only", "gave $50?"], 96, 940, 432, 76)
        + '<text x="520" y="1200" text-anchor="end" font-family="Inter" font-weight="600" font-size="24" fill="#8a8a96">Delivered</text>')
PHONE0 = phone(60, 700, 500, 560, CHAT)
S.joinpath("01-bride.svg").write_text(svg(f'''  <use href="#venue" width="1080" height="1920"/>
  <use href="#brideB" x="490" y="540" width="440" height="770"/>
  <path d="M610 1040 C600 1140 580 1200 552 1236" stroke="#ffffff" stroke-width="50" stroke-linecap="round" fill="none"/>
  <g transform="rotate(-6 300 960)">{PHONE0}
    <ellipse cx="548" cy="1236" rx="40" ry="30" fill="#f4cdb0" stroke="{INK}" stroke-width="4"/><path d="M530 1222 L500 1222" stroke="#f4cdb0" stroke-width="18" stroke-linecap="round"/>
    <ellipse cx="66" cy="1140" rx="28" ry="40" fill="#f4cdb0" stroke="{INK}" stroke-width="4"/></g>
  {FG}'''))
S.joinpath("02-table.svg").write_text(svg(f'''  <use href="#venue" width="1080" height="1920"/>
  <rect x="0" y="880" width="1080" height="1040" fill="#ffffff"/><path d="M0 880 L1080 880" stroke="{INK}" stroke-width="6"/>
  <g stroke="#f0e6ee" stroke-width="4">{"".join(f'<path d="M{x} 890 L{x - 60} 1920"/>' for x in range(60, 1100, 120))}</g>
  <path d="M410 820 L410 900 M380 900 L440 900" stroke="#c8ccd6" stroke-width="8"/><path d="M380 700 C380 800 440 800 440 700 Z" fill="#fff4f8" opacity="0.8" stroke="{INK}" stroke-width="4"/>
  <use href="#tent200" x="40" y="560" width="460" height="285"/>
  <use href="#plate200" x="20" y="820" width="500" height="375"/>
  <path d="M520 920 L520 1140 M538 920 L538 1000" stroke="#c8ccd6" stroke-width="8" stroke-linecap="round"/>
  <use href="#card50" x="530" y="560" width="400" height="364"/>'''))
POST = (f'<circle cx="300" cy="720" r="26" fill="#2a3a6a"/><text x="340" y="730" font-family="Inter" font-weight="700" font-size="30" fill="#14141a">@ryan_m</text>'
        + bubble(["You only", "gave $50?"], 150, 770, 300, 52)
        + '<text x="300" y="1040" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="120" fill="#e02838">👁 9M</text>'
        + '<text x="300" y="1100" text-anchor="middle" font-family="Inter" font-weight="700" font-size="34" fill="#7a7a86">views</text>'
        + '<text x="160" y="1160" font-size="44">😂 😡 ❤️</text>')
S.joinpath("03-post.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#ffe0b0"/>
  <g opacity="0.45" stroke="#ffb870" stroke-width="60">{"".join(f'<path d="M420 900 L{420 + 1500 * __import__("math").cos(a / 10):.0f} {900 + 1500 * __import__("math").sin(a / 10):.0f}"/>' for a in range(0, 63, 4))}</g>
  <use href="#guestB" x="520" y="540" width="420" height="735"/>
  <path d="M620 1080 C580 1060 540 1040 520 1030" stroke="#2a3a6a" stroke-width="54" stroke-linecap="round" fill="none"/>
  <g transform="rotate(-4 300 940)">{phone(80, 620, 440, 620, POST)}
    <ellipse cx="510" cy="1020" rx="34" ry="42" fill="#7a4a2e" stroke="{INK}" stroke-width="4"/></g>
  {FG}'''))
S.joinpath("04-split.svg").write_text(svg(f'''  <rect width="1080" height="1920" fill="#fff0e6"/>
  <clipPath id="cl"><rect x="20" y="320" width="440" height="880" rx="30"/></clipPath>
  <clipPath id="cr"><rect x="478" y="320" width="440" height="880" rx="30"/></clipPath>
  <rect x="20" y="320" width="440" height="880" rx="30" fill="#b8e8b4" stroke="{INK}" stroke-width="6"/>
  <rect x="478" y="320" width="440" height="880" rx="30" fill="#ffb8b8" stroke="{INK}" stroke-width="6"/>
  <g clip-path="url(#cl)"><use href="#tent200" x="50" y="560" width="380" height="235"/><use href="#plate200" x="30" y="790" width="420" height="315"/></g>
  <g clip-path="url(#cr)"><use href="#card50" x="490" y="600" width="420" height="382"/></g>
  <text x="469" y="560" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="{INK}" stroke-width="10" paint-order="stroke">VS</text>'''))
S.joinpath("story-verdict.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">
  <rect width="1080" height="1920" fill="#2a2030"/>
  <ellipse cx="540" cy="900" rx="700" ry="700" fill="url(#lamp)" opacity="0.4"/>
  <text x="540" y="370" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#ffffff" stroke="#15141f" stroke-width="10" paint-order="stroke">JURY #8: YOUR VERDICT ⚖️</text>
  <text x="540" y="450" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="40" fill="#e6d8c4">"You only gave $50?" Was the bride wrong?</text>
  <rect x="80" y="620" width="920" height="200" rx="100" fill="#d22832" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="755" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="110" fill="#ffffff">GUILTY __%</text>
  <rect x="80" y="880" width="920" height="200" rx="100" fill="#289646" stroke="#15141f" stroke-width="8"/>
  <text x="540" y="1015" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="#ffffff">NOT GUILTY __%</text>
  <text x="540" y="1300" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="56" fill="#ffd640">How much do you give at a wedding? 👇</text>
  <text x="540" y="1560" text-anchor="middle" font-family="Oswald" font-weight="400" font-size="48" fill="#e6d8c4">New case every day ⚖️</text>
</svg>
''')

# ---------------------------------------------------------------- story
Y = [255, 214, 64]
RED = [255, 90, 90]
GRN = [110, 220, 120]
top = [{"text": "JURY #8", "x": 160, "y": 190, "size": 46, "color": Y, "pop": False}]
T = lambda text, y, size=80, color=None, **k: dict({"text": text, "y": y, "size": size, "max_w": 880, "pop": False}, **({"color": color} if color else {}), **k)
hook = [T("SHE ASKED A", 270, 76), T("WEDDING GUEST", 350, 76), T("FOR MORE MONEY", 430, 76, Y)]
PUSH = lambda z0, z1, c=(0.45, 0.5), c1=None: {"z0": z0, "z1": z1, "c0": list(c), "c1": list(c1 or c), "ease": "linear"}
HEAD = T("GUILTY or NOT GUILTY? 👇", 235, 56, Y)
B1, B2, B3, SPL, BTN = 5.0, 4.0, 4.0, 2.3, 1.6          # -> 16.9s
emo = [(150, 0.3, "😂"), (820, 0.6, "😡"), (230, 1.1, "😂"), (780, 1.6, "😡"), (120, 2.2, "😂"), (840, 2.6, "😡"), (200, 3.0, "😂")]
story = {
 "title": "Jury #8: The $50 Wedding Gift", "voice": "am_michael", "speed": 0.9,
 "captions": False, "fade": False, "vignette": 40, "layout": {"cx": 470, "max_w": 880},
 "music_sections": [{"track": "wedding", "from": 0.0, "to": 5.0, "fade_out": 0.6, "gain": 0.9},
                    {"track": "drone", "from": 5.0, "to": 16.9, "fade_in": 0.8, "fade_out": 0.05, "gain": 0.6}],
 "music_volume": 0.5,
 "lines": [
  {"at": 0.4, "text": "The bride texted a guest: “You only gave fifty dollars?”", "say": "The bride texted a guest: \"You only gave fifty dollars?\""},
  {"at": 5.1, "text": "Her wedding cost two hundred per guest."},
  {"at": 9.3, "text": "He posted the text."},
  {"at": 13.5, "text": "Guilty, or not guilty?"}],
 "shots": [
  {"id": "01", "duration": B1, "svg": "scenes/01-bride.svg", "motion": PUSH(1.0, 1.06, (0.45, 0.5), (0.43, 0.51)), "punch": False,
   "overlays": top + hook, "sfx": [{"name": "whoosh", "at": 1.8}]},
  {"id": "02", "duration": B2, "svg": "scenes/02-table.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.45)), "punch": False,
   "overlays": top + [T("HER WEDDING COST", 280, 72), T("$200 PER GUEST.", 365, 72, Y), T("HE GAVE $50", 455, 80, RED)],
   "sfx": [{"name": "kaching", "at": 1.0}]},
  {"id": "03", "duration": B3, "svg": "scenes/03-post.svg", "motion": PUSH(1.0, 1.05, (0.45, 0.48)), "punch": False,
   "overlays": top + [T("HE POSTED HER TEXT.", 285, 64), T("9M VIEWS", 395, 110, RED)]
     + [{"text": e, "x": x, "y": 1250, "size": 90, "vy": -160, "start": st, "end": min(st + 2.5, B3)} for x, st, e in emo],
   "sfx": [{"name": "pop", "at": a} for a in (0.3, 0.6, 1.1, 1.6, 2.2)]},
  {"id": "04", "duration": SPL, "svg": "scenes/04-split.svg", "motion": PUSH(1.0, 1.03, (0.45, 0.45)), "punch": False,
   "overlays": [HEAD, T("COVER YOUR", 400, 56, GRN, x=240, max_w=420), T("PLATE", 470, 68, GRN, x=240, max_w=420),
                T("A GIFT IS", 400, 56, RED, x=698, max_w=420), T("A GIFT", 470, 68, RED, x=698, max_w=420)],
   "sfx": [{"name": "hit", "at": 0.5}]},
  {"id": "05", "duration": BTN, "image_of": "01", "motion": PUSH(1.03, 1.0, (0.45, 0.5)), "punch": False,
   "overlays": [{"type": "dim", "alpha": 95, "end": BTN - 0.3}, dict(HEAD, end=BTN - 0.3),
        {"type": "button", "text": "GUILTY", "x": 245, "y": 370, "w": 400, "h": 124, "bg": [210, 40, 50], "size": 58, "end": BTN - 0.3, "pop": False},
        {"type": "button", "text": "NOT GUILTY", "x": 695, "y": 370, "w": 400, "h": 124, "bg": [40, 150, 70], "size": 54, "end": BTN - 0.3, "pop": False},
        T("Send this to the friend who's", 480, 40, end=BTN - 0.3),
        T("getting married 😭 · Follow ⚖️", 534, 40, end=BTN - 0.3)]
     + [dict(h, start=BTN - 0.3) for h in top + hook]}]}
(HERE / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False))
print("ok")
