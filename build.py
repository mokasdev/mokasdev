# 하늘색 Material 3 느낌 프로필 카드 생성기. 문구를 바꾸면 `python build.py` 다시 실행.
import math, os, html
OUT = os.path.join(os.path.dirname(__file__), "assets")

# ---- 내용 (여기만 고치면 됨) ----
NAME = "Moka"
HELLO = "Hi, I'm Moka"
TAGLINE = "I build Discord bots and web services"
ABOUT = ["Building and running Discord bots at Studio Arche",
         "Music bots, web dashboards and web players, end to end",
         "Into AI tooling, automation and backend infrastructure",
         "Always open to open source collaboration"]
STACK = [("MAIN", ["Python", "TypeScript", "JavaScript", "Node.js"]),
         ("BOT", ["discord.py", "discord.js", "Lavalink"]),
         ("INFRA", ["Docker", "Supabase", "Vercel", "AWS", "Azure"])]
PROJECTS = [("didit", "Verification receipts for AI coding and CI", "JavaScript"),
            ("Mochy-Music", "Contributor to a sleek Android music player", "Kotlin"),
            ("ai-contract", "Unit tests for LLM outputs", "TypeScript"),
            ("Mochy-Desktop", "Korean UI for the Rust desktop player", "Rust")]
LINKS = [("website", "mokas.dev"), ("repos", "Repositories")]

PAL = {
 "dark":  dict(bg="#0f1a21", card="#172630", box="#1f3542", pri="#8fd0f5", pc="#004c6b", onpc="#c6e7ff",
               text="#dde3ea", sub="#b4c3cd", line="#3b4b55", blob="#12384d", blob2="#0e2c3d"),
 "light": dict(bg="#eef8ff", card="#dff1fc", box="#cfe9f8", pri="#00658c", pc="#c6e7ff", onpc="#001e2d",
               text="#121c22", sub="#3e4b54", line="#b3c7d4", blob="#bfe4fb", blob2="#d6eefc"),
}
FONT = "'Google Sans','Pretendard','Apple SD Gothic Neo','Malgun Gothic','Segoe UI',sans-serif"
CSS = f"""<style>text{{font-family:{FONT}}}
.up{{animation:up .8s cubic-bezier(.05,.7,.1,1) both}}
.pop{{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.34,1.56,.64,1) both}}
.spin{{transform-box:fill-box;transform-origin:center;animation:spin 40s linear infinite}}
.spin-r{{transform-box:fill-box;transform-origin:center;animation:spin 28s linear infinite reverse}}
.bob{{transform-box:fill-box;transform-origin:center;animation:bob 7s ease-in-out infinite}}
.wave{{animation:wave 2.4s linear infinite}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.6)}}to{{opacity:1;transform:scale(1)}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes bob{{0%,100%{{transform:translateY(0) rotate(0)}}50%{{transform:translateY(-10px) rotate(12deg)}}}}
@keyframes wave{{from{{transform:translateX(0)}}to{{transform:translateX(-48px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"""

def tw(s, fs):  # 대략적인 글자 폭 (한글은 넓게)
    return sum(fs * (0.98 if ord(c) > 0x3000 else 0.56 if c.isupper() else 0.5) for c in s)

def cookie(cx, cy, r, bumps=9, amp=0.09):  # M3 쿠키 모양
    pts = []
    for i in range(181):
        a = 2 * math.pi * i / 180
        rr = r * (1 + amp * math.cos(bumps * a))
        pts.append(f"{cx + rr*math.cos(a):.1f} {cy + rr*math.sin(a):.1f}")
    return "M" + " L".join(pts) + "Z"

def star(cx, cy, r, n=4, inner=0.45):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n - math.pi / 2
        rr = r if i % 2 == 0 else r * inner
        pts.append(f"{cx + rr*math.cos(a):.1f} {cy + rr*math.sin(a):.1f}")
    return "M" + " L".join(pts) + "Z"

def T(x, y, s, fill, fs, fw=500, anchor="start", cls="", delay=0, extra=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}" fill="{fill}" text-anchor="{anchor}" '
            f'style="font-size:{fs}px;font-weight:{fw};animation-delay:{delay:.2f}s"{c}{extra}>{html.escape(s)}</text>')

def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{html.escape(label)}"><title>{html.escape(label)}</title>{CSS}{body}</svg>')

def title(p, s):
    return (f'<g class="pop" style="animation-delay:.05s"><path d="{cookie(48, 46, 18, 8, .1)}" fill="{p["pc"]}"/>'
            f'<path d="{star(48, 46, 8)}" fill="{p["onpc"]}"/></g>' + T(82, 54, s, p["text"], 24, 650, cls="up"))

def hero(p):
    b = (f'<clipPath id="c"><rect width="840" height="300" rx="32"/></clipPath><rect width="840" height="300" rx="32" fill="{p["bg"]}"/>'
         f'<g clip-path="url(#c)"><path class="spin" d="{cookie(760, 40, 150, 10, .08)}" fill="{p["blob"]}"/>'
         f'<path class="spin-r" d="{cookie(690, 290, 90, 7, .12)}" fill="{p["blob2"]}"/>'
         f'<path class="bob" d="{star(640, 90, 22)}" fill="{p["pri"]}"/>'
         f'<circle class="bob" style="animation-delay:-2s" cx="770" cy="210" r="12" fill="{p["pri"]}" opacity=".7"/></g>'
         f'<g class="pop"><rect x="48" y="58" width="{tw("Hello, world", 14) + 36:.0f}" height="34" rx="17" fill="{p["pc"]}"/>'
         + T(66, 80, "Hello, world", p["onpc"], 14, 600) + '</g>'
         + T(48, 158, HELLO, p["text"], 46, 750, cls="up", delay=.1)
         + T(50, 202, TAGLINE, p["sub"], 20, 450, cls="up", delay=.25)
         + f'<rect class="up" style="animation-delay:.4s" x="50" y="232" width="72" height="8" rx="4" fill="{p["pri"]}"/>'
         + f'<rect class="up" style="animation-delay:.5s" x="130" y="232" width="24" height="8" rx="4" fill="{p["pri"]}" opacity=".5"/>')
    return svg(840, 300, HELLO, b)

def about(p):
    h = 86 + 54 * len(ABOUT)
    b = f'<rect width="840" height="{h}" rx="32" fill="{p["bg"]}"/>' + title(p, "About me")
    for i, line in enumerate(ABOUT):
        y = 86 + 54 * i
        b += (f'<g class="up" style="animation-delay:{.15 + .1*i:.2f}s"><rect x="28" y="{y}" width="784" height="46" rx="16" fill="{p["card"]}"/>'
              f'<circle cx="54" cy="{y+23}" r="15" fill="{p["pc"]}"/><path d="{star(54, y+23, 7)}" fill="{p["onpc"]}"/>'
              + T(82, y + 29, line, p["text"], 17, 500) + '</g>')
    return svg(840, h, "About me", b)

def stack(p):
    h = 86 + 84 * len(STACK) + 6
    b = f'<rect width="840" height="{h}" rx="32" fill="{p["bg"]}"/>' + title(p, "Tech stack")
    d = .1
    for gi, (g, items) in enumerate(STACK):
        y = 100 + 84 * gi
        b += T(28, y, g, p["pri"], 12, 700, cls="up", delay=d, extra=' letter-spacing="1.4"')
        x = 28.5
        for it in items:
            w = tw(it, 15) + 48
            b += (f'<g class="pop" style="animation-delay:{d:.2f}s"><rect x="{x:.1f}" y="{y+12.5}" width="{w:.1f}" height="35" rx="10" '
                  f'fill="{p["card"]}" stroke="{p["line"]}"/><circle cx="{x+18:.1f}" cy="{y+30}" r="5" fill="{p["pri"]}"/>'
                  + T(round(x + 32, 1), y + 35.4, it, p["text"], 15, 500) + '</g>')
            x += w + 9; d += .05
    return svg(840, h, "Tech stack", b)

def project(p, name, desc, lang):
    b = (f'<rect width="412" height="200" rx="28" fill="{p["card"]}"/>'
         f'<g class="pop"><path d="{cookie(48, 48, 24, 9, .1)}" fill="{p["pc"]}"/><path d="{star(48, 48, 10)}" fill="{p["onpc"]}"/></g>'
         f'<circle cx="372" cy="40" r="18" fill="{p["box"]}"/>'
         f'<path d="M366 46 L378 34 M370 34 L378 34 L378 42" stroke="{p["text"]}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         + T(24, 112, name, p["text"], 23, 650, cls="up", delay=.1)
         + T(24, 138, desc, p["sub"], 15, 400, cls="up", delay=.18)
         + f'<g class="pop" style="animation-delay:.3s"><rect x="24" y="156" width="{tw(lang, 13) + 28:.1f}" height="28" rx="10" fill="{p["pc"]}"/>'
         + T(38, 174.7, lang, p["onpc"], 13, 600) + '</g>')
    return svg(412, 200, name, b)

def button(p, s):
    w = tw(s, 15) + 66
    b = (f'<g class="pop"><rect width="{w:.1f}" height="48" rx="24" fill="{p["pc"]}"/>'
         f'<path d="{star(26, 24, 8)}" fill="{p["onpc"]}"/>' + T(44, 29, s, p["onpc"], 15, 650) + '</g>')
    return svg(round(w, 1), 48, s, b)

def wave(p):
    d = "M0 20 " + " ".join(f"Q{x+12} 8 {x+24} 20 T{x+48} 20" for x in range(0, 912, 48))
    b = f'<g class="wave"><path d="{d}" stroke="{p["pri"]}" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
    return svg(840, 40, "", b)

for mode, p in PAL.items():
    files = {"hero": hero(p), "about": about(p), "stack": stack(p), "wave": wave(p)}
    for n, d, l in PROJECTS: files[f"project-{n.lower()}"] = project(p, n, d, l)
    for k, s in LINKS: files[f"link-{k}"] = button(p, s)
    for k, v in files.items():
        open(os.path.join(OUT, f"{k}-{mode}.svg"), "w", encoding="utf-8").write(v)
print("ok", len(os.listdir(OUT)), "files")
