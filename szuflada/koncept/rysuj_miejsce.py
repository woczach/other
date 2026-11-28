#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Warianty rozmieszczenia listwy z otworami - gdzie ja ulokowac."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch
import numpy as np

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                     "hatch.linewidth": 0.35, "savefig.facecolor": "white", "pdf.fonttype": 42})
INK = "#111111"; GREY = "#8f8f8f"; LIGHT = "#e9e9e9"; MID = "#c7c7c7"
ACC = "#b03a2e"; BLUE = "#1f4e79"; GREEN = "#1e6b3a"

Y0, Y1 = -252.0, -52.0
PITCH = 10.0


def ax_panel(fig, pos, title, color=INK):
    ax = fig.add_axes(pos)
    ax.set_xlim(-340, 340); ax.set_ylim(-300, 300)
    ax.set_aspect("equal", adjustable="box"); ax.axis("off")
    ax.set_title(title, fontsize=10.2, fontweight="bold", color=color, loc="left", pad=4)
    return ax


def base(ax):
    ax.add_patch(Rectangle((-320, -280), 640, 560, facecolor="white", edgecolor=INK, lw=1.0, zorder=1))
    ax.add_patch(Rectangle((-270, -171), 540, 240, facecolor="none", edgecolor=GREY, lw=0.6,
                           ls=(0, (5, 3)), zorder=2))


def arms(ax):
    for sgn in (-1, 1):
        for xp in (237, 263):
            ax.add_patch(Rectangle((sgn * xp - 4, -141), 8, 141, facecolor=LIGHT, edgecolor=INK, lw=0.5, zorder=3))
            ax.add_patch(Rectangle((sgn * xp - 4, 39), 8, 141, facecolor=LIGHT, edgecolor=INK, lw=0.5, zorder=3))
        for q in [(0, sgn * 250), (-141, sgn * 250), (180, sgn * 250), (39, sgn * 250)]:
            ax.add_patch(Circle(q, 10.5, facecolor="white", edgecolor=INK, lw=0.5, zorder=4))


def bar(ax, x, label=False):
    ax.add_patch(Rectangle((x - 15, Y0), 30, Y1 - Y0, facecolor="#dcdcdc", edgecolor=INK, lw=0.8, zorder=6))
    for yy in np.arange(Y0 + 7, Y1, PITCH):
        ax.add_patch(Circle((x, yy), 3.0, facecolor="white", edgecolor=INK, lw=0.45, zorder=7))
    ax.add_patch(Rectangle((x - 15, -176), 30, 22, facecolor="#e8e8e8", edgecolor=INK, lw=0.6, zorder=8))
    ax.plot([x - 15, x + 25], [-165, -165], color=ACC, lw=3, solid_capstyle="round", zorder=9)


fig = plt.figure(figsize=(16.54, 7.4))
fig.text(0.02, 0.955, "GDZIE UMIEŚCIĆ LISTWĘ Z OTWORAMI — trzy warianty",
         fontsize=14.5, fontweight="bold")
fig.text(0.02, 0.912, "Zasada ta sama. Zmienia się tylko miejsce blokady — i to, co zyskujesz w środku bazy.",
         fontsize=8.8, color="#333")

# A - srodek
ax = ax_panel(fig, [0.015, 0.30, 0.31, 0.57], "A — ŚRODEK (obecny)", BLUE)
base(ax); arms(ax); bar(ax, 0)
ax.plot([0, 0], [0, -70], color=BLUE, lw=5, solid_capstyle="round", zorder=6)
ax.plot([0, 0], [-70, -164], color=BLUE, lw=1.4, zorder=6)
ax.annotate("listwa 200 mm\nna środku", xy=(18, -200), xytext=(60, -250), fontsize=6.6,
            arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=1, shrinkB=1))
ax.text(-330, -290, "Zajmuje środek bazy, ale to i tak przestrzeń pod platformą.", fontsize=6.6, color="#333")

# B - bok
ax = ax_panel(fig, [0.345, 0.30, 0.31, 0.57], "B — BOK (x = +285)", GREEN)
base(ax); arms(ax); bar(ax, 285)
ax.plot([250, 250], [0, -70], color=BLUE, lw=5, solid_capstyle="round", zorder=6)
ax.plot([250, 285], [-70, -165], color=BLUE, lw=1.4, zorder=6)
ax.add_patch(Circle((250, 0), 4, facecolor="white", edgecolor=BLUE, lw=0.8, zorder=7))
ax.annotate("listwa przy bocznej\nszynie — środek wolny", xy=(300, -200), xytext=(60, -250), fontsize=6.6, ha="right",
            arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=1, shrinkB=1))
ax.text(-330, -290, "Środek bazy pusty. Listwa i bolec przy krawędzi — łatwy dostęp.", fontsize=6.6, color=GREEN)

# C - dwie listwy
ax = ax_panel(fig, [0.675, 0.30, 0.31, 0.57], "C — DWIE LISTWY (x = ±285)", ACC)
base(ax); arms(ax)
for sgn in (-1, 1):
    bar(ax, sgn * 285)
    ax.plot([sgn * 250, sgn * 250], [0, -70], color=BLUE, lw=4, solid_capstyle="round", zorder=6)
    ax.plot([sgn * 250, sgn * 285], [-70, -165], color=BLUE, lw=1.2, zorder=6)
ax.text(-330, -290, "Dwie krótsze? Nie — dwie takie same, ale każda bierze połowę siły (90 / 340 N).",
        fontsize=6.6, color=ACC)

# ---------------------------------------------------------------- tabela / notatki
axn = fig.add_axes([0.02, 0.03, 0.96, 0.24])
axn.set_xlim(0, 1); axn.set_ylim(0, 1); axn.axis("off")
axn.add_patch(FancyBboxPatch((0.002, 0.02), 0.996, 0.96, boxstyle="round,pad=0.003,rounding_size=0.01",
                             facecolor="#fffdf7", edgecolor="#b8860b", lw=0.9))
axn.text(0.012, 0.86, "CO NAPRAWDĘ ZAJMUJE MIEJSCE", fontsize=8.8, fontweight="bold", color="#7a5b00")
axn.text(0.012, 0.70,
         "• Sama listwa to 200 × 40 × 8 mm, leży na wysokości 20 mm — pod platformą, w pustej przestrzeni. Dodaje ~30 mm głębokości bazy.\n"
         "• Obrys (640 × 560) wyznacza pantograf: platforma przy złożeniu sięga y = –245, a przy podniesieniu +202.\n"
         "• Więc przeniesienie listwy na bok zwalnia środek, ale NIE zmniejsza całego mechanizmu. Żeby zmniejszyć obrys, trzeba zmniejszyć L lub kąt złożenia.",
         fontsize=7.0, va="top", color="#222")
axn.text(0.012, 0.36, "JEŚLI OBRAZ MA BYĆ MNIEJSZY", fontsize=8.6, fontweight="bold", color=ACC)
axn.text(0.012, 0.22,
         "L = 180 (zamiast 220): obrys ~40 mm mniejszy w każdą stronę, ale skok spada ze 174 do ~142 mm.\n"
         "Kąt złożenia 160° (zamiast 168°): platforma zamiast 88 mm ma ~117 mm — mniejszy wysuw, ale wyżej złożona.\n"
         "Krótsza listwa 1:2 (dźwignia pośrednia): 110 mm zamiast 200, ale siła na bolcu rośnie 2× (360 / 1360 N).",
         fontsize=7.0, va="top", color="#222")

fig.savefig("/home/p/git/other/szuflada/koncept/10_miejsce.png", dpi=190)
plt.close(fig)
print("ok 10")
