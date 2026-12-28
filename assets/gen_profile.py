#!/usr/bin/env python3
"""Generate the profile header: Slab typography over a spec-sheet metrics band."""

from gen_directions import NAME, ROLE, LOC, STATUS, METRICS, S, MONO, SANS

SANS_STACK = ("ui-sans-serif,-apple-system,BlinkMacSystemFont,'Segoe UI',"
              "Helvetica,Arial,sans-serif")
MONO_STACK = ("ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,"
              "'Liberation Mono',monospace")

W, H = 1000, 410

THEMES = {
    "dark":  dict(bg="#0d1117", text="#e6edf3", muted="#8b949e", faint="#6e7681",
                  rule="#30363d", edge="#f0883e", ok="#3fb950"),
    "light": dict(bg="#ffffff", text="#1f2328", muted="#6a737d", faint="#8c959f",
                  rule="#d0d7de", edge="#bc4c00", ok="#1a7f37"),
}


def build(t):
    s = S(W, H)
    # accent edge — the one piece of colour
    s.r(0, 0, 13, H, fill="--edge")

    s.t(60, 120, "ACHRAF", size=78, w=800, ls="-3", fill="--text")
    s.t(60, 196, "B'SIBISS", size=78, w=800, ls="-3", fill="--muted")
    s.t(63, 234, ROLE.upper(), size=12, fill="--faint", fam=MONO, ls="0.17em")

    s.t(944, 120, LOC.upper(), size=11.5, fill="--faint", fam=MONO, anchor="end")
    s.t(944, 146, STATUS.upper(), size=11.5, fill="--ok", fam=MONO, anchor="end")

    # spec-sheet band
    s.line(60, 282, 944, 282, stroke="--text", sw=2)
    s.t(60, 306, "MEASURED OUTCOMES", size=10, fill="--faint", fam=MONO, ls="1.5")

    step = 884 / 5
    for i, (v, l) in enumerate(METRICS):
        x = 60 + i * step
        s.t(x, 348, v, size=25, w=800, fill="--text")
        s.t(x, 370, l.upper(), size=9.5, fill="--faint", fam=MONO, ls="0.08em")
        if i:
            s.line(x - 18, 320, x - 18, 380, stroke="--rule")
    s.line(60, 396, 944, 396, stroke="--rule")

    svg = s.out(
        f"{NAME}, backend engineer in Casablanca, open to senior backend roles. "
        f"Measured outcomes: 5,000+ daily users, CI build time cut from 15 to 4 minutes, "
        f"feature development time down 50%, technician travel down 30%, 99% availability."
    )
    # resolve token names to literal colours — the shared builder emits both
    # bare (--text) and p-prefixed (--p-bg) defaults, so cover each form.
    for k, v in t.items():
        svg = svg.replace(f"var(--{k})", v).replace(f"var(--p-{k})", v)
    # font stacks live in the preview page's CSS; a standalone SVG needs them inline
    svg = svg.replace("var(--sans)", SANS_STACK).replace("var(--mono)", MONO_STACK)
    return svg


if __name__ == "__main__":
    for name, t in THEMES.items():
        path = f"assets/slab-{name}.svg"
        with open(path, "w") as f:
            f.write(build(t))
        print("wrote", path)
