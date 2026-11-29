#!/usr/bin/env python3
"""Recolor an upstream MiroTalk stylesheet to the Troop 36 palette.

usage: recolor_css.py IN.css OUT.css [--append EXTRA.css]

Blue accent colors (hue 185-245) become Troop 36 gold, keeping their lightness and
alpha; dark blue-gray backgrounds become forest-green tinted. Reds, greens, ambers
and grays are left alone. Anything not matched stays exactly as upstream, so a
newer upstream stylesheet still works; it just may keep some new blues.
"""
import colorsys, re, sys

GOLD_HUE, GOLD_SAT_MAX = 40 / 360, 0.68
GREEN_HUE, GREEN_SAT = 152 / 360, 0.32

def remap(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    deg = h * 360
    if 185 <= deg <= 245 and s >= 0.3 and 0.12 <= l <= 0.9:
        h, s = GOLD_HUE, min(s, GOLD_SAT_MAX)
    elif 190 <= deg <= 260 and s < 0.5 and l < 0.3:
        h, s = GREEN_HUE, min(max(s, 0.18), GREEN_SAT)
    else:
        return None
    r2, g2, b2 = colorsys.hls_to_rgb(h, l, s)
    return round(r2 * 255), round(g2 * 255), round(b2 * 255)

def hex_sub(m):
    h = m.group(1)
    full = "".join(c * 2 for c in h) if len(h) == 3 else h
    new = remap(*(int(full[i:i + 2], 16) for i in (0, 2, 4)))
    return m.group(0) if new is None else "#%02x%02x%02x" % new

def rgb_sub(m):
    new = remap(int(m.group(2)), int(m.group(3)), int(m.group(4)))
    if new is None:
        return m.group(0)
    return f"{m.group(1)}({new[0]}, {new[1]}, {new[2]}"

src, dst = sys.argv[1], sys.argv[2]
css = open(src).read()
css = re.sub(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b(?![0-9a-fA-F])", hex_sub, css)
css = re.sub(r"(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", rgb_sub, css)
if "--append" in sys.argv:
    css += "\n/* ---- Troop 36 overrides ---- */\n" + open(sys.argv[sys.argv.index("--append") + 1]).read()
open(dst, "w").write(css)
