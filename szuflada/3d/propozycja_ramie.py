#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Propozycja: ramie jako kratownica zamiast pelnej belki.

Rysuje dwa warianty (4 pasy / 3 pasy) + przekroje + tabele.
Geometria jest ta sama, ktora zostala policzona w prototypie FreeCAD:
    A (4 pasy, z sektorem): 248 cm3  (bylo 348)
    B (3 pasy, z sektorem): 229 cm3  (bylo 348)
"""
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Polygon, Rectangle, Arc, Wedge

import sys
sys.path.insert(0, "/home/p/git/other/szuflada/3d")
from parametry3d import P

# ---------------------------------------------------------------- parametry
L = P["ramie"]["L"]              # 122
HUBR = P["ramie"]["hub_d"] / 2   # 15
HY0, HY1 = P["ramie"]["hub_y"]   # -65, 65
BAY = L / 2
CH, DG = 8.0, 6.0                # pas, krzyzulec
Y0, Z0 = 40.0, 11.0              # polowa rozstawu pasow
SECY = P["blokada"]["y"]         # 47..65 (tylko ramie A)

C_CH = "#e6bf55"
C_CH_D = "#b08a24"
C_HUB = "#d8d8d8"
C_HUB_D = "#3a3a3a"
C_DIM = "#111111"
C_DIAG = "#c98f2e"
C_FAR = "#9a8a66"

FS = 9.0


# ---------------------------------------------------------------- narzedzia
def add_panel(fig, rect, xlim, ylim):
    fx, fy, fw, fh = rect
    fw_in, fh_in = fig.get_size_inches()
    bw, bh = fw * fw_in, fh * fh_in
    dw, dh = xlim[1] - xlim[0], ylim[1] - ylim[0]
    sc = min(bw / dw, bh / dh)
    w, h = dw * sc, dh * sc
    ax = fig.add_axes([fx + (fw - w / fw_in) / 2, fy + (fh - h / fh_in) / 2,
                       w / fw_in, h / fh_in])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return ax


def strut(ax, p1, p2, w, fc=C_DIAG, ec=C_CH_D, lw=0.7, z=5, alpha=1.0):
    """Pret o srednicy w miedzy punktami p1, p2 (2D)."""
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    px, py = -uy * w / 2, ux * w / 2
    pts = [(x1 + px, y1 + py), (x2 + px, y2 + py),
           (x2 - px, y2 - py), (x1 - px, y1 - py)]
    ax.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor=ec,
                         lw=lw, zorder=z, alpha=alpha))


def band(ax, x0, x1, y0, y1, fc=C_CH, ec=C_CH_D, lw=0.8, z=6, ls="-",
         alpha=1.0):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=fc,
                           edgecolor=ec, lw=lw, linestyle=ls, zorder=z,
                           alpha=alpha))


def dim_h(ax, x1, x2, y, label, fs=FS, dy=0.8, up=True, exts=(), color=C_DIM):
    ax.annotate("", xy=(x1, y), xytext=(x2, y), zorder=20,
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=0.8,
                                shrinkA=0, shrinkB=0, mutation_scale=7))
    for x in exts:
        ax.add_line(Line2D([x, x], [y - 2.0, y + 2.0], color=color, lw=0.5,
                           zorder=19))
    ax.text((x1 + x2) / 2, y + (dy if up else -dy), label, ha="center",
            va="bottom" if up else "top", fontsize=fs, color=color, zorder=21,
            bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))


def dim_v(ax, y1, y2, x, label, fs=FS, dx=0.8, left=True, exts=(),
          color=C_DIM):
    ax.annotate("", xy=(x, y1), xytext=(x, y2), zorder=20,
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=0.8,
                                shrinkA=0, shrinkB=0, mutation_scale=7))
    for y in exts:
        ax.add_line(Line2D([x - 2.0, x + 2.0], [y, y], color=color, lw=0.5,
                           zorder=19))
    ax.text(x + (-dx if left else dx), (y1 + y2) / 2, label,
            ha="right" if left else "left", va="center", fontsize=fs,
            color=color, rotation=90, zorder=21,
            bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))


def hub(ax, x, z=0.0, lw=1.1):
    ax.add_patch(Circle((x, z), HUBR, facecolor=C_HUB, edgecolor=C_HUB_D,
                        lw=lw, zorder=8))
    ax.add_patch(Circle((x, z), P["lozysko"]["D"] / 2, fill=False,
                        ls=(0, (3, 2)), ec="#555", lw=0.8, zorder=9))
    ax.add_patch(Circle((x, z), P["lozysko"]["d"] / 2, facecolor="white",
                        edgecolor="#333", lw=0.7, zorder=9))


def chord_end(ax, x, z, sgn_y=1, dashed=False):
    """Zaznaczenie konca pasa w tulei."""
    ax.add_patch(Circle((x, z), CH / 2, facecolor=C_CH,
                        edgecolor=C_CH_D, lw=0.5, ls="--" if dashed else "-",
                        zorder=9))


# ================================================================ figura
fig = plt.figure(figsize=(20.0, 13.5), dpi=110)
fig.patch.set_facecolor("white")

# ---------------------------------------------------------------- A: bok
axA = add_panel(fig, (0.015, 0.50, 0.48, 0.34), (-26, 148), (-34, 34))

# dalekie pasy (y=+40) - kreskowane
for zs in (Z0, -Z0):
    band(axA, 0, L, zs - CH / 2, zs + CH / 2, fc="none", ec=C_FAR, lw=0.8,
         ls=(0, (3, 2)), z=4)
# dalekie skosy
for p1, p2 in (((0, -Z0), (BAY, Z0)), ((BAY, Z0), (L, -Z0))):
    strut(axA, p1, p2, DG, fc="none", ec=C_FAR, lw=0.8, z=4)

# tuleje
hub(axA, 0)
hub(axA, L)

# bliskie pasy (y=-40); para srodkowa (y=0) chowa sie w nich w tym widoku
for zs in (Z0, -Z0):
    band(axA, 0, L, zs - CH / 2, zs + CH / 2, z=6)
# bliskie skosy
for p1, p2 in (((0, -Z0), (BAY, Z0)), ((BAY, Z0), (L, -Z0))):
    strut(axA, p1, p2, DG, z=5)
# ramka w srodku (slupki Z, y=-40 widoczne, y=+40 kreskowane)
band(axA, BAY - DG / 2, BAY + DG / 2, -Z0, Z0, fc=C_DIAG, ec=C_CH_D, z=5)
band(axA, BAY - 3, BAY + 3, -Z0, Z0, fc="none", ec=C_FAR, lw=0.8,
     ls=(0, (3, 2)), z=4)

# wymiary
dim_h(axA, 0, L, -26.0, f"L {L:.0f}", exts=(0, L))
dim_v(axA, -Z0, Z0, 138.0, f"{2 * Z0:.0f}", exts=(-Z0, Z0))
dim_v(axA, -HUBR, HUBR, -14.0, "Ø30", left=True)
axA.text(61, 20.5, "pas 8 × 8", ha="center", va="bottom", fontsize=FS,
         color=C_CH_D, zorder=22)
axA.annotate("krzyżulec Ø6", xy=(22, 5.5), xytext=(30, 26), fontsize=FS,
             ha="left", va="center", color=C_DIAG, zorder=22,
             arrowprops=dict(arrowstyle="-|>", color=C_DIAG, lw=0.8,
                             shrinkA=1, shrinkB=1, mutation_scale=7,
                             connectionstyle="arc3,rad=0.2"),
             bbox=dict(fc="white", ec="none", pad=0.25, alpha=0.9))
axA.text(-24, 30.0, "A — 4 + 2 PASY (skrzynka) · widok z boku, 1:1", ha="left",
         va="top", fontsize=12.0, weight="bold")
axA.text(-24, -31.0, "widok na ścianę y = −40 · przekrój pokazuje 6 pasów",
         ha="left", va="bottom", fontsize=8.4, color="#555")

# ---------------------------------------------------------------- A: przekroj
axS = add_panel(fig, (0.515, 0.545, 0.18, 0.30), (-52, 70), (-40, 40))

# sektor (tylko ramie A)
sy0, sy1 = SECY
axS.add_patch(Rectangle((sy0, -30), sy1 - sy0, 60, facecolor="none",
                        edgecolor="#8a5a3b", lw=1.0, ls=(0, (4, 2)), zorder=2))
axS.text((sy0 + sy1) / 2, 32.5, f"sektor\n{sy0:.0f}…{sy1:.0f}", ha="center",
         va="bottom", fontsize=7.4, color="#8a5a3b")

# tuleja w tle (obrys Ø30 w osi X)
axS.add_patch(Circle((0, 0), HUBR, fill=False, ec="#bbb", lw=0.9,
                     ls=(0, (2, 2)), zorder=1))

# 4 pasy narozne + para na y=0 (gora i dol)
for yy in (-Y0, Y0):
    for zz in (-Z0, Z0):
        axS.add_patch(Rectangle((yy - CH / 2, zz - CH / 2), CH, CH,
                                facecolor=C_CH, edgecolor=C_CH_D, lw=0.9,
                                zorder=7))
for zz in (-Z0, Z0):
    axS.add_patch(Rectangle((-CH / 2, zz - CH / 2), CH, CH,
                            facecolor=C_CH, edgecolor=C_CH_D, lw=0.9, zorder=7))
# ramka (6 mm)
for zz in (-Z0, Z0):
    axS.add_patch(Rectangle((-Y0, zz - DG / 2), 2 * Y0, DG, facecolor=C_DIAG,
                            edgecolor=C_CH_D, lw=0.6, zorder=5))
for yy in (-Y0, Y0):
    axS.add_patch(Rectangle((yy - DG / 2, -Z0), DG, 2 * Z0, facecolor=C_DIAG,
                            edgecolor=C_CH_D, lw=0.6, zorder=5))

dim_h(axS, -Y0, Y0, -27.0, "80", exts=(-Y0, Y0))
dim_v(axS, -Z0, Z0, 47.0, "22", left=False, exts=(-Z0, Z0))
axS.text(0, 18.5, "w obrysie tulei Ø30 (z ±15)", ha="center", va="bottom",
         fontsize=7.6, color="#444")
axS.text(-52, 37, "A–A · przekrój w środku", ha="left", va="top",
         fontsize=10.0, weight="bold")

# ---------------------------------------------------------------- B: bok
axB = add_panel(fig, (0.015, 0.16, 0.48, 0.30), (-26, 148), (-34, 34))

# dalekie
for zs in (Z0, -Z0):
    band(axB, 0, L, zs - CH / 2, zs + CH / 2, fc="none", ec=C_FAR, lw=0.8,
         ls=(0, (3, 2)), z=4)
# tuleje
hub(axB, 0)
hub(axB, L)
# bliskie pasy
for zs in (Z0, -Z0):
    band(axB, 0, L, zs - CH / 2, zs + CH / 2, z=6)
# skosy widoczne (sciany boczne) + ramka (skosne slupki)
# przekatne scian: z -Z0 do +Z0 (w widoku obie sciany pokrywaja sie)
strut(axB, (0, -Z0), (BAY, Z0), DG, z=5)
strut(axB, (BAY, Z0), (L, -Z0), DG, z=5)
# ramka w srodku: skosne slupki (0,+Z0)->(+-Y0,-Z0) w widoku to linie do -Z0
strut(axB, (BAY, Z0), (BAY, -Z0), DG, z=5)

dim_h(axB, 0, L, -26.0, f"L {L:.0f}", exts=(0, L))
dim_v(axB, -Z0, Z0, 138.0, f"{2 * Z0:.0f}", exts=(-Z0, Z0))
dim_v(axB, -HUBR, HUBR, -14.0, "Ø30", left=True)
axB.text(61, 20.5, "pas 8 × 8", ha="center", va="bottom", fontsize=FS,
         color=C_CH_D, zorder=22)
axB.text(-24, 30.0, "B — 3 PASY (trójkąt) · widok z boku, 1:1", ha="left",
         va="top", fontsize=12.0, weight="bold")
axB.text(-24, -31.0, "lżejsza o ~20 cm³; pas górny w osi Y, dwa dolne na ±40",
         ha="left", va="bottom", fontsize=8.4, color="#555")

# ---------------------------------------------------------------- B: przekroj
axT = add_panel(fig, (0.515, 0.185, 0.16, 0.26), (-54, 54), (-40, 40))
axT.add_patch(Circle((0, 0), HUBR, fill=False, ec="#bbb", lw=0.9,
                     ls=(0, (2, 2)), zorder=1))
for yy, zz in ((0, Z0), (-Y0, -Z0), (Y0, -Z0)):
    axT.add_patch(Rectangle((yy - CH / 2, zz - CH / 2), CH, CH,
                            facecolor=C_CH, edgecolor=C_CH_D, lw=0.9, zorder=7))
# ramka trojkatna
for p1, p2 in (((-Y0, -Z0), (Y0, -Z0)), ((0, Z0), (-Y0, -Z0)),
               ((0, Z0), (Y0, -Z0))):
    strut(axT, p1, p2, DG, z=5)

dim_h(axT, -Y0, Y0, -27.0, "80", exts=(-Y0, Y0))
dim_v(axT, -Z0, Z0, 47.0, "22", left=False, exts=(-Z0, Z0))
axT.text(-52, 37, "B–B · przekrój w środku", ha="left", va="top",
         fontsize=10.0, weight="bold")

# ---------------------------------------------------------------- tabela
axG = fig.add_axes([0.70, 0.02, 0.285, 0.90])
axG.axis("off")
axG.set_xlim(0, 1)
axG.set_ylim(0, 1)

axG.text(0.0, 0.995, "CO WYBRAĆ", ha="left", va="top", fontsize=13,
         weight="bold")

rows = [
    ("", "A · 4+2 pasy", "B · 3 pasy"),
    ("pasy", "6 × 8 × 8 (4+2)", "3 × 8 × 8"),
    ("krzyżulce", "8 × Ø6", "6 × Ø6"),
    ("ramka środkowa", "4 pręty Ø6", "3 pręty Ø6"),
    ("obrys (Y × Z)", "88 × 30", "88 × 30"),
    ("wiązka", "~71 cm³", "~43 cm³"),
    ("ramię A (sektor)", "251 cm³", "229 cm³"),
    ("ramię B", "203 cm³", "181 cm³"),
    ("było: ramię A / B", "348 / 302 cm³", ""),
    ("skręcanie", "skrzynka zamk.", "trójkąt zamk."),
    ("zapas na wyboczenie", "> 200×", "> 200×"),
    ("druk na płasko", "2 + 2 podpory", "1 podpora"),
    ("ocena", "najsztywniejsza", "najlżejsza"),
]
h = 0.048
y = 0.945
for i, (a, b, c) in enumerate(rows):
    if i == 0:
        axG.text(0.0, y, a, fontsize=8.4, weight="bold", color="#555", va="center")
        axG.text(0.44, y, b, fontsize=8.8, weight="bold", va="center")
        axG.text(0.76, y, c, fontsize=8.8, weight="bold", va="center")
    else:
        axG.text(0.0, y, a, fontsize=8.0, va="center", color="#333")
        axG.text(0.44, y, b, fontsize=8.2, va="center")
        axG.text(0.76, y, c, fontsize=8.2, va="center")
    axG.add_line(Line2D([0, 1], [y - h / 2, y - h / 2], color="#ddd", lw=0.4))
    y -= h

y -= 0.01
axG.add_patch(Rectangle((0.0, 0.135), 1.0, 0.185, facecolor="#fff6e0",
                        edgecolor="#e0b64a", lw=1.0))
axG.text(0.04, 0.315,
         "REKOMENDACJA: A — 4+2 pasy\n"
         "Pasy 8 × 8 na (±40, ±11) + para na Y=0 (góra/dół),\n"
         "krzyżulce Ø6, 2 pola i ramka; tuleje Ø30 bez zmian.\n"
         "Zamknięta skrzynka = najsztywniejsza na skręcanie\n"
         "i symetryczna; ~3× mniej materiału w belce.\n"
         "\n"
         "Obciążenie ~170 N/ramię (ręce 150 N, 26°);\n"
         "zapas na wyboczenie > 200×.\n"
         "Tuleje Ø30 × 130 to ~184 cm³ z 251 — następny\n"
         "kandydat do odchudzenia.",
         ha="left", va="top", fontsize=8.0, color="#7a5a10", linespacing=1.45)

# ---------------------------------------------------------------- tytul
fig.text(0.5, 0.985, "Ramię — propozycja: kratownica zamiast pełnej belki",
         ha="center", va="top", fontsize=19, weight="bold")
fig.text(0.5, 0.958, "L = 122 mm · tuleje Ø30 · pasy 8 × 8 · krzyżulce Ø6 · "
                     "wymiary w mm · skala 1:1 · wizualizacja 3D: propozycja_3d.png",
         ha="center", va="top", fontsize=9.8, color="#555")

out = "/home/p/git/other/szuflada/3d/propozycja_ramie.png"
fig.savefig(out, dpi=110, facecolor="white")
print("zapisano", out)
