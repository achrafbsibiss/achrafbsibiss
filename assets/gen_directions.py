#!/usr/bin/env python3
"""Build ui-directions.html — eight complete profile-page designs.

One content model, eight renderers. Every direction shows the same
information so the choice is about treatment, not completeness.
"""

# ----------------------------------------------------------------- content
NAME = "Achraf B'Sibiss"
ROLE = "Backend engineer — Rails, Postgres, infrastructure"
LOC = "Casablanca, Morocco · remote"
STATUS = "Open to senior backend roles"
BLURB = "Founding engineer at TimLead since 2023 — from an empty repository to a field-operations platform."

METRICS = [("5,000+", "daily users"), ("15 → 4 min", "CI build"),
           ("−50%", "feature dev time"), ("−30%", "technician travel"),
           ("99%", "availability")]

PROJECTS = [
    ("2023", "TimLead", "Field-operations SaaS. Modular Rails monolith, empty repo to 5,000+ daily users.",
     ["Rails 7", "PostGIS", "Sidekiq"], "RUNNING", "ok"),
    ("2025", "F1 Race Predictor", "Rails 7.2 + Hotwire over a Python FastAPI model service.",
     ["Hotwire", "FastAPI"], "LIVE", "ok"),
    ("2025", "Agentic RAG · F1", "LangGraph system that decomposes multi-hop questions.",
     ["LangGraph", "LLM APIs"], "BUILDING", "warm"),
    ("2024", "Apex Karting", "Mobile-first PWA — online booking and live race timing.",
     ["PWA", "Flutter"], "LIVE", "ok"),
    ("2024", "Spring Product Manager", "Java Spring Boot with role-based access control.",
     ["Java", "Spring"], "ARCHIVED", "faint"),
]

STACK = [("Languages", ["Ruby", "Python", "Java", "JavaScript", "Dart"]),
         ("Backend", ["Rails 7", "Sidekiq", "REST", "WebSockets"]),
         ("Data", ["PostgreSQL", "PostGIS", "Redis", "Elasticsearch"]),
         ("Infra", ["Docker", "Kubernetes", "Kamal", "GH Actions"]),
         ("Agents", ["LangGraph", "LLM APIs", "MCP"])]

TIMELINE = [("2021", "DUT, Web & CS", "EWA École du Digital"),
            ("2023", "Backend developer", "Humaneo / Mibtech"),
            ("2023", "Founding engineer", "TimLead — present"),
            ("2024", "BSc, Web & Software Dev", "Sorbonne Université"),
            ("2025", "MSc, Big Data & Cloud", "ENSET — in progress")]

LINKS = ["achrafbsibiss.vercel.app", "linkedin/achraf-bsibiss", "achraf.bsibiss11@gmail.com", "@achrafXTN"]

MONO = "var(--mono)"
SANS = "var(--sans)"
SERIF = "Georgia, 'Times New Roman', serif"


def e(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace("'", "&#39;"))


class S:
    """Minimal SVG builder. Colours go through style= so custom properties work."""

    def __init__(self, w, h):
        self.w, self.h, self.o = w, h, []

    def r(self, x, y, w, h, fill="--p-bg", rx=0, stroke=None, sw=1, op=None, dash=None):
        a = f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}"'
        st = f"fill:var({fill})" if fill else "fill:none"
        if stroke:
            st += f";stroke:var({stroke})"
            a += f' stroke-width="{sw}"'
        if op is not None:
            a += f' fill-opacity="{op}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        self.o.append(f'{a} style="{st}"/>')

    def t(self, x, y, s, size=13, fill="--p-text", w=None, fam=SANS, anchor="start",
          ls=None, style=None, cls=None):
        a = f'<text x="{x:g}" y="{y:g}" font-size="{size}"'
        if w:
            a += f' font-weight="{w}"'
        if anchor != "start":
            a += f' text-anchor="{anchor}"'
        if ls:
            a += f' letter-spacing="{ls}"'
        if style:
            a += f' font-style="{style}"'
        if cls:
            a += f' class="{cls}"'
        self.o.append(f'{a} style="fill:var({fill});font-family:{fam}">{e(s)}</text>')

    def line(self, x1, y1, x2, y2, stroke="--p-rule", sw=1, dash=None, cls=None):
        a = f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if cls:
            a += f' class="{cls}"'
        self.o.append(f'{a} style="stroke:var({stroke})"/>')

    def path(self, d, stroke="--p-accent", sw=2, fill=None, cls=None, cap="round"):
        a = f'<path d="{d}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round"'
        if cls:
            a += f' class="{cls}"'
        st = f"stroke:var({stroke});fill:" + (f"var({fill})" if fill else "none")
        self.o.append(f'{a} style="{st}"/>')

    def circ(self, cx, cy, r, fill="--p-bg", stroke="--p-accent", sw=2.5):
        self.o.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" stroke-width="{sw}" '
                      f'style="fill:var({fill});stroke:var({stroke})"/>')

    def chip(self, x, y, s, size=10.5, fg="--p-accent"):
        w = 14 + len(s) * size * 0.60
        self.r(x, y, w, 22, fill=fg, rx=11, stroke=fg, op=0.11)
        self.t(x + w / 2, y + 15, s, size=size, fill=fg, fam=MONO, anchor="middle")
        return w

    def chips(self, x, y, items, gap=7, size=10.5, fg="--p-accent"):
        cx = x
        for i in items:
            cx += self.chip(cx, y, i, size, fg) + gap
        return cx

    def out(self, aria):
        return (f'<svg viewBox="0 0 {self.w} {self.h}" xmlns="http://www.w3.org/2000/svg" '
                f'role="img" aria-label="{e(aria)}">'
                + f'<rect width="{self.w}" height="{self.h}" style="fill:var(--p-bg)"/>'
                + "".join(self.o) + '</svg>')


ARIA = (f"Complete profile page for {NAME}, backend engineer in Casablanca. Shows the headline, "
        f"measured outcomes including 5,000+ daily users and CI build time cut from 15 to 4 minutes, "
        f"five projects led by TimLead, the stack grouped by category, a timeline from 2021 to 2025, "
        f"and contact links.")


def footer(s, y, fam=SANS, size=12):
    s.line(56, y, 944, y)
    s.t(56, y + 26, "  ·  ".join(LINKS), size=size, fill="--p-muted", fam=fam)


# ------------------------------------------------------------------- 01
def signature():
    s = S(1000, 1180)
    s.t(64, 104, NAME, size=58, fam=SERIF, style="italic")
    s.r(66, 122, 340, 3, fill="--p-warm", rx=1.5)
    s.t(66, 158, ROLE, size=17, w=600)
    s.t(66, 182, LOC + " · " + STATUS, size=13.5, fill="--p-muted")
    s.t(66, 212, BLURB, size=13.5, fill="--p-muted")
    s.line(660, 48, 660, 200)
    for i, (v, l) in enumerate(METRICS[:3]):
        s.t(700, 80 + i * 54, v, size=23, w=700)
        s.t(700, 100 + i * 54, l, size=11.5, fill="--p-faint")

    s.t(64, 282, "Selected work", size=16, w=700)
    s.line(64, 296, 944, 296)
    for i, (yr, n, d, tags, st, _c) in enumerate(PROJECTS):
        y = 318 + i * 92
        s.t(64, y + 22, yr, size=11.5, fill="--p-faint", fam=MONO)
        s.t(126, y + 22, n, size=16, w=700)
        s.t(126, y + 44, d, size=12.5, fill="--p-muted")
        s.chips(126, y + 56, tags, size=10)
        s.t(944, y + 22, st, size=10.5, fill="--p-ok" if _c == "ok" else
            ("--p-warm" if _c == "warm" else "--p-faint"), fam=MONO, anchor="end")
        s.line(64, y + 82, 944, y + 82)

    s.t(64, 826, "What I reach for", size=16, w=700)
    for i, (cat, items) in enumerate(STACK):
        y = 852 + i * 38
        s.t(64, y + 15, cat, size=12, fill="--p-faint", fam=MONO)
        s.chips(190, y, items, size=10)

    s.t(64, 1072, "Path", size=16, w=700)
    for i, (yr, ti, sub) in enumerate(TIMELINE):
        x = 64 + i * 178
        s.t(x, 1098, yr, size=11, fill="--p-accent", fam=MONO, w=700)
        s.t(x, 1116, ti, size=12, w=600)
        s.t(x, 1132, sub, size=10.5, fill="--p-faint")
    footer(s, 1148)
    return s.out(ARIA)


# ------------------------------------------------------------------- 02
def terminal():
    s = S(1000, 1180)
    s.r(32, 24, 936, 1130, fill="--p-surf", rx=10, stroke="--p-rule")
    for i, c in enumerate(("#ed6a5e", "#f4bf4f", "#61c554")):
        s.o.append(f'<circle cx="{58 + i * 18}" cy="50" r="5" style="fill:{c}"/>')
    s.t(118, 54, "achraf@casablanca — zsh", size=11, fill="--p-faint", fam=MONO)
    s.line(32, 68, 968, 68)

    y = 100

    def cmd(c):
        nonlocal y
        s.t(58, y, "$", size=13.5, fill="--p-ok", fam=MONO)
        s.t(76, y, c, size=13.5, fill="--p-muted", fam=MONO)
        y += 24

    def out(txt, fill="--p-text", indent=58, size=13.5):
        nonlocal y
        s.t(indent, y, txt, size=size, fill=fill, fam=MONO)
        y += 21

    cmd("whoami")
    out(NAME.lower() + " — backend engineer, rails & postgres")
    out(LOC.lower(), fill="--p-muted")
    y += 10
    cmd("cat impact.txt")
    for v, l in METRICS:
        s.t(58, y, l, size=13.5, fill="--p-muted", fam=MONO)
        s.t(300, y, v, size=13.5, fill="--p-text", fam=MONO)
        y += 21
    y += 10
    cmd("ls -l projects/")
    for yr, n, d, tags, st, c in PROJECTS:
        col = "--p-ok" if c == "ok" else ("--p-warm" if c == "warm" else "--p-faint")
        s.t(58, y, f"{yr}  ", size=13, fill="--p-faint", fam=MONO)
        s.t(110, y, n, size=13, fill="--p-text", fam=MONO)
        s.t(420, y, " · ".join(tags).lower(), size=12.5, fill="--p-muted", fam=MONO)
        s.t(944, y, st.lower(), size=12.5, fill=col, fam=MONO, anchor="end")
        y += 22
    y += 10
    cmd("stack --tree")
    for cat, items in STACK:
        s.t(58, y, "├─ " + cat.lower(), size=13, fill="--p-accent", fam=MONO)
        s.t(200, y, " ".join(items).lower(), size=12.5, fill="--p-muted", fam=MONO)
        y += 21
    y += 10
    cmd("git log --oneline --date=short")
    for yr, ti, sub in TIMELINE:
        s.t(58, y, yr, size=12.5, fill="--p-warm", fam=MONO)
        s.t(110, y, ti.lower() + "  ", size=12.5, fill="--p-text", fam=MONO)
        s.t(420, y, sub.lower(), size=12.5, fill="--p-faint", fam=MONO)
        y += 21
    y += 12
    cmd("contact")
    out(" · ".join(LINKS), fill="--p-accent", size=12.5)
    y += 4
    s.t(58, y, "$", size=13.5, fill="--p-ok", fam=MONO)
    s.r(76, y - 12, 9, 16, fill="--p-accent")
    s.o[-1] = s.o[-1].replace('<rect', '<rect class="cursor"')
    return s.out(ARIA)


# ------------------------------------------------------------------- 03
def blueprint():
    s = S(1000, 1180)
    for gx in range(0, 1001, 50):
        s.line(gx, 0, gx, 1180, stroke="--p-rule", sw=0.5)
    for gy in range(0, 1181, 50):
        s.line(0, gy, 1000, gy, stroke="--p-rule", sw=0.5)
    s.o.append(f'<text x="60" y="120" font-size="52" font-weight="800" letter-spacing="-1" '
               f'style="fill:none;stroke:var(--p-text);stroke-width:1.1;font-family:{SANS}">'
               f'{e(NAME.upper())}</text>')
    s.path("M60 140 L60 152 M540 140 L540 152 M60 146 L540 146", stroke="--p-accent", sw=1)
    s.t(300, 168, "BACKEND ENGINEER · 3 YRS", size=10.5, fill="--p-accent", fam=MONO, anchor="middle")
    s.t(600, 96, "— " + LOC.upper(), size=11, fill="--p-muted", fam=MONO)
    s.t(600, 118, "— " + STATUS.upper(), size=11, fill="--p-ok", fam=MONO)

    def panel(x, y, w, h, title, no):
        s.r(x, y, w, h, fill=None, stroke="--p-rule")
        s.r(x, y, 86, 20, fill="--p-bg")
        s.t(x + 10, y + 14, title.upper(), size=10, fill="--p-accent", fam=MONO, ls="1.2")
        s.t(x + w - 10, y + h - 10, no, size=9.5, fill="--p-faint", fam=MONO, anchor="end")

    panel(60, 200, 880, 120, "measured", "FIG.1")
    for i, (v, l) in enumerate(METRICS):
        x = 90 + i * 172
        s.t(x, 252, v, size=21, w=700, fam=MONO)
        s.t(x, 272, l.upper(), size=9.5, fill="--p-faint", fam=MONO)
        if i:
            s.line(x - 26, 216, x - 26, 304, stroke="--p-rule", dash="3 3")

    panel(60, 348, 880, 332, "assemblies", "FIG.2")
    for i, (yr, n, d, tags, st, c) in enumerate(PROJECTS):
        y = 382 + i * 60
        s.t(84, y + 16, f"{i+1:02d}", size=11, fill="--p-accent", fam=MONO)
        s.t(126, y + 16, n, size=14, w=700)
        s.t(126, y + 34, d, size=11.5, fill="--p-muted")
        s.t(916, y + 16, yr + " · " + st, size=10, fill="--p-faint", fam=MONO, anchor="end")
        if i < 4:
            s.line(84, y + 48, 916, y + 48, stroke="--p-rule", dash="2 4")

    panel(60, 708, 430, 272, "materials", "FIG.3")
    for i, (cat, items) in enumerate(STACK):
        y = 744 + i * 46
        s.t(84, y, cat.upper(), size=9.5, fill="--p-faint", fam=MONO)
        s.t(84, y + 18, " · ".join(items), size=11.5, fam=MONO)

    panel(510, 708, 430, 272, "sequence", "FIG.4")
    for i, (yr, ti, sub) in enumerate(TIMELINE):
        y = 744 + i * 46
        s.circ(534, y - 4, 4, stroke="--p-accent", sw=1.6)
        if i < 4:
            s.line(534, y, 534, y + 42, stroke="--p-rule", dash="2 3")
        s.t(556, y, yr + "  " + ti, size=11.5, fam=MONO)
        s.t(556, y + 16, sub, size=10.5, fill="--p-faint", fam=MONO)

    s.r(660, 1010, 280, 60, fill=None, stroke="--p-rule")
    s.t(672, 1032, "DRAWN BY", size=9.5, fill="--p-faint", fam=MONO)
    s.t(672, 1054, "A. B'SIBISS · CASABLANCA", size=11.5, fam=MONO)
    footer(s, 1110, fam=MONO, size=11)
    return s.out(ARIA)


# ------------------------------------------------------------------- 04
def spec():
    s = S(1000, 1210)
    s.t(56, 80, NAME, size=32, w=700)
    s.t(56, 108, ROLE.upper(), size=11.5, fill="--p-muted", fam=MONO, ls="1.1")
    s.t(56, 130, LOC.upper(), size=11.5, fill="--p-faint", fam=MONO, ls="1.1")
    s.r(56, 150, 40, 2, fill="--p-accent")
    s.t(944, 80, STATUS, size=12.5, fill="--p-ok", fam=MONO, anchor="end")

    def section(y, label):
        s.t(56, y, label.upper(), size=10, fill="--p-faint", fam=MONO, ls="1.4")
        s.line(56, y + 12, 944, y + 12, sw=1.4)
        return y + 12

    y = section(196, "measured outcomes")
    for v, l in METRICS:
        y += 34
        s.t(56, y, l, size=13, fill="--p-muted", fam=MONO)
        s.t(944, y, v, size=13, fam=MONO, anchor="end")
        s.line(56, y + 12, 944, y + 12)

    y = section(y + 60, "projects")
    for yr, n, d, tags, st, c in PROJECTS:
        y += 36
        s.t(56, y, n, size=13.5, w=600)
        s.t(330, y, d, size=12, fill="--p-muted")
        s.t(880, y, yr, size=11.5, fill="--p-faint", fam=MONO, anchor="end")
        s.t(944, y, st, size=10.5, fam=MONO, anchor="end",
            fill="--p-ok" if c == "ok" else ("--p-warm" if c == "warm" else "--p-faint"))
        s.line(56, y + 12, 944, y + 12)

    y = section(y + 60, "stack")
    for cat, items in STACK:
        y += 30
        s.t(56, y, cat, size=12.5, fill="--p-muted", fam=MONO)
        s.t(944, y, " · ".join(items), size=12.5, fam=MONO, anchor="end")
        s.line(56, y + 10, 944, y + 10)

    y = section(y + 56, "record")
    for yr, ti, sub in TIMELINE:
        y += 30
        s.t(56, y, yr, size=12.5, fill="--p-accent", fam=MONO)
        s.t(130, y, ti, size=12.5)
        s.t(944, y, sub, size=12, fill="--p-faint", fam=MONO, anchor="end")
        s.line(56, y + 10, 944, y + 10)
    footer(s, y + 48, fam=MONO, size=11.5)
    return s.out(ARIA)


# ------------------------------------------------------------------- 05
def board():
    s = S(1000, 1150)
    s.r(32, 24, 936, 1096, fill="--p-surf", rx=8, stroke="--p-rule")
    s.t(60, 68, NAME.upper(), size=22, w=700, fill="--p-warm", fam=MONO, ls="0.22em")
    s.t(940, 60, LOC.upper(), size=11, fill="--p-faint", fam=MONO, anchor="end")
    s.t(940, 80, STATUS.upper(), size=11, fill="--p-ok", fam=MONO, anchor="end")
    s.line(60, 96, 940, 96, sw=1.5)

    s.t(60, 128, "PERFORMANCE", size=10.5, fill="--p-faint", fam=MONO, ls="1.4")
    for i, (v, l) in enumerate(METRICS):
        x = 60 + i * 178
        s.r(x, 142, 162, 58, fill="--p-bg", rx=4, stroke="--p-rule")
        s.t(x + 14, 170, v, size=18, w=700, fam=MONO)
        s.t(x + 14, 188, l.upper(), size=9, fill="--p-faint", fam=MONO)

    s.t(60, 244, "DEPARTURES", size=10.5, fill="--p-faint", fam=MONO, ls="1.4")
    cols = [("YEAR", 60), ("PROJECT", 150), ("STACK", 480), ("STATUS", 940)]
    for c, x in cols:
        s.t(x, 272, c, size=10, fill="--p-faint", fam=MONO,
            anchor="end" if c == "STATUS" else "start")
    s.line(60, 282, 940, 282)
    for i, (yr, n, d, tags, st, c) in enumerate(PROJECTS):
        y = 312 + i * 62
        col = "--p-ok" if c == "ok" else ("--p-warm" if c == "warm" else "--p-faint")
        s.t(60, y, yr, size=13.5, fill="--p-muted", fam=MONO)
        s.t(150, y, n.upper(), size=14.5, fam=MONO)
        s.t(150, y + 20, d, size=11, fill="--p-faint")
        s.t(480, y, " · ".join(tags).upper(), size=12, fill="--p-muted", fam=MONO)
        s.t(940, y, st, size=13, fill=col, fam=MONO, anchor="end")
        s.line(60, y + 36, 940, y + 36, stroke="--p-rule")

    s.t(60, 666, "SERVICES", size=10.5, fill="--p-faint", fam=MONO, ls="1.4")
    s.line(60, 676, 940, 676)
    for i, (cat, items) in enumerate(STACK):
        y = 706 + i * 36
        s.t(60, y, cat.upper(), size=12, fill="--p-warm", fam=MONO)
        s.t(260, y, "  ·  ".join(items).upper(), size=12, fill="--p-muted", fam=MONO)

    s.t(60, 920, "SCHEDULE", size=10.5, fill="--p-faint", fam=MONO, ls="1.4")
    s.line(60, 930, 940, 930)
    for i, (yr, ti, sub) in enumerate(TIMELINE):
        y = 960 + i * 32
        s.t(60, y, yr, size=12.5, fill="--p-accent", fam=MONO)
        s.t(150, y, ti.upper(), size=12.5, fam=MONO)
        s.t(940, y, sub.upper(), size=11.5, fill="--p-faint", fam=MONO, anchor="end")
    s.line(60, 1140 - 36, 940, 1140 - 36)
    s.t(60, 1128, "  ·  ".join(LINKS), size=11.5, fill="--p-muted", fam=MONO)
    return s.out(ARIA)


# ------------------------------------------------------------------- 06
def routemap():
    s = S(1000, 1180)
    for gx in range(500, 1001, 72):
        s.line(gx, 0, gx, 420, stroke="--p-rule", sw=0.7)
    for gy in range(40, 421, 72):
        s.line(490, gy, 1000, gy, stroke="--p-rule", sw=0.7)
    d = "M548 372 L628 320 L700 338 L784 236 L862 268 L938 142"
    s.path(d, stroke="--p-accent", sw=2.5)
    s.path(d, stroke="--p-ok", sw=2.5, cls="flow")
    for cx, cy in ((548, 372), (700, 338), (784, 236), (938, 142)):
        s.circ(cx, cy, 5)
    s.t(536, 396, "DEPOT", size=10, fill="--p-faint", fam=MONO)

    s.t(56, 92, NAME, size=36, w=700)
    s.t(56, 124, ROLE, size=15, fill="--p-muted")
    s.r(56, 148, 40, 2, fill="--p-ok")
    s.t(56, 196, "−30% travel", size=30, w=700)
    s.t(56, 220, "ROUTING FOR FIELD TECHNICIANS · TIMLEAD", size=11, fill="--p-faint", fam=MONO)
    s.t(56, 258, LOC + " · " + STATUS, size=12.5, fill="--p-muted")
    for i, (v, l) in enumerate(METRICS[:4]):
        y = 300 + i * 30
        s.t(56, y, v, size=14, w=700, fam=MONO)
        s.t(190, y, l, size=12, fill="--p-faint")

    s.t(56, 480, "Waypoints", size=16, w=700)
    s.line(56, 494, 944, 494)
    for i, (yr, n, dsc, tags, st, c) in enumerate(PROJECTS):
        y = 526 + i * 74
        s.circ(70, y - 5, 5)
        if i < 4:
            s.line(70, y + 1, 70, y + 68, stroke="--p-rule", dash="3 4")
        s.t(100, y, n, size=15, w=700)
        s.t(100, y + 20, dsc, size=12, fill="--p-muted")
        s.chips(100, y + 32, tags, size=10)
        s.t(944, y, yr + " · " + st, size=10.5, fam=MONO, anchor="end",
            fill="--p-ok" if c == "ok" else ("--p-warm" if c == "warm" else "--p-faint"))

    s.t(56, 912, "Legend", size=16, w=700)
    s.line(56, 926, 944, 926)
    for i, (cat, items) in enumerate(STACK):
        y = 954 + i * 32
        s.r(56, y - 9, 10, 10, fill="--p-accent", rx=2)
        s.t(78, y, cat, size=12, fam=MONO, fill="--p-muted")
        s.t(200, y, " · ".join(items), size=12, fam=MONO)
    s.t(56, 1140, " · ".join(LINKS), size=11.5, fill="--p-muted", fam=MONO)
    s.line(56, 1114, 944, 1114)
    return s.out(ARIA)


# ------------------------------------------------------------------- 07
def slab():
    s = S(1000, 1150)
    s.r(0, 0, 14, 1150, fill="--p-warm")
    s.t(60, 118, "ACHRAF", size=76, w=800, ls="-3")
    s.t(60, 192, "B'SIBISS", size=76, w=800, ls="-3", fill="--p-muted")
    s.t(60, 228, ROLE.upper(), size=12, fill="--p-faint", fam=MONO, ls="0.16em")
    s.t(944, 118, LOC.upper(), size=11.5, fill="--p-faint", fam=MONO, anchor="end")
    s.t(944, 142, STATUS.upper(), size=11.5, fill="--p-ok", fam=MONO, anchor="end")

    s.line(60, 272, 944, 272, sw=2)
    for i, (v, l) in enumerate(METRICS):
        x = 60 + i * 178
        s.t(x, 324, v, size=26, w=800)
        s.t(x, 346, l.upper(), size=10, fill="--p-faint", fam=MONO)

    s.line(60, 390, 944, 390, sw=2)
    s.t(60, 436, "WORK", size=15, w=800, ls="0.2em")
    for i, (yr, n, d, tags, st, c) in enumerate(PROJECTS):
        y = 480 + i * 74
        s.t(60, y, n.upper(), size=26, w=800, ls="-0.5")
        s.t(60, y + 24, d, size=12.5, fill="--p-muted")
        s.t(944, y, yr, size=12, fill="--p-faint", fam=MONO, anchor="end")
        s.t(944, y + 20, st, size=10.5, fam=MONO, anchor="end",
            fill="--p-ok" if c == "ok" else ("--p-warm" if c == "warm" else "--p-faint"))

    s.line(60, 854, 944, 854, sw=2)
    s.t(60, 896, "STACK", size=15, w=800, ls="0.2em")
    for i, (cat, items) in enumerate(STACK):
        y = 930 + i * 30
        s.t(60, y, cat.upper(), size=11.5, fill="--p-warm", fam=MONO)
        s.t(230, y, "  ".join(items).upper(), size=11.5, fill="--p-muted", fam=MONO)

    s.line(60, 1090, 944, 1090, sw=2)
    s.t(60, 1124, "  ·  ".join(LINKS).upper(), size=11, fill="--p-faint", fam=MONO)
    return s.out(ARIA)


# ------------------------------------------------------------------- 08
def stream():
    s = S(1000, 1200)
    s.t(56, 72, NAME, size=28, w=700)
    s.t(56, 96, "BACKEND ENGINEER · EVENT-DRIVEN SYSTEMS · " + LOC.upper(),
        size=11, fill="--p-faint", fam=MONO, ls="0.1em")
    s.t(944, 72, STATUS, size=12, fill="--p-ok", fam=MONO, anchor="end")

    s.line(56, 128, 944, 128, sw=2)
    s.line(56, 128, 944, 128, stroke="--p-accent", sw=2, cls="flow")
    for i, (v, l) in enumerate(METRICS):
        x = 110 + i * 190
        s.circ(x, 128, 5)
        s.t(x, 110, v, size=14, w=700, anchor="middle", fam=MONO)
        s.t(x, 154, l, size=10.5, fill="--p-faint", anchor="middle", fam=MONO)

    events = [("2023-08", "service.launched", "TimLead — modular Rails monolith, empty repo to 5,000+ users", "ok"),
              ("2024-01", "ci.optimised", "pipeline reworked — 15 min → 4 min", "ok"),
              ("2024-06", "route.optimised", "PostGIS + pgRouting — technician travel −30%", "ok"),
              ("2024-11", "workflow.automated", "no-code engine on Rails Event Store + Sidekiq", "ok"),
              ("2025-02", "project.shipped", "F1 Race Predictor — Hotwire over FastAPI", "ok"),
              ("2025-07", "project.started", "Agentic RAG for F1 — LangGraph", "warm"),
              ("2025-09", "degree.enrolled", "MSc Big Data & Cloud — ENSET", "faint")]
    s.t(56, 212, "EVENT LOG", size=10, fill="--p-faint", fam=MONO, ls="1.4")
    s.line(56, 224, 944, 224)
    for i, (ts, ev, msg, c) in enumerate(events):
        y = 256 + i * 54
        col = "--p-ok" if c == "ok" else ("--p-warm" if c == "warm" else "--p-faint")
        s.line(96, y - 18, 96, y + 36, stroke="--p-rule")
        s.circ(96, y - 4, 5, stroke=col)
        s.t(56, y, ts, size=10.5, fill="--p-faint", fam=MONO, anchor="end")
        s.t(126, y, ev, size=13.5, fam=MONO, fill="--p-accent")
        s.t(126, y + 20, msg, size=12, fill="--p-muted")

    s.t(56, 672, "TOPICS EMITTED", size=10, fill="--p-faint", fam=MONO, ls="1.4")
    s.line(56, 684, 944, 684)
    for i, (cat, items) in enumerate(STACK):
        y = 712 + i * 36
        s.t(56, y, cat.lower() + ".*", size=12, fill="--p-warm", fam=MONO)
        s.chips(220, y - 15, items, size=10)

    s.t(56, 926, "SUBSCRIBERS", size=10, fill="--p-faint", fam=MONO, ls="1.4")
    s.line(56, 938, 944, 938)
    for i, (yr, ti, sub) in enumerate(TIMELINE):
        y = 968 + i * 34
        s.t(56, y, yr, size=12, fill="--p-accent", fam=MONO)
        s.t(130, y, ti, size=12.5)
        s.t(944, y, sub, size=11.5, fill="--p-faint", fam=MONO, anchor="end")
    s.line(56, 1160, 944, 1160)
    s.t(56, 1186, " · ".join(LINKS), size=11.5, fill="--p-muted", fam=MONO)
    return s.out(ARIA)


DIRECTIONS = [
    (1, "Signature", "Your name drawn by hand, then the evidence. Personal first — warm without being soft.",
     ["personal", "currently live", "serif display"], signature),
    (2, "Terminal", "The whole profile as one shell session. Reads instantly to engineers; every section is a command.",
     ["engineer-native", "dense", "animated cursor"], terminal),
    (3, "Blueprint", "A technical drawing: outline type, dimension lines, numbered figure panels, a title block.",
     ["systems-minded", "unusual", "highest effort"], blueprint),
    (4, "Spec sheet", "No persuasion — ruled rows, aligned figures, nothing decorative. The most senior-reading option.",
     ["evidence-first", "quiet", "tabular figures"], spec),
    (5, "Departure board", "Projects as departures with live status. Playful, but still a dense readable index.",
     ["memorable", "status colour", "project-led"], board),
    (6, "Route map", "Opens with the thing few others have: an optimised technician route. Projects become waypoints.",
     ["differentiating", "animated route", "niche-forward"], routemap),
    (7, "Slab", "Type at full volume, one accent edge, nothing else. Most confident, least decorated.",
     ["bold", "typographic", "no illustration"], slab),
    (8, "Event stream", "Your career as the events it emitted, with timestamps. Mirrors the architecture you built.",
     ["architecture-led", "animated flow", "distinctive"], stream),
]
