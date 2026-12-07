#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rysunek luzow i pasowan: przekrój w osi czopa, przekrój ramienia, detal lozyska."""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Rectangle

sys.path.insert(0, "/home/p/git/other/szuflada/3d")
from parametry3d import P

# ---------------------------------------------------------------- parametry
r = P["ramie"]
b = P["baza"]
loz = P["lozysko"]

ZA = b["A"][1]
WOUT = b["y"][1]
WIN = WOUT - b["sciana"]
HY0, HY1 = r["hub_y"]
HUBR = r["hub_d"] / 2
PY, PZ = r["pas_y"], r["pas_z"]
PC, PD = r["pas"], r["skos"]
MID = int(r.get("pas_srodek", 0))
BW, BH = 2 * PY + PC, 2 * PZ + PC
PL0, PL1 = b["plyta_z"]
WZ0, WZ1 = b["z"]
BRo, BRi = loz["D"] / 2, loz["d"] / 2
Dp = loz["D"] + loz["luz"]
hp = loz["B"] + loz["zapas"]
BOSSo, BOSSi = 7.25, 6.25
BOSS_END = abs(HY0) - 0.2   # czoło pierścienia (0,2 mm w łożysko)
BOSS_LEN = WIN - BOSS_END
GAP = WIN - abs(HY1)
TOP = ZA + HUBR
# pierscienie lozyska 6801 (przyblizone, wg katalogu)
R_IN, R_OUT = 7.8, 8.7
R_BALL = 0.45

# ---------------------------------------------------------------- kolory
CZ = "#1d1d1d"
C_FRAME = "#eae7de"
C_FRAME_H = "#aca48e"
C_ARM = "#f1e3bd"
C_ARM_H = "#b8a162"
C_BRG = "#d7e4f5"
C_BRG_H = "#7c9bc2"
C_BOSS = "#eeae91"
C_SHAFT = "#a3a3a3"
C_DIM = "#101010"

FS = 10.5


def add_panel(fig, rect, xlim, ylim):
    fx, fy, fw, fh = rect
    fig_w, fig_h = fig.get_size_inches()
    bw, bh = fw * fig_w, fh * fig_h
    dw, dh = xlim[1] - xlim[0], ylim[1] - ylim[0]
    sc = min(bw / dw, bh / dh)
    w, h = dw * sc, dh * sc
    ax = fig.add_axes([fx + (fw - w / fig_w) / 2, fy + (fh - h / fig_h) / 2,
                       w / fig_w, h / fig_h])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return ax


def title(ax, main, sub=None, fs=13.0):
    p = ax.get_position()
    fig.text(p.x0 + p.width / 2, p.y1 + 0.020, main, ha="center", va="bottom",
             fontsize=fs, weight="bold", color=CZ)
    if sub:
        fig.text(p.x0 + p.width / 2, p.y1 + 0.002, sub, ha="center", va="bottom",
                 fontsize=9.5, color="#4d4d4d", style="italic")


def rect(ax, y0, z0, y1, z1, fc, ec=CZ, lw=0.9, hatch=None, z=2, alpha=1.0):
    ax.add_patch(Rectangle((y0, z0), y1 - y0, z1 - z0, facecolor=fc,
                           edgecolor=ec, lw=lw, hatch=hatch, zorder=z, alpha=alpha))


def dim_h(ax, x1, x2, y, label, fs=FS, dy=0.55, up=True, color=C_DIM,
          exts=(), lw=1.0, tx=None, from_z=None):
    ax.annotate("", xy=(x1, y), xytext=(x2, y), zorder=20,
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=9))
    for x in exts:
        if from_z is None:
            ax.add_line(Line2D([x, x], [y - 1.4, y + 1.4], color=color, lw=0.5, zorder=19))
        else:
            ax.add_line(Line2D([x, x], [from_z, y + (0.9 if up else -0.9)],
                               color=color, lw=0.5, zorder=19))
    ax.text((x1 + x2) / 2 if tx is None else tx, y + (dy if up else -dy), label,
            ha="center", va="bottom" if up else "top", fontsize=fs, color=color,
            zorder=21, bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.92))


def dim_v(ax, z1, z2, x, label, fs=FS, dx=0.6, left=True, color=C_DIM, lw=1.0):
    ax.annotate("", xy=(x, z1), xytext=(x, z2), zorder=20,
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=9))
    ax.text(x + (-dx if left else dx), (z1 + z2) / 2, label,
            ha="right" if left else "left", va="center", fontsize=fs,
            color=color, rotation=90, zorder=21,
            bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.92))


def lead(ax, text, xy, xytext, fs=9.2, color=CZ, ha="left", rad=0.15):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color,
                ha=ha, va="center", zorder=22,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=0.75,
                                shrinkA=2, shrinkB=1, mutation_scale=7,
                                connectionstyle=f"arc3,rad={rad}"),
                bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))


# ---------------------------------------------------------------- figura
fig = plt.figure(figsize=(17.0, 13.4), dpi=110)
fig.patch.set_facecolor("white")

# ================================================================ A-A
axA = add_panel(fig, (0.015, 0.475, 0.97, 0.405), (-132, 132), (-80, -8))

rect(axA, -WOUT, WZ0, -WIN, WZ1, C_FRAME, hatch="///")
rect(axA, WIN, WZ0, WOUT, WZ1, C_FRAME, hatch="///")
rect(axA, -WOUT, PL0, WOUT, PL1, C_FRAME, hatch="///")
rect(axA, HY0, ZA - HUBR, HY1, ZA + HUBR, C_ARM, hatch="\\\\", lw=1.1)

for s in (-1, 1):
    y0, y1 = sorted((s * HY1, s * (HY1 - loz["B"])))
    rect(axA, y0, ZA + BRi, y1, ZA + BRo, C_BRG, hatch="..", lw=0.8, z=5)
    rect(axA, y0, ZA - BRo, y1, ZA - BRi, C_BRG, hatch="..", lw=0.8, z=5)
    yb0, yb1 = sorted((s * WIN, s * BOSS_END))
    rect(axA, yb0, ZA + BOSSi, yb1, ZA + BOSSo, C_BOSS, lw=0.6, z=6)
    rect(axA, yb0, ZA - BOSSo, yb1, ZA - BOSSi, C_BOSS, lw=0.6, z=6)

rect(axA, -96, ZA - BRi, 96, ZA + BRi, C_SHAFT, ec="#5a5a5a", lw=0.7, z=7)
axA.add_line(Line2D([-120, 120], [ZA, ZA], color="#777777", lw=0.7,
                    ls=(0, (10, 3, 2, 3)), zorder=8))

# --- wymiary
dim_h(axA, -WIN, HY0, -31.5, "%s" % f"{GAP:.1f}".replace(".", ","), exts=(-WIN, HY0))
dim_h(axA, HY1, WIN, -31.5, "%s" % f"{GAP:.1f}".replace(".", ","), exts=(HY1, WIN))
dim_v(axA, TOP, PL0, 1.0, f"{PL0 - TOP:.1f}".replace(".", ","), left=False)
dim_v(axA, ZA - HUBR, ZA + HUBR, 40.0, f"Ø{HUBR * 2:.0f}", left=False)
dim_v(axA, ZA - BRo, ZA + BRo, 72.4, "Ø21", left=False)
dim_h(axA, -WOUT, -WIN, WZ0 - 3.0, f"{WOUT - WIN:.0f}", exts=(-WOUT, -WIN),
      dy=-0.5, up=False)
dim_h(axA, WIN, WOUT, WZ0 - 3.0, f"{WOUT - WIN:.0f}", exts=(WIN, WOUT),
      dy=-0.5, up=False)

# --- opisy
axA.text(-56, -16.8, f"płyta ramy {PL1 - PL0:.1f}".replace(".", ","), ha="center", va="center", fontsize=9.5,
         zorder=23, bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.9))
lead(axA, f"czop Ø12 h6", (-97.0, ZA - 0.4), (-129.0, -62.0), fs=9.2)
lead(axA, f"tuleja Ø{HUBR * 2:.0f} × {HY1 - HY0:.0f}", (42.0, ZA - 17.4),
     (42.0, -74.0),
     fs=9.2)

# --- odsylacz do detalu
title(axA, "A–A   przekrój w osi czopa (płaszczyzna Y–Z, przez pivot A)",
      f"tuleja {HY1 - HY0:.0f} mm w ramie {2 * WOUT:.0f} mm  →  "
      f"{GAP:.1f} mm luzu z każdej strony".replace(".", ","), fs=13.5)

fig.text(0.5, 0.455,
         f"Poza przekrojem: sektor blokady (y {P['blokada']['y'][0]:.0f}…"
         f"{P['blokada']['y'][1]:.0f}) ma {WIN - P['blokada']['y'][1]:.1f} mm do ściany ramy  ·  "
         f"kratownica {BW:.0f} mm ma {WIN - BW / 2:.1f} mm do ścian (patrz B–B)  ·  "
         "łożysko i pierścień dystansowy — detal D".replace(".", ","),
         ha="center", va="center", fontsize=9.5, color="#4d4d4d")

# ================================================================ B-B
axB = add_panel(fig, (0.015, 0.095, 0.44, 0.315), (-118, 118), (-74, -8))

rect(axB, -WOUT, WZ0, -WIN, WZ1, C_FRAME, hatch="///")
rect(axB, WIN, WZ0, WOUT, WZ1, C_FRAME, hatch="///")
rect(axB, -WOUT, PL0, WOUT, PL1, C_FRAME, hatch="///")
# ramka w srodku: prety Y na z=+-PZ, prety Z na y=+-PY
for sz in (-1, 1):
    rect(axB, -PY, ZA + sz * PZ - PD / 2, PY, ZA + sz * PZ + PD / 2,
         C_ARM, ec=C_ARM_H, lw=0.6, z=4)
for sy in (-1, 1):
    rect(axB, sy * PY - PD / 2, ZA - PZ, sy * PY + PD / 2, ZA + PZ,
         C_ARM, ec=C_ARM_H, lw=0.6, z=4)
# 4 pasy narozne + para pasow na y=0 (gora i dol)
for sy in (-1, 1):
    for sz in (-1, 1):
        rect(axB, sy * PY - PC / 2, ZA + sz * PZ - PC / 2,
             sy * PY + PC / 2, ZA + sz * PZ + PC / 2,
             C_ARM, ec=CZ, lw=1.0, hatch="\\\\", z=5)
if MID:
    for sz in (-1, 1):
        rect(axB, -PC / 2, ZA + sz * PZ - PC / 2, PC / 2, ZA + sz * PZ + PC / 2,
             C_ARM, ec=CZ, lw=1.0, hatch="\\\\", z=5)

dim_h(axB, -WIN, -BW / 2, ZA + 5.0, f"{WIN - BW / 2:.1f}".replace(".", ","),
      exts=(-WIN, -BW / 2))
dim_h(axB, BW / 2, WIN, ZA + 5.0, f"{WIN - BW / 2:.1f}".replace(".", ","),
      exts=(BW / 2, WIN))
dim_v(axB, ZA - BH / 2, ZA + BH / 2, 74.0, f"{BH:.0f}", left=False)
dim_h(axB, -BW / 2, BW / 2, ZA - BH / 2 - 3.0, f"{BW:.0f}",
      exts=(-BW / 2, BW / 2), dy=-0.5, up=False)
dim_h(axB, WIN, WOUT, WZ0 - 3.0, f"{WOUT - WIN:.0f}", exts=(WIN, WOUT),
      dy=-0.5, up=False)
dim_h(axB, -WOUT, -WIN, WZ0 - 3.0, f"{WOUT - WIN:.0f}", exts=(-WOUT, -WIN),
      dy=-0.5, up=False)
dim_v(axB, TOP, PL0, 46.0, f"{PL0 - TOP:.1f}".replace(".", ","), left=False)

for s in (-1, 1):
    axB.text(s * (WOUT - 3.0), -45.0, f"ściana {WOUT - WIN:.0f}", ha="center",
             va="center", fontsize=9.0, rotation=90, zorder=23,
             bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))

title(axB, "B–B   przekrój poprzeczny ramienia", "widok wzdłuż osi ramienia", fs=12.5)

# ================================================================ detal D
axD = add_panel(fig, (0.455, 0.090, 0.525, 0.325), (-HY1 - 11.5, -HY1 + 11.5),
                (-41.5, -28.5))

rect(axD, -HY1 - 23.0, WZ0, -WIN, WZ1, C_FRAME, hatch="///")
rect(axD, -HY1, ZA - HUBR, -HY1 + 11.0, ZA + HUBR, C_ARM, hatch="\\\\", lw=1.1)
rect(axD, -HY1, ZA - 12.6, -HY1 + hp - 0.4, ZA + BRo + 0.1, "white", ec="none", z=3)

# lozysko: pierscien wewnetrzny, kule, zewnetrzny
rect(axD, -HY1, ZA + BRi, -HY1 + loz["B"], ZA + R_IN, C_BRG, hatch="..", lw=0.8, z=5)
rect(axD, -HY1, ZA + R_OUT, -HY1 + loz["B"], ZA + BRo, C_BRG, hatch="..", lw=0.8, z=5)
axD.add_patch(Circle((-HY1 + loz["B"] / 2, ZA + (R_IN + R_OUT) / 2), R_BALL,
                     facecolor="white", edgecolor="#3f5b7d", lw=1.0, zorder=6))
# pierscien dystansowy
rect(axD, -WIN, ZA + BOSSi, -BOSS_END, ZA + BOSSo, C_BOSS, ec="#8c4a2f", lw=1.0, z=7)
# czop
rect(axD, -HY1 - 23.0, ZA - BRi, -HY1 + 11.0, ZA + BRi, C_SHAFT,
     ec="#5a5a5a", lw=0.7, z=8)
axD.add_line(Line2D([-HY1 - 21.0, -HY1 + 10.0], [ZA, ZA], color="#777777", lw=0.7,
                    ls=(0, (10, 3, 2, 3)), zorder=9))

# --- wymiary
dim_h(axD, -WIN, -BOSS_END, -33.8, "4,2", exts=(-WIN, -BOSS_END), dy=0.25, fs=9.0,
      tx=-(WIN + BOSS_END) / 2, from_z=ZA + BOSSo)
dim_h(axD, -HY1, -HY1 + loz["B"], -32.2, "5,0", exts=(-HY1, -HY1 + loz["B"]),
      dy=0.25, fs=9.0, tx=-HY1 + loz["B"] / 2, from_z=ZA + BRo)
dim_v(axD, ZA + BOSSi, ZA + BOSSo, -BOSS_END - 1.4, "1,0", left=True, dx=-0.22,
      fs=8.2)

# --- opis
lead(axD, "pierścień dystansowy Ø14,5 × 4,2 (wydruk)",
     (-WIN + 1.2, ZA + BOSSo), (-HY1 - 10.5, -40.5), fs=8.8, rad=-0.15, ha="left")

title(axD, "D   detal — pierścień dystansowy", "skala ok. 9 : 1", fs=12.5)
pD = axD.get_position()
fig.text(pD.x0 + pD.width / 2, pD.y0 - 0.020,
         "Pierścień opiera się o czoło pierścienia wewnętrznego (w modelu 0,2 mm zakładki = gwarancja styku).\n"
         "Pierścień zewnętrzny łożyska jest wolny — ramię nie przesuwa się osiowo, a obraca bez tarcia o ściany.",
         ha="center", va="top", fontsize=8.6, color="#4d4d4d")

# ================================================================ legenda
handles = [
    Rectangle((0, 0), 1, 1, fc=C_FRAME, ec=C_FRAME_H, hatch="///", label="rama (ściany, płyta)"),
    Rectangle((0, 0), 1, 1, fc=C_ARM, ec=C_ARM_H, hatch="\\\\", label="ramię / tuleja"),
    Rectangle((0, 0), 1, 1, fc=C_BRG, ec=C_BRG_H, hatch="..", label="łożysko 6801-2RS"),
    Rectangle((0, 0), 1, 1, fc=C_BOSS, ec="#8c4a2f", label="pierścień dystansowy"),
    Rectangle((0, 0), 1, 1, fc=C_SHAFT, ec="#5a5a5a", label="czop Ø12 h6"),
]
fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.004),
           ncol=5, frameon=False, fontsize=9.5, handlelength=1.3,
           handleheight=0.8, columnspacing=1.6)

fig.text(0.5, 0.988, "Podnośnik klawiatury — luzy i pasowania czopów",
         ha="center", va="top", fontsize=17, weight="bold")
fig.text(0.5, 0.963, "wymiary w mm  ·  dane z szuflada/3d/parametry3d.py  ·  "
                     "A–A i B–B w skali 1:1",
         ha="center", va="top", fontsize=9.5, color="#555555")

fig.savefig("/home/p/git/other/szuflada/3d/luzy.png", dpi=110, facecolor="white")
print("zapisano luzy.png")
