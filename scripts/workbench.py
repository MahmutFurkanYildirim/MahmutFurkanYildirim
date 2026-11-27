"""Builds the profile SVGs: workbench hero, fox & mouse chase, workbench log.
Run in GitHub Actions with GITHUB_TOKEN; MOCK=1 for local preview."""
import datetime as dt, json, os, random, urllib.request
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "MahmutFurkanYildirim")
OUT = os.environ.get("OUT_DIR", "dist")
ORANGE = "#F5792A"
MONO = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"

Q = """query($login:String!){user(login:$login){
contributionsCollection{contributionCalendar{totalContributions
weeks{contributionDays{date contributionCount contributionLevel}}}}
repositories(first:60,ownerAffiliations:OWNER,isFork:false,orderBy:{field:PUSHED_AT,direction:DESC}){
nodes{name pushedAt languages(first:6,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""

LEVEL = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}


def fetch():
    if os.environ.get("MOCK"):
        rnd = random.Random(7)
        start = dt.date.today() - dt.timedelta(days=dt.date.today().weekday() + 1 + 52 * 7)
        weeks = []
        for w in range(53):
            days = []
            for d in range(7):
                day = start + dt.timedelta(days=w * 7 + d)
                if day > dt.date.today():
                    break
                c = rnd.choice([0] * 9 + [1, 2, 3, 5])
                days.append({"date": day.isoformat(), "contributionCount": c,
                             "contributionLevel": ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"][min(c, 4)]})
            weeks.append({"contributionDays": days})
        repos = [{"name": "MahmutFurkanYildirim", "pushedAt": "2026-11-27T13:00:00Z",
                  "languages": {"edges": [{"size": 900, "node": {"name": "C#"}}, {"size": 400, "node": {"name": "Kotlin"}}]}}]
        return {"contributionsCollection": {"contributionCalendar": {"totalContributions": 120, "weeks": weeks}},
                "repositories": {"nodes": repos}}
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": Q, "variables": {"login": USER}}).encode(),
                                 headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"],
                                          "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)["data"]["user"]


# ───────────────────────── hero: the workbench ─────────────────────────
def hero():
    rnd = random.Random(3)
    grain = "".join(
        f'<path d="M0 {y} C 220 {y + rnd.uniform(-6, 6)}, 520 {y + rnd.uniform(-6, 6)}, 880 {y + rnd.uniform(-4, 4)}" '
        f'stroke="#000" stroke-opacity="{rnd.uniform(.08, .2):.2f}" stroke-width="{rnd.uniform(.6, 1.6):.1f}" fill="none"/>'
        for y in range(6, 320, 9))
    seams = "".join(f'<rect x="0" y="{y}" width="880" height="2" fill="#1a0f08" opacity=".7"/>' for y in (80, 160, 240))
    dust = "".join(f'<circle cx="{rnd.uniform(20, 860):.0f}" cy="{rnd.uniform(10, 310):.0f}" r="{rnd.uniform(.6, 1.6):.1f}" fill="#d9b48a" opacity="{rnd.uniform(.2, .5):.2f}"/>' for _ in range(70))

    def screw(x, y, a):
        return (f'<g transform="translate({x} {y}) rotate({a})" filter="url(#sh)"><circle r="6" fill="#9ca3a8"/>'
                f'<circle r="6" fill="url(#metal)"/><rect x="-4.5" y="-.9" width="9" height="1.8" fill="#4b5157"/></g>')

    barcode = "".join(f'<rect x="{i * 3 + (i % 3)}" y="0" width="{1 + (i * 7) % 3}" height="26" fill="#111"/>' for i in range(14))
    ruler = "".join(f'<rect x="{10 + i * 8}" y="0" width="1" height="{9 if i % 5 == 0 else 5}" fill="#3b2b12"/>' for i in range(58))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 320" width="880" height="320" role="img" aria-label="Mahmut Furkan's workbench">
<defs>
 <linearGradient id="wood" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#4a301d"/><stop offset=".5" stop-color="#3d2716"/><stop offset="1" stop-color="#33200f"/></linearGradient>
 <radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
 <radialGradient id="lamp" cx=".62" cy=".35" r=".45"><stop offset="0" stop-color="#ffd9a8" stop-opacity=".22"/><stop offset="1" stop-color="#ffd9a8" stop-opacity="0"/></radialGradient>
 <linearGradient id="metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <linearGradient id="screen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14202b"/><stop offset="1" stop-color="#0a1016"/></linearGradient>
 <filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="3" dy="5" stdDeviation="3" flood-color="#000" flood-opacity=".55"/></filter>
 <filter id="glow"><feGaussianBlur stdDeviation="2.5"/></filter>
 <clipPath id="scr"><rect x="9" y="22" width="92" height="166" rx="6"/></clipPath>
</defs>
<style>
 .steam{{animation:steam 3.6s ease-in infinite;opacity:0}}
 .s2{{animation-delay:1.2s}} .s3{{animation-delay:2.4s}}
 @keyframes steam{{0%{{opacity:0;transform:translateY(6px)}}30%{{opacity:.55}}100%{{opacity:0;transform:translateY(-34px)}}}}
 .cube{{transform-box:fill-box;transform-origin:center;animation:spin 14s linear infinite}}
 @keyframes spin{{to{{transform:rotate(360deg)}}}}
 .laser{{animation:flick 1.6s steps(2,end) infinite}}
 @keyframes flick{{0%,60%{{opacity:.9}}61%,100%{{opacity:.15}}}}
 .sweep{{animation:sweep 1.8s ease-in-out infinite alternate}}
 @keyframes sweep{{from{{transform:translateY(0)}}to{{transform:translateY(22px)}}}}
 .led{{animation:blink 2.2s ease-in-out infinite}}
 @keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.15}}}}
 .scroll{{animation:scroll 9s ease-in-out infinite}}
 @keyframes scroll{{0%,18%{{transform:translateY(0)}}33%,52%{{transform:translateY(-54px)}}67%,86%{{transform:translateY(-108px)}}100%{{transform:translateY(0)}}}}
 .caret{{animation:blink 1s steps(1) infinite}}
</style>

<rect width="880" height="320" fill="url(#wood)"/>{grain}{seams}{dust}
<rect width="880" height="320" fill="url(#lamp)"/>

<!-- ruler -->
<g transform="translate(26 286) rotate(-1.2)" filter="url(#sh)">
 <rect width="480" height="22" rx="2" fill="#e8c35a"/><rect width="480" height="22" rx="2" fill="url(#metal)" opacity=".35"/>
 {ruler}<text x="470" y="17" font-family="{MONO}" font-size="8" fill="#3b2b12" text-anchor="end">cm · tezgâh no.1</text></g>

<!-- dymo labels -->
<g transform="translate(36 30) rotate(-2.5)" filter="url(#sh)">
 <rect width="330" height="44" rx="3" fill="#121212"/>
 <rect y="2" width="330" height="3" fill="#2b2b2b"/><rect y="39" width="330" height="3" fill="#2b2b2b"/>
 <text x="165" y="30" font-family="{MONO}" font-size="24" font-weight="700" letter-spacing="5" fill="#f2f2f2" text-anchor="middle">MAHMUT FURKAN</text></g>
<g transform="translate(58 84) rotate(1.8)" filter="url(#sh)">
 <rect width="292" height="28" rx="3" fill="{ORANGE}"/>
 <text x="146" y="19" font-family="{MONO}" font-size="12.5" font-weight="700" letter-spacing="2.2" fill="#2a1306" text-anchor="middle">SOFTWARE DEVELOPER · ISTANBUL</text></g>

<!-- paper note -->
<g transform="translate(46 128) rotate(-1.5)" filter="url(#sh)">
 <path d="M0 0 H250 V138 L238 146 H0 Z" fill="#efe6d2"/>
 <path d="M238 146 L250 138 H238 Z" fill="#cfc4ab"/>
 {"".join(f'<line x1="12" y1="{y}" x2="238" y2="{y}" stroke="#9db4c9" stroke-width=".7"/>' for y in range(36, 136, 20))}
 <line x1="30" y1="0" x2="30" y2="146" stroke="#e39a9a" stroke-width=".8"/>
 <text font-family="{MONO}" font-size="12.5" fill="#2b2218">
  <tspan x="38" y="30" font-weight="700">on the bench today:</tspan>
  <tspan x="38" y="52">→ factory ERP (React + .NET)</tspan>
  <tspan x="38" y="72">→ SkanHorror · UE5 / C++</tspan>
  <tspan x="38" y="92">→ Emsile &amp; Bina · Kotlin</tspan>
  <tspan x="38" y="112">→ fox &amp; mouse shorts</tspan>
  <tspan x="38" y="132" fill="#8a7a63">// always: more coffee</tspan></text>
 <rect x="95" y="-9" width="64" height="18" fill="#f5ecd0" opacity=".75" transform="rotate(3 127 0)"/></g>

<!-- barcode scanner + label (ERP terminals) -->
<g transform="translate(330 206)">
 <g transform="rotate(-6)" filter="url(#sh)"><rect x="0" y="0" width="84" height="54" rx="3" fill="#f4f1ea"/>
  <g transform="translate(12 8)">{barcode}</g>
  <text x="42" y="48" font-family="{MONO}" font-size="7" fill="#333" text-anchor="middle">VLT-0042-ERP</text>
  <rect class="sweep" x="8" y="7" width="68" height="1.6" fill="#ff3b30" opacity=".85"/></g>
 <polygon class="laser" points="43,-26 12,8 76,2" fill="#ff3b30" opacity=".18"/>
 <g transform="translate(26 -24) rotate(-90)" filter="url(#sh)">
  <rect x="0" y="0" width="62" height="34" rx="9" fill="#2c2f33"/><rect x="40" y="26" width="18" height="44" rx="6" fill="#25282b"/>
  <rect x="-3" y="6" width="8" height="22" rx="2" fill="#141516"/><rect x="-1" y="9" width="3" height="16" fill="#ff3b30" class="laser"/>
  <circle cx="48" cy="12" r="3" fill="#39d353" class="led"/></g></g>

<!-- phone -->
<g transform="translate(468 30) rotate(7)" filter="url(#sh)">
 <rect width="110" height="210" rx="18" fill="#17181a"/><rect x="2" y="2" width="106" height="206" rx="16" fill="none" stroke="#3a3c40"/>
 <rect x="9" y="22" width="92" height="166" rx="6" fill="url(#screen)"/>
 <g clip-path="url(#scr)"><g class="scroll">
  {"".join(f'<g transform="translate(0 {i*54})"><rect x="16" y="34" width="78" height="44" rx="6" fill="#1d2b38"/><text x="55" y="58" font-size="17" fill="#ffe3c7" text-anchor="middle" font-family="serif">{w}</text><text x="55" y="72" font-size="7" fill="#7f97ab" text-anchor="middle" font-family="{MONO}">{m}</text></g>'
            for i, (w, m) in enumerate([("فَعَلَ", "fe-a-le · did"), ("يَفْعَلُ", "yef-a-lu · does"), ("فِعْلًا", "fi'len · doing"), ("فَعَلَ", "fe-a-le · did")]))}
 </g></g>
 <rect x="9" y="22" width="92" height="10" fill="#0d151d"/><text x="14" y="30" font-size="6" fill="#7f97ab" font-family="{MONO}">Emsile Arkadaşı</text>
 <circle cx="96" cy="27" r="2" fill="{ORANGE}" class="led"/>
 <rect x="40" y="195" width="30" height="4" rx="2" fill="#3a3c40"/><circle cx="55" cy="12" r="2.5" fill="#0c0c0d"/></g>

<!-- game controller -->
<g transform="translate(606 196) rotate(-10)" filter="url(#sh)">
 <path d="M30 4 H100 C122 4 132 22 134 44 C136 66 124 76 112 70 C104 66 98 56 88 56 H42 C32 56 26 66 18 70 C6 76 -6 66 -4 44 C-2 22 8 4 30 4 Z" fill="#2a2b30"/>
 <path d="M30 4 H100 C110 4 118 8 124 14 H6 C12 8 20 4 30 4 Z" fill="#fff" opacity=".06"/>
 <rect x="20" y="24" width="22" height="7" rx="1.5" fill="#15161a"/><rect x="27.5" y="16.5" width="7" height="22" rx="1.5" fill="#15161a"/>
 <circle cx="104" cy="20" r="4.5" fill="#f2c14e"/><circle cx="114" cy="30" r="4.5" fill="#e5534b"/>
 <circle cx="94" cy="30" r="4.5" fill="#57a5ff"/><circle cx="104" cy="40" r="4.5" fill="#39d353"/>
 <circle cx="52" cy="44" r="8" fill="#15161a"/><circle cx="80" cy="44" r="8" fill="#15161a"/>
 <rect x="58" y="16" width="16" height="5" rx="2.5" fill="{ORANGE}" class="led"/>
 <text x="66" y="34" font-family="{MONO}" font-size="5.5" fill="#8b8d93" text-anchor="middle">UE5</text></g>

<!-- blender cube -->
<g transform="translate(728 40)" filter="url(#sh)">
 <g class="cube"><polygon points="40,0 78,20 40,40 2,20" fill="#ff9a55"/>
  <polygon points="2,20 40,40 40,84 2,62" fill="#d9661f"/><polygon points="78,20 40,40 40,84 78,62" fill="#a84a12"/>
  <polyline points="2,20 40,40 78,20" fill="none" stroke="#ffd2b0" stroke-width=".8" opacity=".7"/></g>
 <text x="40" y="104" font-family="{MONO}" font-size="8" fill="#e9cfb2" text-anchor="middle" opacity=".8">blender_addon.py</text></g>

<!-- coffee -->
<g transform="translate(790 238)">
 <ellipse cx="4" cy="8" rx="36" ry="34" fill="#000" opacity=".35" filter="url(#glow)"/>
 <path d="M26 -8 C46 -10 48 18 28 16" fill="none" stroke="#e9e4da" stroke-width="7"/>
 <circle r="30" fill="#e9e4da"/><circle r="24" fill="#4a2a14"/><circle r="24" fill="url(#metal)" opacity=".18"/>
 <ellipse cx="-6" cy="-7" rx="7" ry="3" fill="#7a4a28" opacity=".7"/>
 {"".join(f'<path class="steam s{i}" d="M{x} 0 c -6 -8 6 -14 0 -22 c -6 -8 6 -14 0 -22" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>' for i, x in ((1, -8), (2, 2), (3, 11)))}
</g>

{screw(404, 30, 20)}{screw(420, 50, 75)}{screw(650, 150, 130)}{screw(430, 286, 10)}{screw(712, 280, 55)}
<!-- pencil -->
<g transform="translate(520 270) rotate(-14)" filter="url(#sh)">
 <rect width="130" height="10" fill="#f2c14e"/><rect width="130" height="3" fill="#fff" opacity=".2"/>
 <rect x="-14" width="14" height="10" fill="#e39a9a"/><rect x="-3" width="5" height="10" fill="#b8b8b8"/>
 <polygon points="130,0 150,5 130,10" fill="#e8cfa6"/><polygon points="144,3.5 150,5 144,6.5" fill="#333"/></g>
<rect width="880" height="320" fill="url(#vig)"/>
<text x="864" y="310" font-family="{MONO}" font-size="9" fill="#e9cfb2" opacity=".45" text-anchor="end">mahmutfurkanyildirim.com<tspan class="caret">_</tspan></text>
</svg>'''


# ───────────────────────── fox & mouse ─────────────────────────
MOUSE = '''<g><g transform="translate(1.2 1.8)" fill="#000" opacity=".35"><ellipse rx="7" ry="4.6"/><ellipse cx="6" rx="4" ry="3.2"/></g>
<path d="M-6 0 C-11 1 -13 5 -18 4" stroke="#e8a0a8" stroke-width="1.3" fill="none"/>
<ellipse rx="7" ry="4.6" fill="#a7adb3"/><ellipse cx="6" rx="4" ry="3.2" fill="#b9bec3"/>
<circle cx="4.2" cy="-3.6" r="2.3" fill="#e8a0a8" stroke="#a7adb3" stroke-width=".8"/><circle cx="4.2" cy="3.6" r="2.3" fill="#e8a0a8" stroke="#a7adb3" stroke-width=".8"/>
<circle cx="10" r="1.1" fill="#d46a7a"/></g>'''
FOX = '''<g><g transform="translate(1.5 2)" fill="#000" opacity=".35"><ellipse rx="10" ry="5.5"/><ellipse cx="-14" rx="8" ry="4"/><path d="M6 -5 L17 0 L6 5Z"/></g>
<g class="tail"><ellipse cx="-14" rx="8" ry="4" fill="#e8742a"/><circle cx="-21" r="3" fill="#f6efe6"/></g>
<ellipse rx="10" ry="5.5" fill="#F5792A"/><path d="M6 -5 L17 0 L6 5Z" fill="#F5792A"/>
<path d="M11 -2.4 L17 0 L11 2.4Z" fill="#f6efe6"/><circle cx="17" r="1.2" fill="#222"/>
<path d="M6 -5 L4 -9 L9 -5.5Z M6 5 L4 9 L9 5.5Z" fill="#c75a1c"/></g>'''


def chase(cal):
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    C, X0, Y0 = 13, 26, 30
    cells, targets = [], []
    first = dt.date.fromisoformat(days[0]["date"])
    off = (first.weekday() + 1) % 7  # sunday-first rows like GitHub
    for i, d in enumerate(days):
        idx = i + off
        col, row = idx // 7, idx % 7
        x, y = X0 + col * C, Y0 + row * C
        lvl = LEVEL.get(d["contributionLevel"], 0)
        cells.append((x, y, lvl))
        if lvl:
            targets.append((x + 5.5, y + 5.5, len(cells) - 1))
    ncols = (cells[-1][0] - X0) // C + 1
    W = X0 * 2 + (cells[-1][0] - X0) + C
    H = Y0 + 7 * C + 40

    pts = [(X0 - 30, Y0 + 3 * C + 5.5)]
    for tx, ty, _ in targets:
        px, py = pts[-1]
        if px != tx and py != ty:
            pts.append((tx, py))
        pts.append((tx, ty))
    pts.append((W + 30, pts[-1][1]))
    seg = [abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    total = sum(seg) or 1
    dur = max(14.0, total / 55)  # px per second
    run = 0.86  # fraction of loop spent moving, rest = pause
    path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)

    # time each target is reached
    reach, acc, j = {}, 0.0, 0
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        acc += seg[k]
        if j < len(targets) and (b[0], b[1]) == targets[j][:2]:
            reach[targets[j][2]] = acc / total * run
            j += 1

    shades = ["#8b949e", "#7a3a12", "#b5531a", "#e06a22", ORANGE]
    rects = []
    for i, (x, y, lvl) in enumerate(cells):
        if lvl == 0:
            rects.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2" fill="#8b949e" fill-opacity=".14"/>')
        else:
            t = reach[i]
            rects.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2" fill="#8b949e" fill-opacity=".14"/>')
            rects.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2" fill="{shades[lvl]}">'
                         f'<animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;{t:.4f};{min(t + .004, .97):.4f};.97;1" dur="{dur:.1f}s" repeatCount="indefinite"/></rect>')
    kp = f'keyPoints="0;1;1" keyTimes="0;{run};1" calcMode="linear"'
    lag = dur * 0.045
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="a mouse eating my contribution graph, chased by a fox">
<style>.tail{{transform-origin:-8px 0;animation:wag .5s ease-in-out infinite alternate}}@keyframes wag{{from{{transform:rotate(-14deg)}}to{{transform:rotate(14deg)}}}}</style>
<text x="{X0}" y="18" font-family="{MONO}" font-size="11" fill="#8b949e">// the mouse eats my commits. the fox is still learning.</text>
{"".join(rects)}
<g transform="translate({X0 - 30} {Y0 + 3 * C + 5.5})">{FOX}<animateMotion path="{path}" rotate="auto" dur="{dur:.1f}s" begin="{lag:.2f}s" repeatCount="indefinite" {kp}/></g>
<g><g transform="scale(1.25)">{MOUSE}</g><animateMotion path="{path}" rotate="auto" dur="{dur:.1f}s" repeatCount="indefinite" {kp}/></g>
<text x="{W - X0}" y="{H - 12}" font-family="{MONO}" font-size="10" fill="#8b949e" text-anchor="end">{sum(1 for c in cells if c[2])} crumbs · {ncols} weeks</text>
</svg>'''


# ───────────────────────── workbench log ─────────────────────────
def tally(n):
    out, x = [], 0
    for g in range(n // 5):
        for i in range(4):
            out.append(f'<line x1="{x + i * 4}" y1="0" x2="{x + i * 4 + .6}" y2="14"/>')
        out.append(f'<line x1="{x - 2}" y1="11" x2="{x + 15}" y2="3"/>')
        x += 22
    for i in range(n % 5):
        out.append(f'<line x1="{x + i * 4}" y1="0" x2="{x + i * 4 + .6}" y2="14"/>')
    return "".join(out) if n else '<text x="0" y="11" font-size="11">·</text>'


def log(user):
    days = [d for w in user["contributionsCollection"]["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    week = days[-7:]
    month = sum(d["contributionCount"] for d in days[-30:])
    year = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    streak = 0
    rev = days[::-1]
    if rev and rev[0]["contributionCount"] == 0:
        rev = rev[1:]
    for d in rev:
        if d["contributionCount"] == 0:
            break
        streak += 1
    repos = user["repositories"]["nodes"]
    last = next((r["name"] for r in repos if r["name"].lower() != USER.lower()), "—")
    langs = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:3]
    tot = sum(v for _, v in top) or 1
    today = dt.date.today()
    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    rows = []
    for i, d in enumerate(week):
        day = dt.date.fromisoformat(d["date"])
        y = 112 + i * 19
        rows.append(f'<text x="28" y="{y + 11}" font-size="11" fill="#6b5d49">{names[day.weekday()]}</text>'
                    f'<g transform="translate(70 {y})" stroke="#2b2218" stroke-width="1.5" stroke-linecap="round">{tally(min(d["contributionCount"], 30))}</g>')
    bar, bx = [], 28
    colors = [ORANGE, "#2b2218", "#9db4c9"]
    for (n, v), c in zip(top, colors):
        w = 300 * v / tot
        bar.append(f'<rect x="{bx:.1f}" y="300" width="{w:.1f}" height="8" fill="{c}"/>')
        bx += w
    legend = "   ".join(f"{n} {v * 100 // tot}%" for n, v in top)
    H = 372
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {H}" width="360" height="{H}" font-family="{MONO}" role="img" aria-label="workbench log">
<defs><filter id="sh"><feDropShadow dx="2" dy="4" stdDeviation="3" flood-opacity=".35"/></filter></defs>
<g filter="url(#sh)"><path d="M8 10 {"".join(f"L{8 + i * 8 + 4} 4 L{8 + i * 8 + 8} 10 " for i in range(43))} V{H - 10} {"".join(f"L{352 - i * 8 - 4} {H - 4} L{352 - i * 8 - 8} {H - 10} " for i in range(43))} Z" fill="#f3ead6"/></g>
<text x="180" y="40" font-size="15" font-weight="700" fill="#2b2218" text-anchor="middle" letter-spacing="2">TEZGÂH GÜNLÜĞÜ</text>
<text x="180" y="56" font-size="10" fill="#6b5d49" text-anchor="middle">workbench log · {today:%d.%m.%Y}</text>
<line x1="28" y1="68" x2="332" y2="68" stroke="#2b2218" stroke-dasharray="3 3"/>
<text x="28" y="88" font-size="11" fill="#2b2218">last tool touched</text><text x="332" y="88" font-size="11" fill="#2b2218" text-anchor="end" font-weight="700">{escape(last[:24])}</text>
<text x="28" y="104" font-size="10" fill="#6b5d49">this week, in tally marks:</text>
{"".join(rows)}
<line x1="28" y1="250" x2="332" y2="250" stroke="#2b2218" stroke-dasharray="3 3"/>
<text x="28" y="268" font-size="11" fill="#2b2218">30 days · {month}</text><text x="180" y="268" font-size="11" fill="#2b2218" text-anchor="middle">year · {year}</text><text x="332" y="268" font-size="11" fill="{ORANGE}" text-anchor="end" font-weight="700">streak · {streak}d</text>
<text x="28" y="292" font-size="10" fill="#6b5d49">most used tools</text>
{"".join(bar)}
<text x="28" y="326" font-size="10" fill="#2b2218">{escape(legend)}</text>
<text x="180" y="{H - 22}" font-size="9" fill="#8a7a63" text-anchor="middle">* printed daily by a GitHub Action *</text>
</svg>'''


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    user = fetch()
    cal = user["contributionsCollection"]["contributionCalendar"]
    for name, svg in (("workbench.svg", hero()), ("fox-mouse.svg", chase(cal)), ("workbench-log.svg", log(user))):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(svg)
        print("wrote", name, len(svg))
