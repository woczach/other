#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Porownanie alternatywnych napedow do konceptu C (rownoleglobok)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch
import numpy as np
from math import sin, cos, radians

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                     "hatch.linewidth": 0.35, "savefig.facecolor": "white", "pdf.fonttype": 42})
INK = "#111111"; GREY = "#8f8f8f"; LIGHT = "#e9e9e9"; MID = "#c7c7c7"; DARK = "#666666"
ACC = "#b03a2e"; BLUE = "#1f4e79"; GREEN = "#1e6b3a"


def ax_panel(fig, pos, title, color=INK):
    ax = fig.add_axes(pos)
    ax.set_xlim(-210, 210); ax.set_ylim(-55, 235)
    ax.set_aspect("equal", adjustable="box"); ax.axis("off")
    ax.set_title(title, fontsize=10.5, fontweight="bold", color=color, loc="left", pad=4)
    return ax


def base(ax):
    ax.add_patch(Rectangle((-170, -16), 340, 16, facecolor=LIGHT, edgecolor="#555",
                           lw=0.8, hatch="////", zorder=1))


def mech(ax, phi=125.0):
    A = np.array([0.0, 20.0]); B = np.array([120.0, 20.0]); L = 150.0
    v = L * np.array([cos(radians(phi)), sin(radians(phi))])
    P1, P2 = A + v, B + v
    for p1, p2 in ((A, P1), (B, P2)):
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=INK, lw=7, solid_capstyle="round", zorder=3)
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=LIGHT, lw=4.5, solid_capstyle="round", zorder=4)
        for q in (p1, p2):
            ax.add_patch(Circle(q, 5, facecolor="white", edgecolor=INK, lw=1.0, zorder=6))
    ax.add_patch(Rectangle((P1[0] - 25, P1[1]), 25 + B[0] - P2[0] + 50, 9,
                           facecolor=LIGHT, edgecolor=INK, lw=1.0, zorder=8))
    return A, B, P1, P2


fig = plt.figure(figsize=(14.5, 9.2))
fig.text(0.02, 0.955, "ALTERNATYWNE NAPĘDY — ten sam równoległobok, różne sposoby podnoszenia", fontsize=14.5, fontweight="bold")
fig.text(0.02, 0.918, "N20 100 obr/min ≈ 0,5 kg·cm (0,049 N·m). Moment na osi ramienia przy 12° ≈ 8,6 N·m — dlatego każdy napęd musi mieć duże przełożenie.",
         fontsize=8.6, color="#333")

# ---------------------------------------------------------------- 1. sruba + dzwignia
ax = ax_panel(fig, [0.02, 0.52, 0.46, 0.37], "1. ŚRUBA + DŹWIGNIA  (obecny)", BLUE)
base(ax); A, B, P1, P2 = mech(ax)
ax.add_patch(Rectangle((-150, 8), 150, 10, facecolor=MID, edgecolor=INK, lw=0.6, zorder=3))
ax.add_patch(Rectangle((-152, 6), 6, 14, facecolor="#d0d0d0", edgecolor=INK, lw=0.5, zorder=4))
ax.add_patch(Circle((-150, 13), 4, facecolor="white", edgecolor=INK, lw=0.6, zorder=9))
ax.text(-150, 30, "N20", fontsize=6.5, ha="center")
ax.add_patch(Rectangle((-108, 5), 14, 16, facecolor="#b9b9b9", edgecolor=INK, lw=0.7, zorder=7))
E = A + 65 * np.array([cos(radians(125)), sin(radians(125))])
ax.plot([-101, E[0]], [13, E[1]], color=BLUE, lw=2.2, zorder=8)
ax.plot([A[0], E[0]], [A[1], E[1]], color=BLUE, lw=5, solid_capstyle="round", zorder=7)
ax.text(-120, 200, "śruba w bazie + dźwignia", fontsize=7.0, color=BLUE, ha="left")

# ---------------------------------------------------------------- 2. + sprezyna
ax = ax_panel(fig, [0.52, 0.52, 0.46, 0.37], "2. ŚRUBA + SPRĘŻYNA  (najtańsza poprawa)", GREEN)
base(ax); A, B, P1, P2 = mech(ax)
ax.add_patch(Rectangle((-150, 8), 130, 10, facecolor=MID, edgecolor=INK, lw=0.6, zorder=3))
ax.add_patch(Rectangle((-112, 5), 12, 16, facecolor="#b9b9b9", edgecolor=INK, lw=0.7, zorder=7))
E = A + 60 * np.array([cos(radians(125)), sin(radians(125))])
ax.plot([-106, E[0]], [13, E[1]], color=BLUE, lw=2.0, zorder=8)
ax.plot([A[0], E[0]], [A[1], E[1]], color=BLUE, lw=5, solid_capstyle="round", zorder=7)
# sprezyna gazowa
p0 = np.array([-120.0, 10.0]); p1 = np.array([-40.0, P1[1] - 6])
u = (p1 - p0) / np.linalg.norm(p1 - p0)
ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=GREY, lw=11, solid_capstyle="round", zorder=2)
ax.plot([p0[0] + u[0] * 55, p1[0]], [p0[1] + u[1] * 55, p1[1]], color="#888", lw=4, zorder=3)
ax.text(-175, 200, "sprężyna ~30 N\nzdejmuje ciężar z silnika", fontsize=7.0, color=GREEN)

# ---------------------------------------------------------------- 3. slimak
ax = ax_panel(fig, [0.02, 0.09, 0.46, 0.37], "3. ŚLIMAK NA OSI RAMIENIA  (bez śruby)", ACC)
base(ax); A, B, P1, P2 = mech(ax)
ax.add_patch(Rectangle((-34, 2), 52, 30, facecolor="#dedede", edgecolor=INK, lw=0.8, zorder=9))
ax.add_patch(Circle((-8, 17), 11, facecolor="white", edgecolor=INK, lw=0.8, zorder=10))
ax.add_patch(Circle((-8, 17), 4, facecolor=INK, edgecolor=INK, lw=0.4, zorder=11))
ax.add_patch(Rectangle((18, 5), 22, 24, facecolor="#4a4a4a", edgecolor=INK, lw=0.7, zorder=9))
ax.text(44, 24, "25GA370", fontsize=5.8, ha="left", va="center")
ax.text(-160, 200, "przekładnia ślimakowa\n= duże przełożenie,\nsamohamowność", fontsize=7.0, color=ACC)

# ---------------------------------------------------------------- 4. prowadnice pionowe
ax = ax_panel(fig, [0.52, 0.09, 0.46, 0.37], "4. PROWADNICE PIONOWE + ŚRUBA  (jeśli bez wysuwu)", "#7a5b00")
base(ax)
for xx in (-90, 90):
    ax.add_patch(Rectangle((xx - 8, 0), 16, 150, facecolor="#dedede", edgecolor=INK, lw=0.7, zorder=2))
    ax.add_patch(Rectangle((xx - 5, 150), 10, 60, facecolor="#dedede", edgecolor=INK, lw=0.7, zorder=2))
ax.add_patch(Rectangle((-115, 150), 230, 12, facecolor=LIGHT, edgecolor=INK, lw=1.0, zorder=8))
ax.add_patch(Rectangle((-70, 115), 140, 34, facecolor="#f4f4f4", edgecolor=INK, lw=0.8, zorder=6))
ax.add_patch(Rectangle((-4, 0), 8, 120, facecolor=MID, edgecolor=INK, lw=0.6, zorder=5))
ax.add_patch(Rectangle((-16, -2), 32, 22, facecolor="#4a4a4a", edgecolor=INK, lw=0.7, zorder=7))
ax.text(-20, -8, "N20", fontsize=6.2, ha="right", va="top")
ax.text(-170, 210, "platforma jedzie prosto w górę\nF = tylko ciężar → N20 z zapasem", fontsize=7.0, color="#7a5b00")

# ---------------------------------------------------------------- stopka
fig.text(0.02, 0.025,
         "Wybór: 1 = najmniej części, ale N20 100 nie ruszy z dołu • 2 = najtańsza poprawa (N20 100 działa wszędzie) • "
         "3 = bez śruby, ale potrzebny mocniejszy silnik • 4 = najprostszy siłowo, ale bez ruchu do przodu",
         fontsize=7.2, color="#333")

fig.savefig("/home/p/git/other/szuflada/koncept/05_alternatywy.png", dpi=190)
plt.close(fig)
print("ok 05")
