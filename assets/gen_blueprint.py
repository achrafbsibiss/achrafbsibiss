#!/usr/bin/env python3
"""Export Blueprint (direction 03) as standalone profile artwork.

Same renderer that produced the preview — only the colour tokens and font
stacks are resolved to literals, because a standalone SVG on GitHub has no
CSS context to read custom properties from.
"""

import re
from gen_directions import blueprint

SANS_STACK = ("ui-sans-serif,-apple-system,BlinkMacSystemFont,'Segoe UI',"
              "Helvetica,Arial,sans-serif")
MONO_STACK = ("ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,"
              "'Liberation Mono',monospace")

THEMES = {
    "dark": {
        "p-bg": "#0d1117", "p-surf": "#161b22", "p-rule": "#30363d",
        "p-text": "#e6edf3", "p-muted": "#8b949e", "p-faint": "#6e7681",
        "p-accent": "#58a6ff", "p-ok": "#3fb950", "p-warm": "#f0883e",
    },
    "light": {
        "p-bg": "#ffffff", "p-surf": "#f6f8fa", "p-rule": "#d0d7de",
        "p-text": "#1f2328", "p-muted": "#57606a", "p-faint": "#8c959f",
        "p-accent": "#0969da", "p-ok": "#1a7f37", "p-warm": "#bc4c00",
    },
}


def export(theme):
    svg = blueprint()
    for token, colour in THEMES[theme].items():
        svg = svg.replace(f"var(--{token})", colour)
    svg = svg.replace("var(--sans)", SANS_STACK).replace("var(--mono)", MONO_STACK)

    leftover = re.findall(r"var\(--[a-z-]+\)", svg)
    if leftover:
        raise SystemExit(f"unresolved tokens in {theme}: {sorted(set(leftover))}")
    return svg


if __name__ == "__main__":
    for theme in THEMES:
        path = f"assets/blueprint-{theme}.svg"
        with open(path, "w") as f:
            f.write(export(theme))
        print("wrote", path)
