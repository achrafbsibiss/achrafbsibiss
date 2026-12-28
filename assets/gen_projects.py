#!/usr/bin/env python3
"""Generate dark/light project cards for the profile README."""

THEMES = {
    "dark":  dict(bg="#0d1117", card="#161b22", line="#30363d", title="#e6edf3",
                  body="#8b949e", label="#6e7681", tag_bg="#1f6feb", tag_fg="#79c0ff",
                  accent="#58a6ff"),
    "light": dict(bg="#ffffff", card="#f6f8fa", line="#d0d7de", title="#1f2328",
                  body="#57606a", label="#656d76", tag_bg="#0969da", tag_fg="#0969da",
                  accent="#0969da"),
}

CARDS = [
    dict(label="PRODUCTION", title="TimLead",
         body=["Field-operations SaaS. Modular Rails", "monolith, built from an empty repo", "to 5,000+ daily users."],
         tags=["Rails 7", "PostGIS", "Sidekiq"]),
    dict(label="SIDE PROJECT", title="F1 Race Predictor",
         body=["Rails 7.2 + Hotwire front end over", "a Python FastAPI model service", "that predicts race outcomes."],
         tags=["Hotwire", "FastAPI"]),
    dict(label="SIDE PROJECT", title="Agentic RAG for F1",
         body=["LangGraph system that breaks a", "multi-hop question apart and", "answers each piece in order."],
         tags=["LangGraph", "LLM APIs"]),
]

W, H = 1000, 250
PAD, GAP = 20, 20
CW = (W - 2 * PAD - 2 * GAP) / 3
CH = H - 2 * PAD

FONT = "ui-sans-serif,-apple-system,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(theme_name):
    t = THEMES[theme_name]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-label="Three projects: TimLead, F1 Race Predictor, Agentic RAG for Formula 1">',
        f'  <rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
    ]

    for i, c in enumerate(CARDS):
        x = PAD + i * (CW + GAP)
        delay = 0.15 * i
        out.append(f'  <g opacity="0">')
        out.append(f'    <animate attributeName="opacity" from="0" to="1" dur="0.7s" '
                   f'begin="{delay:.2f}s" fill="freeze"/>')
        # card
        out.append(f'    <rect x="{x:.1f}" y="{PAD}" width="{CW:.1f}" height="{CH}" rx="10" '
                   f'fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1"/>')
        # accent top edge
        out.append(f'    <rect x="{x+16:.1f}" y="{PAD}" width="0" height="3" rx="1.5" fill="{t["accent"]}">'
                   f'<animate attributeName="width" from="0" to="56" dur="0.6s" '
                   f'begin="{delay+0.4:.2f}s" fill="freeze"/></rect>')
        tx = x + 20
        out.append(f'    <text x="{tx:.1f}" y="{PAD+36}" font-family="{FONT}" font-size="10" '
                   f'font-weight="700" letter-spacing="1.2" fill="{t["label"]}">{esc(c["label"])}</text>')
        out.append(f'    <text x="{tx:.1f}" y="{PAD+66}" font-family="{FONT}" font-size="19" '
                   f'font-weight="700" fill="{t["title"]}">{esc(c["title"])}</text>')
        for j, line in enumerate(c["body"]):
            out.append(f'    <text x="{tx:.1f}" y="{PAD+96+j*19}" font-family="{FONT}" font-size="13" '
                       f'fill="{t["body"]}">{esc(line)}</text>')
        # tags
        tagx = tx
        for tag in c["tags"]:
            tw = 9 + len(tag) * 6.6
            out.append(f'    <rect x="{tagx:.1f}" y="{PAD+CH-48:.1f}" width="{tw:.1f}" height="22" rx="11" '
                       f'fill="{t["tag_bg"]}" fill-opacity="0.12" stroke="{t["tag_bg"]}" stroke-opacity="0.3"/>')
            out.append(f'    <text x="{tagx+tw/2:.1f}" y="{PAD+CH-33:.1f}" font-family="{MONO}" font-size="10.5" '
                       f'text-anchor="middle" fill="{t["tag_fg"]}">{esc(tag)}</text>')
            tagx += tw + 7
        out.append('  </g>')

    out.append('</svg>')
    return "\n".join(out) + "\n"


for name in THEMES:
    with open(f"projects-{name}.svg", "w") as f:
        f.write(build(name))
    print(f"wrote projects-{name}.svg")
