#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Propozycje ukladow przesel (krzyzulcow) w ramieniu kratownicowym.

Model NIE jest zmieniany - to tylko rysunek porownawczy.
Baza: 6 pasow (4 narozne + para na Y=0), L=122, 2 pola, ramka w srodku.
"""
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Rectangle

import sys
sys.path.insert(0, "/home/p/git/other/szuflada/3d")
from parametry3d import P

L = P["ramie"]["L"]
Y0, Z0 = P["ramie"]["pas_y"], P["ramie"]["pas_z"]
CH = P["ramie"]["pas"]
XM = L / 2

C_RAIL = "#e6bf55"
C_RAIL_D = "#a9821f"
C_DIAG = "#c98f2e"
C_HUB = "#e2e2e2"
C_HUB_D = "#555"
C_TXT = "#111"

FS = 8.6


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


def rail_h(ax, y, x0=0, x1=L, w=CH, color=C_RAIL):
    ax.add_patch(Rectangle((x0, y - w / 2), x1 - x0, w, facecolor=color,
                           edgecolor=C_RAIL_D, lw=0.6, zorder=5))


def diag(ax, p1, p2, color=C_DIAG, lw=1.7, z=7, ls="-"):
    ax.add_line(Line2D([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=lw,
                       solid_capstyle="round", linestyle=ls, zorder=z))


def hubs_top(ax):
    for x in (0, L):
        ax.add_patch(Rectangle((x - 15, -52), 30, 104, facecolor=C_HUB,
                               edgecolor=C_HUB_D, lw=0.7, zorder=3))


def hub_side(ax, x):
    ax.add_patch(Circle((x, 0), 15, facecolor=C_HUB, edgecolor=C_HUB_D,
                        lw=0.8, zorder=3))
    ax.add_patch(Circle((x, 0), 6.2, facecolor="white", edgecolor=C_HUB_D,
                        lw=0.6, zorder=4))


# ---------------------------------------------------------------- uklady
def top_now(ax):
    # pasy
    for y in (-Y0, 0.0, Y0):
        rail_h(ax, y)
    hubs_top(ax)
    # 2 przekatne: zygzak (jak w modelu - "V" na gornej scianie)
    diag(ax, (0, Y0), (XM, -Y0))
    diag(ax, (XM, -Y0), (L, Y0))


def top_x(ax):
    for y in (-Y0, 0.0, Y0):
        rail_h(ax, y)
    hubs_top(ax)
    for x0, x1 in ((0, XM), (XM, L)):
        diag(ax, (x0, -Y0), (x1, Y0))
        diag(ax, (x0, Y0), (x1, -Y0))


def top_diamond(ax):
    for y in (-Y0, 0.0, Y0):
        rail_h(ax, y)
    hubs_top(ax)
    for x in (0, L):
        diag(ax, (x, -Y0), (XM, 0.0))
        diag(ax, (x, Y0), (XM, 0.0))


def side_now(ax):
    for z in (-Z0, Z0):
        rail_h(ax, z)
    hub_side(ax, 0)
    hub_side(ax, L)
    diag(ax, (0, -Z0), (XM, Z0))
    diag(ax, (XM, Z0), (L, -Z0))


def side_x(ax):
    for z in (-Z0, Z0):
        rail_h(ax, z)
    hub_side(ax, 0)
    hub_side(ax, L)
    for x0, x1 in ((0, XM), (XM, L)):
        diag(ax, (x0, -Z0), (x1, Z0))
        diag(ax, (x0, Z0), (x1, -Z0))


# ---------------------------------------------------------------- figura
fig = plt.figure(figsize=(20.0, 14.0), dpi=110)
fig.patch.set_facecolor("white")

cols = [
    ("PRZED", "8 krzyżulców\n(zygzak)", top_now, side_now, "#777777"),
    ("P1 · X", "16 krzyżulców\n+11 cm³/ramię", top_x, side_x, "#1f6f3f"),
    ("P2 · diament", "12 krzyżulców\n+5 cm³/ramię", top_diamond, side_now, "#1f5f8f"),
    ("P3 · X góra/dół", "12 krzyżulców\n+11 cm³/ramię", top_x, side_now, "#8a5a1f"),
]

W = 0.225
for i, (name, note, ftop, fside, col) in enumerate(cols):
    x0 = 0.015 + i * (W + 0.012)
    axT = add_panel(fig, (x0, 0.615, W, 0.27), (-18, L + 18), (-54, 54))
    ftop(axT)
    axT.set_title(f"{name}", fontsize=13.5, weight="bold", color=col, pad=4)
    axT.text(L / 2, 48, "widok z góry (górna ściana)", ha="center", va="top",
             fontsize=7.6, color="#555")
    axS = add_panel(fig, (x0, 0.40, W, 0.17), (-18, L + 18), (-23, 23))
    fside(axS)
    axS.text(L / 2, 20.5, "widok z boku (ściana y = −40)", ha="center", va="top",
             fontsize=7.6, color="#555")
    fig.text(x0 + W / 2, 0.378, note, ha="center", va="top", fontsize=8.4,
             color=col, weight="bold")

# ---------------------------------------------------------------- tabela
axG = fig.add_axes([0.015, 0.03, 0.97, 0.25])
axG.axis("off")
axG.set_xlim(0, 1)
axG.set_ylim(0, 1)

head = ["", "PRZED", "P1 · X", "P2 · diament", "P3 · X góra/dół"]
xs = [0.0, 0.34, 0.50, 0.66, 0.84]
rows = [
    ("krzyżulce", "8", "16", "12", "12"),
    ("wiązka (pasy+skosy)", "~71 cm³", "~90 cm³", "~76 cm³", "~83 cm³"),
    ("ramię A / B", "251 / 203", "262 / 214", "~256 / ~208", "~258 / ~210"),
    ("symetria x=61 / y=0 / z=0", "x=61, obrót", "wszystkie", "x=61 i y=0", "x=61 i y=0"),
    ("charakter", "lekki zygzak", "pełny X, najsztywniejszy", "diament z pasa środkowego", "X na płaskich, boki jak teraz"),
]
h = 0.135
y = 0.965
axG.text(0.0, 1.02, "PORÓWNANIE", fontsize=11.5, weight="bold", va="bottom")
for j, t in enumerate(head):
    axG.text(xs[j] + 0.01, y, t, fontsize=9.0, weight="bold",
             color=["#333", "#777", "#1f6f3f", "#1f5f8f", "#8a5a1f"][j],
             va="center")
y -= h
axG.add_line(Line2D([0, 1], [y + h / 2, y + h / 2], color="#bbb", lw=0.8))
for name, a, b, c, d in rows:
    axG.text(0.0, y, name, fontsize=8.6, va="center", color="#333")
    for j, t in enumerate((a, b, c, d)):
        axG.text(xs[j + 1] + 0.01, y, t, fontsize=8.6, va="center")
    y -= h
    axG.add_line(Line2D([0, 1], [y + h / 2, y + h / 2], color="#eee", lw=0.5))

axG.text(0.0, 0.17,
         "P1 — maksymalna symetria i sztywność skrętna (każde pole = dwa trójkąty); najwięcej druku i podpór.\n"
         "P2 — symetryczny „diament” wykorzystujący parę pasów na Y=0; najlżejszy z symetrycznych, boki bez zmian.\n"
         "P3 — X tylko na szerokich (górnej/dolnej) ścianach; boki zostają jak teraz (zygzak).",
         ha="left", va="center", fontsize=8.2, color="#444", linespacing=1.5)

fig.text(0.5, 0.985, "Przęsła ramienia — propozycje układów krzyżulców",
         ha="center", va="top", fontsize=19, weight="bold")
fig.text(0.5, 0.958, "L = 122 · 6 pasów 8 × 8 · krzyżulce Ø6 · 2 pola · "
                     "wybrano P1 · rysunek porównawczy",
         ha="center", va="top", fontsize=9.6, color="#555")

out = "/home/p/git/other/szuflada/3d/propozycja_przesla.png"
fig.savefig(out, dpi=110, facecolor="white")
print("zapisano", out)
