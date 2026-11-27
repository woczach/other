#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Szybkie warianty ukladu - do potwierdzenia przez uzytkownika."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, Arc
import numpy as np

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "hatch.linewidth": 0.4})
INK = "#111111"; GREY = "#8f8f8f"; LIGHT = "#e9e9e9"; ACC = "#b03a2e"


def base(ax, x0, x1, y=-16):
    ax.add_patch(Rectangle((x0, y), x1 - x0, 14, facecolor=LIGHT, edgecolor="#555",
                           hatch="////", lw=0.8, zorder=1))


def bar(ax, p1, p2, w=16, ext=9, fc=LIGHT):
    p1 = np.array(p1, float); p2 = np.array(p2, float)
    u = (p2 - p1) / np.linalg.norm(p2 - p1)
    n = np.array([-u[1], u[0]])
    a = p1 - u * ext; b = p2 + u * ext
    ax.add_patch(Polygon([a + n * w / 2, b + n * w / 2, b - n * w / 2, a - n * w / 2],
                         closed=True, facecolor=fc, edgecolor=INK, lw=1.0, zorder=3))


def joint(ax, p, r=7):
    ax.add_patch(Circle(p, r, facecolor="white", edgecolor=INK, lw=0.9, zorder=6))
    ax.add_patch(Circle(p, 2.4, facecolor="white", edgecolor=INK, lw=0.7, zorder=7))


fig = plt.figure(figsize=(16.54, 6.6))
fig.text(0.02, 0.935, "KTÓRY UKŁAD?  —  trzy warianty mechanizmu (widok z boku, jeden bok konstrukcji)",
         fontsize=15, fontweight="bold")
fig.text(0.02, 0.885, "Każdy mieści 4 płaskowniki na stronę (2 płaszczyzny × 2 ramiona), przeguby na łożyskach i napęd N20 ze śrubą. Różni się kinematyka.",
         fontsize=9, color="#333")

slots = [[0.015, 0.36, 0.31, 0.46], [0.345, 0.36, 0.31, 0.46], [0.675, 0.36, 0.31, 0.46]]
for s in slots:
    ax = fig.add_axes(s)
    ax.set_xlim(-260, 260); ax.set_ylim(-60, 235)
    ax.set_aspect("equal", adjustable="box"); ax.axis("off")

# ---------------- A: nozyce
ax = fig.axes[0]
ax.set_title("A — NOŻYCE (X)", fontsize=11, fontweight="bold", color=ACC, loc="left")
base(ax, -210, 210)
bar(ax, (0, 0), (170, 180)); bar(ax, (170, 0), (0, 180))
for q in [(0, 0), (170, 0), (0, 180), (170, 180), (85, 90)]:
    joint(ax, q)
ax.add_patch(Rectangle((-60, 180), 290, 16, facecolor=LIGHT, edgecolor=INK, lw=1.1, zorder=4))
ax.annotate("", xy=(88, 90), xytext=(30, 60),
            arrowprops=dict(arrowstyle="-|>", lw=1.2, color=ACC, mutation_scale=11))
ax.text(100, 78, "X", color=ACC, fontsize=15, fontweight="bold", ha="center")

# ---------------- B: trapez
ax = fig.axes[1]
ax.set_title("B — TRAPEZ", fontsize=11, fontweight="bold", color="#1f4e79", loc="left")
base(ax, -215, 215)
bar(ax, (-60, 180), (-200, 0)); bar(ax, (60, 180), (200, 0))
for q in [(-60, 180), (60, 180), (-200, 0), (200, 0)]:
    joint(ax, q)
for xx in (-200, 200):
    ax.add_patch(Rectangle((xx - 23, 0), 46, 12, facecolor="#f7f7f7", edgecolor=INK, lw=0.8, zorder=4))
ax.add_patch(Rectangle((-170, 180), 340, 16, facecolor=LIGHT, edgecolor=INK, lw=1.1, zorder=5))
ax.add_patch(Rectangle((-230, -34), 460, 7, facecolor="#cccccc", edgecolor=INK, lw=0.6, zorder=2))
ax.annotate("", xy=(-197, -30), xytext=(-110, -30),
            arrowprops=dict(arrowstyle="<|-", lw=0.9, color="#1f4e79", mutation_scale=8))
ax.annotate("", xy=(197, -30), xytext=(110, -30),
            arrowprops=dict(arrowstyle="<|-", lw=0.9, color="#1f4e79", mutation_scale=8))
ax.text(0, -26, "śruba lewa/prawa", ha="center", va="bottom", fontsize=6.8, color="#1f4e79",
        bbox=dict(fc="white", ec="none", pad=0.5))

# ---------------- C: rownoleglobok
ax = fig.axes[2]
ax.set_title("C — RÓWNOLEGŁOBOK (PANTOGRAF)", fontsize=11, fontweight="bold", color="#1e6b3a", loc="left")
base(ax, -215, 215)
bar(ax, (-120, 0), (30, 180)); bar(ax, (0, 0), (150, 180))
for q in [(-120, 0), (0, 0), (30, 180), (150, 180)]:
    joint(ax, q)
ax.add_patch(Rectangle((-30, 180), 240, 16, facecolor=LIGHT, edgecolor=INK, lw=1.1, zorder=5))
ax.add_patch(Arc((0, 0), 340, 340, theta1=17, theta2=50, color="#1e6b3a", lw=1.1, ls=(0, (4, 2))))
ax.annotate("", xy=(112, 176), xytext=(152, 150),
            arrowprops=dict(arrowstyle="-|>", lw=1.0, color="#1e6b3a", mutation_scale=9))
ax.text(112, 190, "łuk", color="#1e6b3a", fontsize=7.0)

# ---------------- opisy
fig.text(0.02, 0.305, "Ramiona się KRZYŻUJĄ.\nTak było narysowane\n— wg Ciebie źle.", fontsize=8.6, va="top", color="#222")
fig.text(0.35, 0.305, "Ramiona NIE krzyżują się:\nszeroka baza → wąska góra.\nPlatforma na 2 czopach,\nwózki jadą symetrycznie\n(śruba lewa/prawa).",
         fontsize=8.6, va="top", color="#222")
fig.text(0.68, 0.305, "Ramiona RÓWNOLEGŁE.\nPlatforma pozioma, jedzie\npo łuku w górę i do przodu\n(jak winda TV w szafie).",
         fontsize=8.6, va="top", color="#222")

fig.text(0.02, 0.035, "Pytanie: który z tych trzech układów masz na myśli mówiąc „trapezowy”?  A / B / C — albo opisz własny.",
         fontsize=9.4, color=ACC, fontweight="bold")

fig.savefig("/home/p/git/other/szuflada/koncept/00_warianty.png", dpi=170)
plt.close(fig)
print("ok")
