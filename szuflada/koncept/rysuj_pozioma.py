#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blokada w plaszczyznie poziomej: listwa z zapadkami w miejscu sruby,
polaczona z pantografem przez dzwignie + korbowod."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch
import numpy as np
from math import sin, cos, radians, sqrt

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                     "hatch.linewidth": 0.35, "savefig.facecolor": "white", "pdf.fonttype": 42})
INK = "#111111"; GREY = "#8f8f8f"; LIGHT = "#e9e9e9"; MID = "#c7c7c7"; DARK = "#666666"
ACC = "#b03a2e"; BLUE = "#1f4e79"; GREEN = "#1e6b3a"

L = 220.0; A = np.array([0.0, 40.0]); B = np.array([180.0, 40.0])
BW, BT, EXT = 30.0, 8.0, 18.0
PLAT, RISER = 18.0, 12.0
PHI = 130.0
A_LEV = 110.0; ROD = 140.0; ZS = 20.0
PITCH = 11.0


def new_ax(fig, pos, xlim, ylim):
    ax = fig.add_axes(pos)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_aspect("equal", adjustable="box"); ax.axis("off")
    return ax


def bar_poly(p1, p2, w=BW, ext=EXT):
    p1 = np.array(p1, float); p2 = np.array(p2, float)
    u = (p2 - p1) / np.linalg.norm(p2 - p1); n = np.array([-u[1], u[0]])
    a = p1 - u * ext; b = p2 + u * ext
    return [a + n * w / 2, b + n * w / 2, b - n * w / 2, a - n * w / 2]


def bore(ax, p, z=6):
    ax.add_patch(Circle(p, 10.5, facecolor="white", edgecolor=INK, lw=0.7, zorder=z))
    ax.add_patch(Circle(p, 3.0, facecolor="white", edgecolor=INK, lw=0.6, zorder=z + 1))


def lever_end(phi, a=A_LEV):
    return A + a * np.array([cos(radians(phi)), sin(radians(phi))])


def slider_y(phi):
    e = lever_end(phi)
    return e[0] - sqrt(ROD ** 2 - (e[1] - ZS) ** 2)


fig = plt.figure(figsize=(16.54, 10.4))
fig.text(0.025, 0.958, "BLOKADA W PŁASZCZYŹNIE POZIOMEJ — listwa z zapadkami w miejscu śruby",
         fontsize=14.5, fontweight="bold")
fig.text(0.025, 0.918, "Tak jak silnik ze śrubą: napęd/ blokada leży poziomo w bazie i jest połączona z pantografem dźwignią + korbowodem. Tylko zamiast śruby — listwa z zębami.",
         fontsize=8.6, color="#333")

# ---------------------------------------------------------------- A. z gory
ax = new_ax(fig, [0.020, 0.400, 0.545, 0.490], (-340, 340), (-320, 320))
ax.set_title("A — WIDOK Z GÓRY (płaszczyzna pozioma bazy)", fontsize=9.8, loc="left", pad=4)
ax.add_patch(Rectangle((-320, -280), 640, 560, facecolor="white", edgecolor=INK, lw=1.0, zorder=1))
ax.add_patch(Rectangle((-270, -171), 540, 240, facecolor="none", edgecolor=GREY, lw=0.7,
                       ls=(0, (5, 3)), zorder=2))
ax.text(70, 56, "platforma 540 × 240 (obrys)", fontsize=6.2, color="#555", ha="left")

# ramiona (rzut)
for sgn in (-1, 1):
    for xp in (237, 263):
        ax.add_patch(Rectangle((sgn * xp - 4, -141), 8, 141, facecolor=LIGHT, edgecolor=INK,
                               lw=0.6, zorder=3))
        ax.add_patch(Rectangle((sgn * xp - 4, 39), 8, 141, facecolor=LIGHT, edgecolor=INK,
                               lw=0.6, zorder=3))
    for q in [(0, sgn * 250), (-141, sgn * 250), (180, sgn * 250), (39, sgn * 250)]:
        ax.add_patch(Circle(q, 10.5, facecolor="white", edgecolor=INK, lw=0.6, zorder=4))

# dzwignia + korbowod (rzut, x=0)
e = lever_end(PHI)
ys = slider_y(PHI)
ax.plot([0, 0], [0, e[0]], color=BLUE, lw=6, solid_capstyle="round", zorder=6)
ax.plot([0, 0], [e[0], ys], color=BLUE, lw=1.6, zorder=6)
ax.add_patch(Circle((0, 0), 4, facecolor="white", edgecolor=BLUE, lw=0.9, zorder=7))
ax.add_patch(Circle((0, e[0]), 4, facecolor="white", edgecolor=BLUE, lw=0.9, zorder=7))
ax.add_patch(Circle((0, ys), 4, facecolor="white", edgecolor=BLUE, lw=0.9, zorder=7))

# listwa z zapadkami
ax.add_patch(Rectangle((-20, -252), 40, 200, facecolor="#dcdcdc", edgecolor=INK, lw=0.9, zorder=5))
for yy in np.arange(-244, -62, PITCH):
    ax.add_patch(Polygon([(20, yy), (20, yy + 5), (14, yy + 7.5), (20, yy + 10)],
                         closed=True, facecolor="white", edgecolor=INK, lw=0.5, zorder=6))
# prowadnica
for xx in (-28, 26):
    ax.add_patch(Rectangle((xx, -258), 4, 212, facecolor="#eeeeee", edgecolor=INK, lw=0.5, zorder=4))

# zapadka
ax.add_patch(Polygon([(46, -150), (30, -155), (22, -160), (30, -165), (46, -170)],
                     closed=True, facecolor="#e2e2e2", edgecolor=INK, lw=0.9, zorder=8))
ax.add_patch(Circle((48, -160), 5, facecolor="white", edgecolor=INK, lw=0.8, zorder=9))
ax.add_patch(Circle((60, -160), 4, facecolor="#f0f0f0", edgecolor=INK, lw=0.6, zorder=9))
ax.plot([60, 60], [-286, -160], color=INK, lw=2.0, zorder=7)
ax.plot([60], [-286], marker="o", ms=4, color=INK, zorder=8)
ax.text(66, -290, "drążek zwolnienia → przód", fontsize=6.2, va="top")

ax.annotate("listwa z zębami (zapadki)\njedzie w prowadnicy", xy=(20, -200), xytext=(-250, -250),
            fontsize=6.6, arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=1, shrinkB=1))
ax.annotate("zapadka ze sprężyną\n(blokuje listwę)", xy=(30, -158), xytext=(110, -210), fontsize=6.6,
            arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=1, shrinkB=1))
ax.annotate("dźwignia 110 + korbowód 140\n(x = 0, w płaszczyźnie pionowej)", xy=(0, -100), xytext=(80, -120),
            fontsize=6.3, color=BLUE, arrowprops=dict(arrowstyle="-", lw=0.5, color=BLUE, shrinkA=1, shrinkB=1))
ax.annotate("", xy=(0, 100), xytext=(0, 80), arrowprops=dict(arrowstyle="-|>", lw=1.0, color=GREEN, mutation_scale=8))
ax.text(8, 102, "ręka", fontsize=6.2, color=GREEN, ha="left")

# ---------------------------------------------------------------- B. z boku
ax2 = new_ax(fig, [0.610, 0.430, 0.375, 0.460], (-300, 140), (-80, 280))
ax2.set_title("B — WIDOK Z BOKU (połączenie z pantografem)", fontsize=9.8, loc="left", pad=4)
ax2.add_patch(Rectangle((-280, -18), 400, 18, facecolor=LIGHT, edgecolor="#555", lw=0.8, hatch="////", zorder=1))
for p in (A, B):
    ax2.add_patch(Rectangle((p[0] - 24, 0), 48, 40, facecolor="#f7f7f7", edgecolor=INK, lw=0.8, zorder=4))
v = L * np.array([cos(radians(PHI)), sin(radians(PHI))])
P1, P2 = A + v, B + v
for p1, p2 in ((A, P1), (B, P2)):
    ax2.add_patch(Polygon(bar_poly(p1, p2), closed=True, facecolor=LIGHT, edgecolor=INK, lw=1.0, zorder=3))
for q in (A, B, P1, P2):
    bore(ax2, q, z=5)
ax2.add_patch(Rectangle((P1[0] - 30, P1[1] + RISER), 240, PLAT, facecolor=LIGHT, edgecolor=INK, lw=1.1, zorder=7))
ax2.add_patch(Rectangle((-252, ZS - 5), 200, 10, facecolor="#dcdcdc",
                        edgecolor=INK, lw=0.8, zorder=6))
ax2.plot([0, e[0]], [A[1], e[1]], color=BLUE, lw=4, solid_capstyle="round", zorder=6)
ax2.plot([e[0], ys], [e[1], ZS], color=BLUE, lw=1.6, zorder=6)
ax2.add_patch(Rectangle((-240, 12), 170, 16, facecolor="#eeeeee", edgecolor=INK, lw=0.5, zorder=4))
ax2.text(-285, 120, "listwa jedzie poziomo\nw prowadnicy bazy", fontsize=6.3, color="#555")
ax2.annotate("", xy=(P1[0] + 30, P1[1] + 20), xytext=(P1[0] + 5, P1[1] + 35),
             arrowprops=dict(arrowstyle="-|>", lw=1.0, color=GREEN, mutation_scale=8))

# ---------------------------------------------------------------- C. detal
ax3 = new_ax(fig, [0.610, 0.085, 0.375, 0.290], (-60, 90), (-45, 60))
ax3.set_title("C — DETAL: zapadka na listwie (widok z góry)", fontsize=9.8, loc="left", pad=4)
ax3.add_patch(Rectangle((-55, -12), 85, 24, facecolor="#dcdcdc", edgecolor=INK, lw=0.9, zorder=3))
for xx in np.arange(-48, 26, PITCH):
    ax3.add_patch(Polygon([(xx, 12), (xx + 5, 12), (xx + 7.5, 18), (xx + 10, 12)],
                          closed=True, facecolor="white", edgecolor=INK, lw=0.6, zorder=4))
ax3.add_patch(Polygon([(18, 8), (10, 18), (2, 18), (10, 8)], closed=True,
                      facecolor="#e2e2e2", edgecolor=INK, lw=1.0, zorder=6))
ax3.add_patch(Circle((22, 4), 4, facecolor="white", edgecolor=INK, lw=0.8, zorder=7))
ax3.plot([18, 22], [14, 5], color=INK, lw=1.2, zorder=7)
ax3.annotate("", xy=(-12, 28), xytext=(-30, 28), arrowprops=dict(arrowstyle="-|>", lw=1.2,
             color=ACC, mutation_scale=9))
ax3.text(-58, 40, "F ≈ 180 N (samo)\n≈ 680 N (z rękami)", fontsize=6.4, color=ACC)
ax3.text(-58, -24, "Listwa stal/Al 6 mm, ząb 5 mm, podziałka 11 mm.\nZapadka stalowa, sprężyna dociska.\nZwolnienie: drążek do przodu.", fontsize=6.2, va="top")

# ---------------------------------------------------------------- notatka
axn = fig.add_axes([0.020, 0.050, 0.545, 0.300])
axn.set_xlim(0, 1); axn.set_ylim(0, 1); axn.axis("off")
axn.add_patch(FancyBboxPatch((0.004, 0.02), 0.992, 0.96, boxstyle="round,pad=0.004,rounding_size=0.01",
                             facecolor="#fffdf7", edgecolor="#b8860b", lw=0.9))
axn.text(0.02, 0.90, "JAK DZIAŁA", fontsize=8.8, fontweight="bold", color="#7a5b00")
axn.text(0.02, 0.77,
         "1. Podnosisz platformę ręką — dźwignia obraca się, popycha korbowód, listwa jedzie poziomo w bazie.\n"
         "2. Zapadka przeskakuje po zębach listwy i blokuje ją (a więc i platformę) na wybranej wysokości.\n"
         "3. Opuszczasz: ciągniesz drążek z przodu → zapadka odskakuje → listwa wraca.\n"
         "4. Wszystko dzieje się w płaszczyźnie poziomej, w tym samym miejscu, gdzie była śruba.",
         fontsize=7.0, va="top", color="#222")
axn.text(0.02, 0.45, "LICZBY", fontsize=8.8, fontweight="bold", color="#7a5b00")
axn.text(0.02, 0.32,
         "Skok listwy 168 mm · 15 zębów co 11 mm · siła na zębie 180 N (samo) / 680 N (z rękami)\n"
         "Listwa i zapadka: stal/Al 6 mm (druk 3D może pełzać pod 680 N) · koszt ~80–120 zł\n"
         "Zaleta: zero silnika, zero elektroniki, blokada w poziomie — tak jak chciałeś.",
         fontsize=7.0, va="top", color="#222")
axn.text(0.02, 0.10, "INNE OPCJE W TEJ SAMEJ PŁASZCZYŹNIE", fontsize=8.4, fontweight="bold", color="#7a5b00")
axn.text(0.02, 0.02,
         "A) listwa z zębami + zapadka (powyżej)   B) listwa z otworami + bolec   C) zacisk cierny na listwie (bezstopniowy)",
         fontsize=6.8, va="bottom", color="#222")

fig.savefig("/home/p/git/other/szuflada/koncept/08_blokada_pozioma.png", dpi=190)
plt.close(fig)
print("ok 08")
