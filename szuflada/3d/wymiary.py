#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rysunek pogladowy z wszystkimi wymiarami i nazwanymi kodami.

Kody: S = sruby, R = rama, W = wspornik, H = wysokosci.
"""
import math
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Rectangle

sys.path.insert(0, "/home/p/git/other/szuflada/3d")
from parametry3d import P

b, r, pl, bl = P["baza"], P["ramie"], P["platforma"], P["blokada"]
ZA = b["A"][1]
HUB = r["hub_d"] / 2
YY0, YY1 = b["y"]                 # -75 .. 75
YI0, YI1 = YY0 + b["sciana"], YY1 - b["sciana"]
IY = b["insert_y"]                # 65
WY0, WY1 = pl["y"]

C_RED = "#b3261e"
C_FRAME = "#eceadf"
C_PLAT = "#efe2c2"
C_TXT = "#111111"
C_HID = "#8a5a3b"
FS = 8.8
PX = b["A"][0] + bl["r_holes"] * math.cos(math.radians(bl["pin_kat"]))
PZ = b["A"][1] + bl["r_holes"] * math.sin(math.radians(bl["pin_kat"]))


def add_panel(fig, rect, xlim, ylim):
    fx, fy, fw, fh = rect
    w_in, h_in = fig.get_size_inches()
    bw, bh = fw * w_in, fh * h_in
    dw, dh = xlim[1] - xlim[0], ylim[1] - ylim[0]
    sc = min(bw / dw, bh / dh)
    w, h = dw * sc, dh * sc
    ax = fig.add_axes([fx + (fw - w / w_in) / 2, fy + (fh - h / h_in) / 2,
                       w / w_in, h / h_in])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return ax


def rect(ax, x0, y0, x1, y1, fc="none", ec=C_TXT, lw=0.9, ls="-", hatch=None, z=2):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=fc, edgecolor=ec,
                           lw=lw, linestyle=ls, hatch=hatch, zorder=z))


def dim_h(ax, x1, x2, y, label, code="", fs=FS, dy=1.0, up=True, ext=(),
          color=C_TXT, lw=0.8, tx=None):
    ax.annotate("", xy=(x1, y), xytext=(x2, y), zorder=20,
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=7))
    for x, yf in ext:
        ax.add_line(Line2D([x, x], [yf, y + (1.4 if up else -1.4)], color=color,
                           lw=0.45, zorder=19))
    txt = f"{code} {label}" if code else label
    ax.text((x1 + x2) / 2 if tx is None else tx, y + (dy if up else -dy), txt,
            ha="center", va="bottom" if up else "top", fontsize=fs, color=color,
            zorder=21, bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))


def dim_v(ax, y1, y2, x, label, code="", fs=FS, dx=1.0, left=True, ext=(),
          color=C_TXT, lw=0.8):
    ax.annotate("", xy=(x, y1), xytext=(x, y2), zorder=20,
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=7))
    for y, xf in ext:
        ax.add_line(Line2D([xf, x + (-1.4 if left else 1.4)], [y, y], color=color,
                           lw=0.45, zorder=19))
    txt = f"{code} {label}" if code else label
    ax.text(x + (-dx if left else dx), (y1 + y2) / 2, txt,
            ha="right" if left else "left", va="center", fontsize=fs,
            color=color, rotation=90, zorder=21,
            bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))


def lead(ax, text, xy, xytext, fs=8.2, color=C_TXT, ha="left", rad=0.15):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color, ha=ha,
                va="center", zorder=22,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=0.7,
                                shrinkA=1, shrinkB=1, mutation_scale=6,
                                connectionstyle=f"arc3,rad={rad}"),
                bbox=dict(fc="white", ec="none", pad=0.25, alpha=0.92))


def code_tag(ax, x, y, txt, ha="center", va="center", fs=8.2, color=C_TXT):
    ax.text(x, y, txt, ha=ha, va=va, fontsize=fs, color=color, zorder=30,
            bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=color, lw=0.6))


def ctext(ax, x, y, code, val, fs=8.0, color=C_TXT, ha="center", va="center"):
    ax.text(x, y, f"{code} {val}", fontsize=fs, color=color, ha=ha, va=va,
            zorder=25, bbox=dict(fc="white", ec="none", pad=0.2, alpha=0.85))


# ================================================================ figura
fig = plt.figure(figsize=(25.5, 18.0), dpi=115)
fig.patch.set_facecolor("white")

# ================================================================ A — RAMA
axA = add_panel(fig, (0.005, 0.44, 0.325, 0.53), (-84, 196), (-134, 130))

rect(axA, -30, YY0, 150, YY1, C_FRAME, lw=1.5, z=2)
for y in (YI0, YI1):
    axA.add_line(Line2D([-30, 150], [y, y], color="#666", lw=0.9,
                        ls=(0, (6, 3)), zorder=6))
rect(axA, PX - 22, YI1, PX + 22, YY1, "none", C_HID, 1.1, (0, (4, 2)), z=6)
for px in (0, b["B"][0]):
    axA.add_patch(Circle((px, ZA), HUB, fill=False, ec=C_HID, lw=0.9,
                         ls=(0, (4, 2)), zorder=6))
    axA.add_patch(Circle((px, ZA), 6.25, fill=False, ec=C_HID, lw=0.8,
                         ls=(0, (4, 2)), zorder=6))
    for dx, dz in ((15, 0), (0, 15)):
        axA.add_line(Line2D([px - dx, px + dx], [ZA - dz, ZA + dz], color=C_HID,
                            lw=0.5, ls=(0, (9, 2, 2, 2)), zorder=6))
for sx in b["insert_x"]:
    for sy in (b["insert_y"], -b["insert_y"]):
        axA.add_patch(Circle((sx, sy), 3.1, facecolor=C_RED, edgecolor="#5a120e",
                             lw=0.6, zorder=9))

dim_h(axA, -30, 150, -114, "180", code="R1", ext=[(-30, YY0), (150, YY0)])
dim_v(axA, YY0, YY1, -52, "150", code="R2", ext=[(YY0, -30), (YY1, -30)])
dim_h(axA, 0, 135, -56, "135", code="R4", ext=[(0, ZA - 13), (135, ZA - 13)])
dim_h(axA, -30, 0, -98, "30", code="R5", ext=[(-30, YY0), (0, ZA - 13)])
dim_h(axA, 135, 150, -98, "15", code="R6", ext=[(135, ZA - 13), (150, YY0)])
dim_h(axA, 115, 150, 46, "35", ext=[(115, IY), (150, YY1)], dy=0.8, color=C_RED)
dim_h(axA, 99, 150, 36, "51", ext=[(99, IY), (150, YY1)], dy=0.8, color=C_RED)
dim_h(axA, 19, 150, 26, "131", ext=[(19, IY), (150, YY1)], dy=0.8, color=C_RED)
axA.text(83, 15, "S2 — od przedniej krawędzi (35 · 51 · 131)", fontsize=8.8,
         ha="center", color=C_RED)
dim_v(axA, IY, -IY, 170, "130", code="S3", ext=[(IY, 152), (-IY, 152)], color=C_RED)
dim_v(axA, IY, YY1, 154, "10", code="S4", ext=[(IY, 150), (YY1, 150)],
      dx=1.2, left=False, fs=7.6, color=C_RED)
dim_v(axA, YI1, YY1, 184, "6", code="R3", ext=[(YI1, 152), (YY1, 152)], dx=1.2,
      left=False)

lead(axA, f"R7  Ø{HUB * 2:.0f}", (-9.5, ZA + 9.5), (-78, -6), rad=0.2)
lead(axA, "R8  Ø12,5", (4.4, ZA + 4.4), (-78, -26), rad=-0.1)
lead(axA, "R9  trapez 44 → 32", (PX + 18, YY1 - 4), (66, 64), rad=0.0, fs=7.6)
lead(axA, "R10  bolec\nR60, −58° (pod płytą)", (PX, YY1), (PX - 4, 34), rad=0.0,
     fs=7.6)
lead(axA, "S1  6 × insert M4\nØ6,2 × 7,5 od góry", (20, IY), (-74, 56), rad=0.2,
     fs=7.6, color=C_RED)

code_tag(axA, -82, 124, "A — WIDOK Z GÓRY: RAMA (górna brama)", ha="left", fs=10.0)

# ================================================================ B — WSPORNIK
axB = add_panel(fig, (0.335, 0.44, 0.325, 0.53), (-84, 196), (-134, 130))

rect(axB, -30, WY0, 150, WY1, C_PLAT, lw=1.5, z=2)
for yy in (WY0, WY1 - pl["sciana"]):
    rect(axB, -30, yy, 150, yy + pl["sciana"], "#c9d3dd", "#333", 0.8, z=4)
cx = (pl["x"][0] + pl["x"][1]) / 2
R = pl["sruby"] / 2
for px in (0, pl["dx"]):
    axB.add_patch(Circle((px, 0), HUB, fill=False, ec=C_HID, lw=0.9,
                         ls=(0, (4, 2)), zorder=6))
    axB.add_patch(Circle((px, 0), 6.25, fill=False, ec=C_HID, lw=0.8,
                         ls=(0, (4, 2)), zorder=6))
    for dx, dz in ((15, 0), (0, 15)):
        axB.add_line(Line2D([px - dx, px + dx], [-dz, dz], color=C_HID,
                            lw=0.5, ls=(0, (9, 2, 2, 2)), zorder=6))
R2 = pl["sruby2"] / 2
for dy in (-1, 1):
    axB.add_line(Line2D([cx - R, cx + R], [dy * R, -dy * R], color=C_RED,
                        lw=0.5, ls=(0, (8, 3)), zorder=5, alpha=0.6))
for sqR in (R, R2):
    for sx in (cx - sqR, cx + sqR):
        for sy in (-sqR, sqR):
            axB.add_patch(Circle((sx, sy), 3.1, facecolor=C_RED,
                                 edgecolor="#5a120e", lw=0.6, zorder=9))

dim_h(axB, -30, 150, -114, "180", code="W1", ext=[(-30, WY0), (150, WY0)])
dim_v(axB, WY0, WY1, -66, "150", code="W2", ext=[(WY0, -30), (WY1, -30)])
dim_h(axB, 0, pl["dx"], 10, "135", code="W4", ext=[(0, 13), (pl["dx"], 13)])
dim_v(axB, WY1 - pl["sciana"], WY1, 182, "6", code="W3",
      ext=[(WY1 - pl["sciana"], 150), (WY1, 150)], dx=1.1, left=False)
lead(axB, f"W5  Ø{HUB * 2:.0f}", (5, 5), (-78, -6), rad=0.2)
lead(axB, "W6  Ø12,5", (4.4, -4.4), (-78, -26), rad=-0.1)

dim_h(axB, cx - R, cx + R, -104, f"{2*R:.0f}", code="S6", color=C_RED,
      ext=[(cx - R, -R - 5.5), (cx + R, -R - 5.5)], dy=1.0, up=True)
dim_v(axB, -R, R, -42, f"{2*R:.0f}", code="S6", color=C_RED,
      ext=[(-R, cx - R - 5.5), (R, cx - R - 5.5)], dx=1.1, left=True)
dim_h(axB, cx - R2, cx + R2, -R2 - 10, f"{2*R2:.0f}", code="S7", color=C_RED,
      ext=[(cx - R2, -R2 - 5.5), (cx + R2, -R2 - 5.5)], dy=1.0, up=True)
dim_v(axB, -R2, R2, cx + 12, f"{2*R2:.0f}", code="S7", color=C_RED,
      ext=[(-R2, cx + R2 + 5.5), (R2, cx + R2 + 5.5)], dx=1.1, left=False)
dim_h(axB, -30, cx - R, 106, "25", color=C_RED, ext=[(-30, WY1), (cx - R, R + 5.5)],
      dy=-1.0, up=False)
dim_h(axB, cx + R, 150, 106, "25", color=C_RED, ext=[(cx + R, R + 5.5), (150, WY1)],
      dy=-1.0, up=False)
axB.text(cx, 116, "S8 — 25 (przód–tył) · 10 (bok)", fontsize=8.6, ha="center",
         color=C_RED)
lead(axB, "S5  8 × insert M4\nØ6,2 × 7,5 od spodu", (cx - R + 3, R + 3), (8, 40),
     rad=0.1, fs=7.8, color=C_RED)

code_tag(axB, -82, 124, "B — WIDOK Z GÓRY: WSPORNIK (dolna brama)", ha="left", fs=10.0)

# ================================================================ C — BOK
axC = add_panel(fig, (0.005, 0.015, 0.66, 0.40), (-104, 270), (-208, 36))

rect(axC, -84, 0, 250, 16, "#d9d4c7", "#333", 0.8, hatch="///", z=1)
axC.text(222, 8, "BLAT", fontsize=8.5, ha="center", va="center", color="#333")

rect(axC, -30, -65.1, 150, b["plyta_z"][1], "#f5f3ec", "#333", 1.3, hatch="..", z=3)
rect(axC, -30, b["plyta_z"][0], 150, b["plyta_z"][1], C_FRAME, "#333", 0.8, z=3)
for px in (0, 135):
    axC.add_patch(Circle((px, ZA), HUB, facecolor=C_PLAT, edgecolor="#333", lw=0.8, zorder=4))
    axC.add_patch(Circle((px, ZA), 6.25, facecolor="white", edgecolor="#333", lw=0.6, zorder=5))
    axC.add_patch(Circle((px, ZA), 7.25, fill=False, ec=C_HID, lw=0.8, zorder=6))

ang = math.radians(b["kat_montaz"])
for piv in (b["A"], b["B"]):
    dx, dz = math.cos(ang), -math.sin(ang)
    p0 = (piv[0], piv[1])
    p1 = (piv[0] + r["L"] * dx, piv[1] + r["L"] * dz)
    axC.plot([p0[0], p1[0]], [p0[1], p1[1]], color="#b7902e", lw=10,
             solid_capstyle="round", zorder=3, alpha=0.75)
    for q in (p0, p1):
        axC.add_patch(Circle(q, HUB, facecolor=C_PLAT, edgecolor="#333", lw=0.8, zorder=4))
        axC.add_patch(Circle(q, 6.25, facecolor="white", edgecolor="#333", lw=0.6, zorder=5))

cxp = b["A"][0] + r["L"] * math.cos(ang)
cz = b["A"][1] - r["L"] * math.sin(ang)
wx0, wx1 = cxp + pl["x"][0], cxp + pl["x"][1]
wz0, wz1 = cz + pl["plyta_z"][0], cz + pl["z"][1]
rect(axC, wx0, cz + pl["plyta_z"][1], wx1, wz1, "#f5f3ec", "#333", 1.3, hatch="..", z=3)
rect(axC, wx0, wz0, wx1, cz + pl["plyta_z"][1], C_PLAT, "#333", 0.8, z=3)
for q in ((cxp, cz), (cxp + pl["dx"], cz)):
    axC.add_patch(Circle(q, HUB, facecolor=C_PLAT, edgecolor="#333", lw=0.8, zorder=4))
    axC.add_patch(Circle(q, 6.25, facecolor="white", edgecolor="#333", lw=0.6, zorder=5))
btop = cz + pl["plyta_z"][1] + 18.0
axC.add_line(Line2D([wx0, wx1], [btop, btop], color="#2e7d32", lw=1.0,
                    ls=(0, (7, 3)), zorder=6))
axC.text(wx1 - 6, btop + 2.4, "blat 18 mm", fontsize=7.6, color="#2e7d32",
         ha="right")

dim_v(axC, 0, ZA, -64, "45,3", code="H1", ext=[(0, -30), (ZA, -30)])
FP0, FP1 = b["plyta_z"]
dim_v(axC, FP1, FP0, -46, f"{FP1 - FP0:.1f}".replace(".", ","), code="H2",
      ext=[(FP1, -30), (FP0, -30)])
dim_v(axC, FP0, ZA + HUB, 162, f"{FP0 - (ZA + HUB):.1f}".replace(".", ","),
      code="H3", ext=[(FP0, 152), (ZA + HUB, 152)], dx=1.2, left=False)
lead(axC, f"H4  Ø{HUB * 2:.0f}", (HUB * 0.7, ZA + HUB * 0.7), (24, -8),
     rad=0.2, fs=7.8)
dim_v(axC, -65.1, b["plyta_z"][1], 180, f"{b['plyta_z'][1] + 65.1:.1f}".replace(".", ","),
      code="H7", ext=[(-65.1, 152), (b["plyta_z"][1], 152)],
      dx=1.2, left=False)
PP0, PP1 = pl["plyta_z"]
dim_v(axC, cz + PP1, cz - HUB, wx0 - 10, f"{(-HUB) - PP1:.1f}".replace(".", ","),
      code="H5", ext=[(cz + PP1, wx0), (cz - HUB, wx0)], dx=1.1, left=True)
dim_v(axC, cz + PP0, cz + PP1, wx0 - 26, f"{PP1 - PP0:.1f}".replace(".", ","),
      code="H6", ext=[(cz + PP0, wx0), (cz + PP1, wx0)], dx=1.1, left=True)
dim_v(axC, wz1, wz0, 224, f"{wz1 - wz0:.1f}".replace(".", ","), code="H7",
      ext=[(wz1, 216), (wz0, 216)],
      dx=1.2, left=False)
axC.annotate("", xy=(246, -169.3), xytext=(246, -100.8),
             arrowprops=dict(arrowstyle="<|-|>", color="#2e7d32", lw=1.0,
                             shrinkA=0, shrinkB=0, mutation_scale=8))
axC.text(250, -135, "H9  100,8…169,3", fontsize=8.2, color="#2e7d32", ha="left",
         va="center", rotation=90)
axC.text(-100, -196, "H8  skok 68,5   ·   H10  kąt pracy 26° … 90°", fontsize=8.8,
         color="#2e7d32", ha="left", va="center")
code_tag(axC, -102, 28, "C — WIDOK Z BOKU: pozycja montażowa 58°", ha="left", fs=10.0)

# ================================================================ TABELA
axT = fig.add_axes([0.685, 0.012, 0.305, 0.958])
axT.axis("off")
axT.set_xlim(0, 1)
axT.set_ylim(0, 1)

ROWS = [
    ("H", "ŚRUBY", ""),
    ("S1", "insert M4 w ramie (od góry)", "6 szt. · Ø6,2 na wylot"),
    ("S2", "rzędy od przedniej krawędzi", "35 · 51 · 131"),
    ("S3", "rząd Y (szerokość)", "±65 (130)"),
    ("S4", "od bocznej krawędzi", "10"),
    ("S5", "insert M4 we wsporniku (od spodu)", "8 szt. · Ø6,2 na wylot"),
    ("S6", "kwadrat zewnętrzny", "130 × 130"),
    ("S7", "kwadrat wewnętrzny (na przekątnych)", "100 × 100"),
    ("S8", "od krawędzi płyty", "25 (X) · 10 (Y)"),
    ("K", "ZABEZPIECZENIA WAŁKA", ""),
    ("K1", "płytka ramy (2 szt.)", "180 × 47 × 4"),
    ("K2", "płytka wspornika (2 szt.)", "180 × 43 × 4"),
    ("K3", "2 × M3 na płytkę", "po 1 na czop, 16 od osi"),
    ("K4", "gniazdo M3 (od zewnątrz)", "Ø4,2 × 5,7 + boss"),
    ("H", "RAMA", ""),
    ("R1", "długość (przód–tył)", "180"),
    ("R2", "szerokość (bok–bok)", "150"),
    ("R3", "ściana", "6"),
    ("R4", "rozstaw czopów", "135"),
    ("R5", "czop A od tyłu", "30"),
    ("R6", "czop B od przodu", "15"),
    ("R7", "tuleja ramienia", "Ø30"),
    ("R8", "otwór czopa", "Ø12,5"),
    ("R9", "trapez bolca", "44 → 32"),
    ("R10", "bolec Ø10", "R60, −58°"),
    ("R11", "sektor (ramię A)", "5 × Ø10, R60, ±40°"),
    ("H", "WSPORNIK", ""),
    ("W1", "długość (przód–tył)", "180"),
    ("W2", "szerokość (bok–bok)", "150"),
    ("W3", "ściana", "6"),
    ("W4", "rozstaw czopów", "135"),
    ("W5", "tuleja", "Ø30"),
    ("W6", "otwór czopa", "Ø12,5"),
    ("W7", "płyta", "7,5"),
    ("H", "WYSOKOŚCI", ""),
    ("H1", "czopy pod blatem", "45,3"),
    ("H2", "płyta ramy", "7,5"),
    ("H3", "luz tuleja → płyta ramy", "5,3"),
    ("H4", "tuleja ramienia", "Ø30"),
    ("H5", "luz tuleja → płyta wsp.", "5,0"),
    ("H6", "płyta wspornika", "7,5"),
    ("H7", "wysokość bramy", "47,6"),
    ("H8", "skok", "68,5"),
    ("H9", "blat pod blatem", "100,8 … 169,3"),
    ("H10", "kąt pracy", "26° … 90°"),
]

h = 0.0202
axT.text(0.5, 1.0, "TABELA WYMIARÓW", ha="center", va="top", fontsize=15,
         weight="bold")
axT.text(0.5, 0.975, "powiedz np. „S7 = 150” — zmienię tylko to",
         ha="center", va="top", fontsize=9.0, color="#444")

y = 0.947
for code, name, val in ROWS:
    if code == "H":
        axT.add_patch(Rectangle((0.0, y - h + 0.004), 1.0, h, facecolor="#e8e8e8",
                                edgecolor="none", zorder=1))
        axT.text(0.012, y - h / 2, name, fontsize=9.8, weight="bold", va="center")
        y -= h
        continue
    c = C_RED if code.startswith("S") else C_TXT
    axT.text(0.012, y - h / 2, code, fontsize=8.8, weight="bold", color=c, va="center")
    axT.text(0.10, y - h / 2, name, fontsize=8.6, va="center")
    axT.text(0.57, y - h / 2, val, fontsize=8.6, va="center",
             color=c if code.startswith("S") else "#222")
    axT.add_line(Line2D([0, 1], [y - h, y - h], color="#ddd", lw=0.4))
    y -= h

axT.text(0.012, y - 0.018, "S = śruby (czerwone)  ·  R = rama  ·  W = wspornik  ·  H = wysokości",
         fontsize=8.0, color="#555", va="top")

fig.text(0.5, 0.995, "Podnośnik klawiatury — rysunek poglądowy z wymiarami",
         ha="center", va="top", fontsize=19, weight="bold")
fig.text(0.5, 0.976, "wymiary w mm  ·  każdy wymiar ma kod  ·  S = śruby",
         ha="center", va="top", fontsize=9.5, color="#555")

fig.savefig("/home/p/git/other/szuflada/3d/wymiary.png", dpi=115, facecolor="white")
print("zapisano wymiary.png")
