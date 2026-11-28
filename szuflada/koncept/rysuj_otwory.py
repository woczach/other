#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wariant B: listwa z otworami + bolec, w plaszczyznie poziomej, polaczona z pantografem."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch, Arc
import numpy as np
from math import sin, cos, radians, sqrt

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                     "hatch.linewidth": 0.35, "savefig.facecolor": "white", "pdf.fonttype": 42})
INK = "#111111"; GREY = "#8f8f8f"; LIGHT = "#e9e9e9"; MID = "#c7c7c7"; DARK = "#666666"
ACC = "#b03a2e"; BLUE = "#1f4e79"; GREEN = "#1e6b3a"

L = 220.0; A = np.array([0.0, 30.0]); B = np.array([180.0, 30.0])
BW, BT, EXT = 30.0, 8.0, 18.0
PLAT, RISER = 18.0, 12.0
PHI = 130.0
A_LEV = 110.0; ROD = 140.0; ZS = 20.0
PITCH = 10.0
Y0, Y1 = -252.0, -52.0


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
fig.text(0.025, 0.958, "WARIANT B — LISTWA Z OTWORAMI + BOLEC (płaszczyzna pozioma, jak śruba)",
         fontsize=14.5, fontweight="bold")
fig.text(0.025, 0.918, "Podnosisz ręką → listwa jedzie poziomo w bazie → wsuwasz bolec w najbliższy otwór. Blokada mechaniczna, bez silnika.",
         fontsize=8.6, color="#333")

# ---------------------------------------------------------------- A. z gory
ax = new_ax(fig, [0.020, 0.400, 0.545, 0.490], (-340, 340), (-320, 320))
ax.set_title("A — WIDOK Z GÓRY (płaszczyzna pozioma bazy)", fontsize=9.8, loc="left", pad=4)
ax.add_patch(Rectangle((-320, -280), 640, 560, facecolor="white", edgecolor=INK, lw=1.0, zorder=1))
ax.add_patch(Rectangle((-270, -171), 540, 240, facecolor="none", edgecolor=GREY, lw=0.7,
                       ls=(0, (5, 3)), zorder=2))
ax.text(70, 56, "platforma 540 × 240 (obrys)", fontsize=6.2, color="#555", ha="left")

for sgn in (-1, 1):
    for xp in (237, 263):
        ax.add_patch(Rectangle((sgn * xp - 4, -141), 8, 141, facecolor=LIGHT, edgecolor=INK, lw=0.6, zorder=3))
        ax.add_patch(Rectangle((sgn * xp - 4, 39), 8, 141, facecolor=LIGHT, edgecolor=INK, lw=0.6, zorder=3))
    for q in [(0, sgn * 250), (-141, sgn * 250), (180, sgn * 250), (39, sgn * 250)]:
        ax.add_patch(Circle(q, 10.5, facecolor="white", edgecolor=INK, lw=0.6, zorder=4))

e = lever_end(PHI)
ys = slider_y(PHI)
ax.plot([0, 0], [0, e[0]], color=BLUE, lw=6, solid_capstyle="round", zorder=6)
ax.plot([0, 0], [e[0], ys], color=BLUE, lw=1.6, zorder=6)
for q in [(0, 0), (0, e[0]), (0, ys)]:
    ax.add_patch(Circle(q, 4, facecolor="white", edgecolor=BLUE, lw=0.9, zorder=7))

# listwa z otworami
ax.add_patch(Rectangle((-15, Y0), 30, Y1 - Y0, facecolor="#dcdcdc", edgecolor=INK, lw=0.9, zorder=5))
for yy in np.arange(Y0 + 7, Y1, PITCH):
    ax.add_patch(Circle((0, yy), 3.2, facecolor="white", edgecolor=INK, lw=0.5, zorder=6))
# prowadnica
for xx in (-24, 18):
    ax.add_patch(Rectangle((xx, Y0 - 6), 6, Y1 - Y0 + 12, facecolor="#eeeeee", edgecolor=INK, lw=0.5, zorder=4))
# widelec + bolec
fy = -165.0
for xx in (-30, 18):
    ax.add_patch(Rectangle((xx, fy - 11), 12, 22, facecolor="#e8e8e8", edgecolor=INK, lw=0.7, zorder=8))
ax.plot([-34, 44], [fy, fy], color=ACC, lw=4, solid_capstyle="round", zorder=9)
ax.plot([30, 40], [fy, fy], color=GREY, lw=6, solid_capstyle="round", zorder=8)
ax.add_patch(Circle((50, fy), 6, facecolor="#f0f0f0", edgecolor=INK, lw=0.8, zorder=10))
ax.annotate("", xy=(64, fy), xytext=(48, fy), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=ACC, mutation_scale=8))
ax.text(66, fy + 6, "ciągniesz →", fontsize=6.0, color=ACC)

ax.annotate("listwa 30×8 z otworami\nØ6 co 10 mm (17 otworów)", xy=(-12, -220), xytext=(-300, -250),
            fontsize=6.5, arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=1, shrinkB=1))
ax.annotate("widelec + bolec Ø6\n(blokuje listwę)", xy=(24, fy), xytext=(90, -215), fontsize=6.5,
            arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=1, shrinkB=1))
ax.annotate("dźwignia 110 + korbowód 140\n(płaszczyzna pionowa, x = 0)", xy=(0, -100), xytext=(55, -130),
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
ax2.add_patch(Rectangle((Y0, ZS - 4), Y1 - Y0, 8, facecolor="#dcdcdc", edgecolor=INK, lw=0.8, zorder=6))
ax2.add_patch(Rectangle((-24, ZS - 4), 6, 8, facecolor="#eeeeee", edgecolor=INK, lw=0.5, zorder=5))
ax2.plot([0, e[0]], [A[1], e[1]], color=BLUE, lw=4, solid_capstyle="round", zorder=6)
ax2.plot([e[0], ys], [e[1], ZS], color=BLUE, lw=1.6, zorder=6)
ax2.add_patch(Rectangle((fy - 11, ZS - 14), 22, 28, facecolor="#e8e8e8", edgecolor=INK, lw=0.7, zorder=8))
ax2.add_patch(Circle((fy, ZS), 4, facecolor=ACC, edgecolor=INK, lw=0.5, zorder=9))
ax2.text(-306, 120, "listwa jedzie poziomo\nw prowadnicy bazy", fontsize=6.3, color="#555")
ax2.annotate("", xy=(P1[0] + 30, P1[1] + 20), xytext=(P1[0] + 5, P1[1] + 35),
             arrowprops=dict(arrowstyle="-|>", lw=1.0, color=GREEN, mutation_scale=8))

# ---------------------------------------------------------------- C. przekroj
ax3 = new_ax(fig, [0.610, 0.075, 0.375, 0.300], (-55, 75), (-45, 55))
ax3.set_title("C — PRZEKRÓJ POPRZECZNY: bolec w otworze", fontsize=9.8, loc="left", pad=4)
# listwa (przekroj 30 x 8)
ax3.add_patch(Rectangle((-15, -4), 30, 8, facecolor="#dcdcdc", edgecolor=INK, lw=0.9, zorder=3))
ax3.add_patch(Rectangle((-4, -4), 8, 8, facecolor="white", edgecolor=GREY, lw=0.4, ls=(0, (2, 2)), zorder=4))
# widelec
for xx in (-32, 20):
    ax3.add_patch(Rectangle((xx, -14), 12, 28, facecolor="#e8e8e8", edgecolor=INK, lw=0.8, zorder=5))
ax3.add_patch(Circle((-20, 0), 3.4, facecolor="white", edgecolor=INK, lw=0.5, zorder=6))
ax3.add_patch(Circle((20, 0), 3.4, facecolor="white", edgecolor=INK, lw=0.5, zorder=6))
# bolec
ax3.add_patch(Rectangle((-34, -3), 78, 6, facecolor="#d98a7a", edgecolor=INK, lw=0.6, zorder=7))
# sprezyna + raczka
ax3.add_patch(Arc((34, 0), 8, 12, theta1=90, theta2=270, color=INK, lw=0.9, zorder=8))
ax3.add_patch(Circle((44, 0), 6, facecolor="#f0f0f0", edgecolor=INK, lw=0.8, zorder=9))
ax3.annotate("", xy=(58, 0), xytext=(48, 0), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=ACC, mutation_scale=9))
ax3.text(-52, 40, "Bolec Ø6 w otworze Ø6,2.\nŚcinanie: 680 N / (2·28 mm²)\n≈ 12 MPa → stal spokojnie.", fontsize=6.2, va="top")
ax3.text(-52, -26, "Listwa 30×8, otwory Ø6 co 10 mm.\nKrok 0,2–33 mm (drobny przy górze).\nSprężyna wsuwa bolec, uchwyt wyciąga.", fontsize=6.2, va="top")

# ---------------------------------------------------------------- notatka
axn = fig.add_axes([0.020, 0.050, 0.545, 0.300])
axn.set_xlim(0, 1); axn.set_ylim(0, 1); axn.axis("off")
axn.add_patch(FancyBboxPatch((0.004, 0.02), 0.992, 0.96, boxstyle="round,pad=0.004,rounding_size=0.01",
                             facecolor="#fffdf7", edgecolor="#b8860b", lw=0.9))
axn.text(0.02, 0.90, "JAK DZIAŁA", fontsize=8.8, fontweight="bold", color="#7a5b00")
axn.text(0.02, 0.77,
         "1. Podnosisz platformę ręką — dźwignia popycha korbowód, listwa z otworami jedzie poziomo w bazie.\n"
         "2. Puszczasz bolec (sprężyna) — wpada w najbliższy otwór i blokuje listwę, a więc i platformę.\n"
         "3. Opuszczasz: ciągniesz uchwyt bolca, listwa wraca, puszczasz — bolec wpada w inny otwór.\n"
         "4. Wszystko w płaszczyźnie poziomej, w tym samym miejscu co śruba.",
         fontsize=7.0, va="top", color="#222")
axn.text(0.02, 0.45, "LICZBY", fontsize=8.8, fontweight="bold", color="#7a5b00")
axn.text(0.02, 0.32,
         "Skok listwy 168 mm · 17 otworów Ø6 co 10 mm · siła na bolcu 180 N (samo) / 680 N (z rękami)\n"
         "Bolec Ø6 stal (ścinanie ~12 MPa) · listwa 30×8 Al/stal · widelec 2×6 mm · koszt ~50–90 zł\n"
         "Krok 0,2–33 mm — drobny przy górze (tam się pracuje), gruby przy dole (złożenie).",
         fontsize=7.0, va="top", color="#222")
axn.text(0.02, 0.10, "CZYM SIĘ RÓŻNI OD WARIANTU A", fontsize=8.4, fontweight="bold", color="#7a5b00")
axn.text(0.02, 0.02,
         "A) zęby + zapadka: w górę „klik-klik” jedną ręką.   B) otwory + bolec: trzeba wyciągnąć bolec przy każdej zmianie, za to prostsze do zrobienia i cichsze.",
         fontsize=6.8, va="bottom", color="#222")

fig.savefig("/home/p/git/other/szuflada/koncept/09_listwa_otwory.png", dpi=190)
plt.close(fig)
print("ok 09")
