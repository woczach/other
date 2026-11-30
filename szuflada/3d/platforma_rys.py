#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dolna brama (Wspornik) - widok z gory: plyta, sciany, 4 x M5 do blatu."""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

sys.path.insert(0, "/home/p/git/other/szuflada/3d")
from parametry3d import P

p = P["platforma"]
x0, x1 = p["x"]
y0, y1 = p["y"]
w = p["sciana"]
R = p["sruby"] / 2
cx = (x0 + x1) / 2

fig, ax = plt.subplots(figsize=(9.5, 7.2), dpi=130)
ax.set_aspect("equal")

ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor="#f1e3bd",
                       edgecolor="#222", lw=1.4, zorder=2))
for yy in (y0, y1 - w):
    ax.add_patch(Rectangle((x0, yy), x1 - x0, w, facecolor="#8fa3b5",
                           edgecolor="#222", lw=0.8, alpha=0.55, zorder=4))
for sx in (cx - R, cx + R):
    for sy in (-R, R):
        ax.add_patch(Circle((sx, sy), 5.5, facecolor="white", edgecolor="#111",
                            lw=1.3, zorder=8))
        ax.add_patch(Circle((sx, sy), 2.75, facecolor="#111", zorder=9))
for px in (0, p["dx"]):
    for sy in (-1, 1):
        ax.plot([px], [sy * (y1 - w / 2)], marker="+", color="#8c4a2f", ms=8, zorder=9)

ax.annotate("", xy=(cx - R, y0 - 10), xytext=(cx + R, y0 - 10),
            arrowprops=dict(arrowstyle="<|-|>", color="#111", lw=1.1,
                            shrinkA=0, shrinkB=0, mutation_scale=10))
ax.text(cx, y0 - 8, "140", ha="center", va="bottom", fontsize=12)
ax.annotate("", xy=(cx - R, -R), xytext=(cx - R, R),
            arrowprops=dict(arrowstyle="<|-|>", color="#111", lw=1.1,
                            shrinkA=0, shrinkB=0, mutation_scale=10))
ax.text(cx - R + 4, 0, "140", ha="left", va="center", fontsize=12, rotation=90)
ax.annotate("", xy=(x0, y1 + 9), xytext=(x1, y1 + 9),
            arrowprops=dict(arrowstyle="<|-|>", color="#111", lw=1.0,
                            shrinkA=0, shrinkB=0, mutation_scale=9))
ax.text(cx, y1 + 11, "180", ha="center", va="bottom", fontsize=11)
ax.annotate("", xy=(x0 - 11, y0), xytext=(x0 - 11, y1),
            arrowprops=dict(arrowstyle="<|-|>", color="#111", lw=1.0,
                            shrinkA=0, shrinkB=0, mutation_scale=9))
ax.text(x0 - 14, 0, "180", ha="center", va="center", fontsize=11, rotation=90)
ax.text(x0 + 30, y1 - w / 2, "ściana 10", ha="center", va="center", fontsize=9.5)
ax.text(x0 + 30, y0 + w / 2, "ściana 10", ha="center", va="center", fontsize=9.5)
ax.text(0, -95, "oś czopa", fontsize=9, color="#8c4a2f", ha="center")
ax.text(p["dx"], -95, "oś czopa", fontsize=9, color="#8c4a2f", ha="center")
ax.text(cx, 40, "4 × M5 od spodu\n(kwadrat 140 × 140)", ha="center", va="center",
        fontsize=10.5, color="#555")
ax.set_xlim(x0 - 30, x1 + 14)
ax.set_ylim(y0 - 24, y1 + 20)
ax.axis("off")
fig.text(0.5, 0.965, "Dolna brama (Wspornik) — lustro ramy, widok z góry",
         ha="center", fontsize=13, weight="bold")
fig.text(0.5, 0.935, "płyta 11,3 mm na dole + dwie ściany 10 mm · bez trapezu",
         ha="center", fontsize=9.5, color="#555")
fig.savefig("/home/p/git/other/szuflada/3d/platforma_wymiary.png", facecolor="white")
print("ok")
