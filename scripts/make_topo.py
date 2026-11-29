#!/usr/bin/env python3
"""Generate the seamless topographic contour tiles used as page backgrounds.
usage: make_topo.py OUT_DIR   (needs numpy and scikit-image; only run when changing the art)
Writes topo-dark.svg (cream lines for dark pages) and topo-light.svg (green lines for
light pages). The height field is a sum of waves with whole-number frequencies, so
the tile repeats with no seams."""
import os, sys
import numpy as np
from skimage.measure import find_contours, approximate_polygon

SIZE, GRID, PAD, SEED, LEVELS = 1200, 480, 12, 36, 20
rng = np.random.default_rng(SEED)
waves = []
for kx in range(-8, 9):
    for ky in range(-8, 9):
        k = (kx * kx + ky * ky) ** 0.5
        if 0 < k <= 8:
            waves.append((kx, ky, rng.normal() / k ** 1.8, rng.uniform(0, 2 * np.pi)))

step = SIZE / GRID
coords = (np.arange(-PAD, GRID + PAD + 1)) * step
X, Y = np.meshgrid(coords, coords)
Z = sum(a * np.cos(2 * np.pi * (kx * X + ky * Y) / SIZE + p) for kx, ky, a, p in waves)
levels = np.linspace(Z.min(), Z.max(), LEVELS + 2)[1:-1]

paths = []
for i, lv in enumerate(levels):
    for c in find_contours(Z, lv):
        c = approximate_polygon(c, tolerance=0.35)
        if len(c) < 3:
            continue
        pts = [((col - PAD) * step, (row - PAD) * step) for row, col in c]
        d = "M" + " ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        paths.append((d, i % 5 == 0))  # every fifth line is an index contour, drawn heavier

def svg(color, alpha, heavy_alpha):
    thin = "".join(d for d, h in paths if not h)
    thick = "".join(d for d, h in paths if h)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">'
            f'<g fill="none" stroke="{color}" stroke-linejoin="round">'
            f'<path stroke-opacity="{alpha}" stroke-width="1" d="{thin}"/>'
            f'<path stroke-opacity="{heavy_alpha}" stroke-width="1.6" d="{thick}"/></g></svg>\n')

out = sys.argv[1]
open(os.path.join(out, "topo-dark.svg"), "w").write(svg("#F3EEE0", 0.07, 0.11))
open(os.path.join(out, "topo-light.svg"), "w").write(svg("#14271E", 0.07, 0.11))
print(len(paths), "contours")
