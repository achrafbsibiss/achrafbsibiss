#!/usr/bin/env python3
"""Generate dark/light schema diagrams for the profile README.

Produces: architecture-{theme}.svg, stack-{theme}.svg, timeline-{theme}.svg
Text in the README stays minimal; these carry the detail.
"""

THEMES = {
    "dark": dict(
        bg="#0d1117", panel="#161b22", panel2="#0f141b", line="#30363d",
        title="#e6edf3", body="#8b949e", label="#6e7681",
        accent="#58a6ff", accent2="#3fb950", accent3="#f0883e",
        chip_fg="#79c0ff", chip_br="#1f6feb", arrow="#484f58",
    ),
    "light": dict(
        bg="#ffffff", panel="#f6f8fa", panel2="#ffffff", line="#d0d7de",
        title="#1f2328", body="#57606a", label="#656d76",
        accent="#0969da", accent2="#1a7f37", accent3="#bc4c00",
        chip_fg="#0969da", chip_br="#0969da", arrow="#8c959f",
    ),
}

FONT = "ui-sans-serif,-apple-system,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def chip_w(text, size=11):
    return 16 + len(text) * size * 0.60


class Draw:
    def __init__(self, t):
        self.t = t
        self.o = []

    def rect(self, x, y, w, h, r=10, fill=None, stroke=None, sw=1, dash=None, op=None):
        a = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}"'
        a += f' fill="{fill or "none"}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if op is not None:
            a += f' fill-opacity="{op}"'
        self.o.append(a + '/>')

    def text(self, x, y, s, size=13, weight="400", fill=None, anchor="start",
             family=FONT, ls=None):
        a = (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}"'
             f' font-weight="{weight}" fill="{fill or self.t["body"]}" text-anchor="{anchor}"')
        if ls:
            a += f' letter-spacing="{ls}"'
        self.o.append(a + f'>{esc(s)}</text>')

    def chip(self, x, y, s, size=11):
        w = chip_w(s, size)
        self.rect(x, y, w, 24, r=12, fill=self.t["chip_br"], stroke=self.t["chip_br"], op=0.10)
        self.o[-1] = self.o[-1].replace('/>', ' stroke-opacity="0.32"/>')
        self.text(x + w / 2, y + 16, s, size=size, fill=self.t["chip_fg"],
                  anchor="middle", family=MONO)
        return w

    def chiprow(self, x, y, items, gap=8, size=11):
        cx = x
        for it in items:
            cx += self.chip(cx, y, it, size) + gap
        return cx - gap - x

    def arrow(self, x1, y1, x2, y2, dash=None, label=None):
        a = (f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" fill="none"'
             f' stroke="{self.t["arrow"]}" stroke-width="1.5" marker-end="url(#ah)"')
        if dash:
            a += f' stroke-dasharray="{dash}"'
        self.o.append(a + '/>')
        if label:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            self.text(mx + 8, my + 4, label, size=10.5, fill=self.t["label"], family=MONO)

    def svg(self, w, h, aria):
        head = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"'
            f' viewBox="0 0 {w} {h}" role="img" aria-label="{esc(aria)}">',
            '  <defs>',
            f'    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6"'
            f' markerHeight="6" orient="auto-start-reverse">',
            f'      <path d="M0 0 L10 5 L0 10 z" fill="{self.t["arrow"]}"/>',
            '    </marker>',
            '  </defs>',
            f'  <rect width="{w}" height="{h}" fill="{self.t["bg"]}"/>',
        ]
        return "\n".join(head + ["  " + x for x in self.o] + ['</svg>']) + "\n"


# ---------------------------------------------------------------- architecture
def architecture(t):
    d = Draw(t)
    W, H = 1000, 560

    d.text(40, 38, "HOW THE PLATFORM FITS TOGETHER", size=10.5, weight="700",
           fill=t["label"], ls="1.4")

    # --- clients
    for x, title, sub in ((60, "Field technician", "PWA, works offline"),
                          (560, "Dispatcher", "Hotwire web app")):
        d.rect(x, 56, 380, 66, fill=t["panel"], stroke=t["line"])
        d.rect(x, 56, 3, 66, r=1.5, fill=t["accent3"])
        d.text(x + 20, 82, title, size=15, weight="700", fill=t["title"])
        d.text(x + 20, 103, sub, size=12, fill=t["body"])

    d.arrow(250, 126, 250, 166)
    d.arrow(750, 126, 750, 166)

    # --- application
    d.rect(60, 170, 880, 168, fill=t["panel"], stroke=t["line"])
    d.text(80, 200, "Rails 7", size=17, weight="700", fill=t["title"])
    d.text(142, 200, "modular monolith", size=13, fill=t["body"])
    d.rect(80, 210, 56, 3, r=1.5, fill=t["accent"])

    d.chiprow(80, 230, ["Hotwire · Turbo · Stimulus", "REST API", "JWT / OAuth"])
    d.chiprow(80, 266, ["RBAC · Okta SSO", "Stripe billing", "Action Cable"])
    d.text(80, 322, "A templating engine over the monolith — new features configured, not hand-written",
           size=12, fill=t["label"])

    d.arrow(250, 342, 250, 386)
    d.arrow(750, 342, 750, 386)

    # --- data + async
    d.rect(60, 390, 420, 124, fill=t["panel2"], stroke=t["line"])
    d.rect(60, 390, 3, 124, r=1.5, fill=t["accent2"])
    d.text(82, 418, "Data", size=14, weight="700", fill=t["title"])
    d.chiprow(82, 432, ["PostgreSQL", "Redis"])
    d.chiprow(82, 464, ["PostGIS", "pgRouting", "Elasticsearch"])
    d.text(82, 504, "routing cut technician travel by 30%", size=11, fill=t["label"], family=MONO)

    d.rect(520, 390, 420, 124, fill=t["panel2"], stroke=t["line"])
    d.rect(520, 390, 3, 124, r=1.5, fill=t["accent2"])
    d.text(542, 418, "Async & events", size=14, weight="700", fill=t["title"])
    d.chiprow(542, 432, ["Sidekiq", "Rails Event Store"])
    d.chiprow(542, 464, ["no-code automation engine"])
    d.text(542, 504, "workflows change without a deploy", size=11, fill=t["label"], family=MONO)

    # realtime return path
    d.o.append(f'<path d="M944 254 L972 254 L972 89 L944 89" fill="none"'
               f' stroke="{t["arrow"]}" stroke-width="1.5" stroke-dasharray="4 4"'
               f' marker-end="url(#ah)"/>')
    d.text(968, 176, "live updates", size=10, fill=t["label"], family=MONO, anchor="end")

    # footer strip
    d.rect(60, 528, 880, 1, r=0, fill=t["line"])
    d.text(60, 552, "Docker · Kamal · GitHub Actions · Nginx · AWS / GCP   ——   OpenTelemetry · Sentry   ——   99% availability",
           size=11.5, fill=t["label"], family=MONO)

    return d.svg(W, H, "Architecture of the TimLead platform: offline-first PWA and Hotwire web clients "
                       "talk to a modular Rails 7 monolith, which reads Postgres with PostGIS and Redis "
                       "and runs async work on Sidekiq and Rails Event Store, with live updates pushed "
                       "back over Action Cable.")


# ----------------------------------------------------------------------- stack
def stack(t):
    d = Draw(t)
    W, H = 1000, 300

    d.text(40, 38, "WHAT I REACH FOR", size=10.5, weight="700", fill=t["label"], ls="1.4")

    cols = [
        ("Languages", ["Ruby", "Python", "Java", "JavaScript", "Dart"]),
        ("Backend", ["Rails 7", "Sidekiq", "REST", "WebSockets"]),
        ("Data", ["PostgreSQL", "PostGIS", "Redis", "Elasticsearch"]),
        ("Infra", ["Docker", "Kubernetes", "Kamal", "GH Actions"]),
        ("Agents", ["LangGraph", "LLM APIs", "MCP"]),
    ]
    cw, gap = 176, 10
    for i, (head, items) in enumerate(cols):
        x = 40 + i * (cw + gap)
        d.rect(x, 56, cw, 212, fill=t["panel"], stroke=t["line"])
        d.rect(x + 16, 56, 40, 3, r=1.5, fill=t["accent"])
        d.text(x + 16, 86, head, size=13, weight="700", fill=t["title"])
        for j, it in enumerate(items):
            d.chip(x + 16, 104 + j * 32, it, size=10.5)

    d.text(40, 292, "Tested with RSpec, FactoryBot, Capybara · linted with RuboCop · scanned with Brakeman",
           size=11.5, fill=t["label"], family=MONO)
    return d.svg(W, H, "Stack by category: languages Ruby, Python, Java, JavaScript, Dart; "
                       "backend Rails 7, Sidekiq, REST, WebSockets; data PostgreSQL, PostGIS, Redis, "
                       "Elasticsearch; infra Docker, Kubernetes, Kamal, GitHub Actions; "
                       "agents LangGraph, LLM APIs, MCP.")


# -------------------------------------------------------------------- timeline
def timeline(t):
    d = Draw(t)
    W, H = 1000, 230

    d.text(40, 38, "THE PATH SO FAR", size=10.5, weight="700", fill=t["label"], ls="1.4")

    y = 112
    d.rect(60, y, 880, 2, r=1, fill=t["line"])

    stops = [
        ("2021", "DUT, Web & CS", "EWA École du Digital", t["label"]),
        ("2023", "Backend developer", "Humaneo / Mibtech", t["accent3"]),
        ("2023", "Founding engineer", "TimLead — present", t["accent2"]),
        ("2024", "BSc, Web & Software Dev", "Sorbonne Université", t["label"]),
        ("2025", "MSc, Big Data & Cloud", "ENSET — in progress", t["accent"]),
    ]
    step = 880 / (len(stops) - 1)
    for i, (yr, title, sub, col) in enumerate(stops):
        x = 60 + i * step
        up = i % 2 == 0
        d.o.append(f'<circle cx="{x:.1f}" cy="{y+1}" r="6" fill="{t["bg"]}" '
                   f'stroke="{col}" stroke-width="2.5"/>')
        ty = y - 56 if up else y + 44
        anchor = "middle"
        if i == 0:
            anchor, x_t = "start", x - 6
        elif i == len(stops) - 1:
            anchor, x_t = "end", x + 6
        else:
            x_t = x
        d.text(x_t, ty, yr, size=11, weight="700", fill=col, anchor=anchor, family=MONO)
        d.text(x_t, ty + 20, title, size=13, weight="700", fill=t["title"], anchor=anchor)
        d.text(x_t, ty + 38, sub, size=11.5, fill=t["body"], anchor=anchor)

    return d.svg(W, H, "Timeline: 2021 DUT in Web and Computer Science at EWA; 2023 backend developer "
                       "at Humaneo/Mibtech; 2023 founding engineer at TimLead to present; 2024 bachelor's "
                       "at Sorbonne Université; 2025 master's in Big Data and Cloud at ENSET, in progress.")


if __name__ == "__main__":
    for name, fn in (("architecture", architecture), ("stack", stack), ("timeline", timeline)):
        for theme, t in THEMES.items():
            path = f"{name}-{theme}.svg"
            with open(path, "w") as f:
                f.write(fn(t))
            print("wrote", path)
