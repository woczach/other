#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Szkice koncepcyjne: podnoszona podstawa klawiatury.
KONCEPT C: rownoleglobok (pantograf) - platforma jedzie po luku w gore i do przodu.
4 plaskowniki 30x8 na strone (2 plaszczyzny x 2 ramiona), przeguby na lozyskach
6x21x7. Naped: silownik srubowy (M8x1,25 + N20) miedzy baza a platforma.

Rysunki pogladowe (nie produkcyjne). Wymiary przykladowe / do zatwierdzenia.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch, Arc, FancyArrowPatch
import numpy as np
from math import sqrt, sin, cos, radians, pi, atan2, degrees

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 7.6,
    "axes.linewidth": 0,
    "savefig.facecolor": "white",
    "hatch.linewidth": 0.35,
    "pdf.fonttype": 42,
})

INK = "#111111"
GREY = "#8f8f8f"
LIGHT = "#e9e9e9"
MID = "#c7c7c7"
DARK = "#666666"
ACC = "#b03a2e"
BLUE = "#1f4e79"

# ---------------------------------------------------------------- parametry
L = 220.0
PHI_S, PHI_L, PHI_H = 105.0, 150.0, 105.0
Z0 = 30.0
A = np.array([0.0, Z0])
B = np.array([180.0, Z0])
BW, BT, EXT = 30.0, 8.0, 18.0
PLAT = 18.0
PLAT_D = 240.0
SIDE = 250.0
PLANE_GAP = 26.0
PLANE_IN = SIDE - PLANE_GAP / 2
PLANE_OUT = SIDE + PLANE_GAP / 2
BASE_W = 640.0
BASE_Y0, BASE_Y1 = -200.0, 260.0
C0 = np.array([-100.0, 25.0])
TUBE = 100.0
FV = 40.0
PITCH = 1.25
ETA = 0.30


def arm(phi, base):
    return base + L * np.array([cos(radians(phi)), sin(radians(phi))])


P1S, P2S = arm(PHI_S, A), arm(PHI_S, B)
P1L, P2L = arm(PHI_L, A), arm(PHI_L, B)
P1H, P2H = arm(PHI_H, A), arm(PHI_H, B)
PLAT_Y0, PLAT_Y1 = P1S[0] - 30.0, P2S[0] + 30.0
PLAT_Z = P1S[1]
RISE = (P1H - P1L)[1]
SLIDE = (P1H - P1L)[0]
C1S, C1L, C1H = P1S + np.array([30, -20]), P1L + np.array([30, -20]), P1H + np.array([30, -20])
LEN_S = np.linalg.norm(C1S - C0)
LEN_L = np.linalg.norm(C1L - C0)
LEN_H = np.linalg.norm(C1H - C0)
STROKE_ACT = LEN_H - LEN_L


def new_ax(fig, pos, xlim, ylim):
    ax = fig.add_axes(pos)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")
    return ax


def bar_poly(p1, p2, width=BW, ext=EXT):
    p1 = np.array(p1, float)
    p2 = np.array(p2, float)
    u = (p2 - p1) / np.linalg.norm(p2 - p1)
    n = np.array([-u[1], u[0]])
    a = p1 - u * ext
    b = p2 + u * ext
    return [a + n * width / 2, b + n * width / 2, b - n * width / 2, a - n * width / 2]


def draw_bar(ax, p1, p2, fc=LIGHT, ec=INK, lw=0.9, z=4, ls="-"):
    ax.add_patch(Polygon(bar_poly(p1, p2), closed=True, facecolor=fc,
                         edgecolor=ec, lw=lw, zorder=z, ls=ls))


def bore(ax, p, d_out=21.0, d_in=6.0, z=6):
    ax.add_patch(Circle(p, d_out / 2, facecolor="white", edgecolor=INK, lw=0.7, zorder=z))
    ax.add_patch(Circle(p, d_in / 2, facecolor="white", edgecolor=INK, lw=0.6, zorder=z + 1))


def cross(ax, p, r=3.0, lw=0.5, color=INK, z=9):
    x, y = p
    ax.plot([x - r, x + r], [y, y], color=color, lw=lw, zorder=z)
    ax.plot([x, x], [y - r, y + r], color=color, lw=lw, zorder=z)


def balloon(ax, xy, xytext, label, fs=7.4):
    ax.annotate(str(label), xy=xy, xytext=xytext, ha="center", va="center",
                bbox=dict(boxstyle="circle,pad=0.28", fc="white", ec=INK, lw=0.7),
                arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=8, shrinkB=1),
                zorder=25, fontsize=fs)


def dim_h(ax, x1, x2, y, label, up=True, fs=7.2, color=INK, tick=5, dy=3.5):
    ax.annotate("", xy=(x1, y), xytext=(x2, y),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.55, color=color,
                                shrinkA=0, shrinkB=0, mutation_scale=6))
    s = 1 if up else -1
    ax.plot([x1, x1], [y, y + s * tick], color=color, lw=0.4, zorder=1)
    ax.plot([x2, x2], [y, y + s * tick], color=color, lw=0.4, zorder=1)
    ax.text((x1 + x2) / 2, y + s * dy, label, ha="center",
            va="bottom" if up else "top", fontsize=fs, color=color)


def dim_v(ax, y1, y2, x, label, right=True, fs=7.2, color=INK, tick=5, dx=3.5):
    ax.annotate("", xy=(x, y1), xytext=(x, y2),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.55, color=color,
                                shrinkA=0, shrinkB=0, mutation_scale=6))
    s = 1 if right else -1
    ax.plot([x, x + s * tick], [y1, y1], color=color, lw=0.4, zorder=1)
    ax.plot([x, x + s * tick], [y2, y2], color=color, lw=0.4, zorder=1)
    ax.text(x + s * dx, (y1 + y2) / 2, label, ha="left" if right else "right",
            va="center", rotation=90, fontsize=fs, color=color)


def leader(ax, xy, xytext, text, fs=6.8, ha="left", va="center"):
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va, fontsize=fs,
                arrowprops=dict(arrowstyle="-", lw=0.5, color=INK,
                                shrinkA=1, shrinkB=1), zorder=26)


def draw_actuator(ax, p0, p1, tube=TUBE, z=10):
    p0 = np.array(p0, float); p1 = np.array(p1, float)
    u = (p1 - p0) / np.linalg.norm(p1 - p0)
    n = np.array([-u[1], u[0]])
    a = p0
    b = p0 + u * tube
    # rura
    ax.add_patch(Polygon([a + n * 11, b + n * 11, b - n * 11, a - n * 11],
                         closed=True, facecolor="#dcdcdc", edgecolor=INK, lw=0.8, zorder=z))
    # N20 w rurze
    ax.add_patch(Polygon([a + u * 4 + n * 7, a + u * 30 + n * 7,
                          a + u * 30 - n * 7, a + u * 4 - n * 7],
                         closed=True, facecolor="#4a4a4a", edgecolor=INK, lw=0.6, zorder=z + 1))
    # tloczysko
    ax.add_patch(Polygon([b + n * 6, p1 + n * 6, p1 - n * 6, b - n * 6],
                         closed=True, facecolor=MID, edgecolor=INK, lw=0.7, zorder=z + 1))
    ax.add_patch(Circle(p0, 5.5, facecolor="white", edgecolor=INK, lw=0.9, zorder=z + 2))
    ax.add_patch(Circle(p1, 5.5, facecolor="white", edgecolor=INK, lw=0.9, zorder=z + 2))
    ax.add_patch(Circle(p0, 2.0, facecolor="white", edgecolor=INK, lw=0.5, zorder=z + 3))
    ax.add_patch(Circle(p1, 2.0, facecolor="white", edgecolor=INK, lw=0.5, zorder=z + 3))


# =========================================================== FIG 1
fig = plt.figure(figsize=(16.54, 11.69))

fig.text(0.030, 0.958, "PODNOSZONA PODSTAWA KLAWIATURY  —  KONCEPT C: RÓWNOLEGŁOBOK (PANTOGRAF)",
         fontsize=15, fontweight="bold", color=INK)
fig.text(0.030, 0.931, "4 płaskowniki 30×8 na stronę (2 płaszczyzny × 2 ramiona)  ·  16 przegubów na łożyskach 6×21×7  ·  napęd: siłownik śrubowy M8×1,25 + N20",
         fontsize=8.8, color="#333333")
fig.text(0.030, 0.907, "SZKIC KONCEPCYJNY — wymiary przykładowe, nie produkcyjne.  Skala 1:2 (A3).  Do zatwierdzenia przed modelowaniem 3D.",
         fontsize=7.4, color=ACC, style="italic")

# ---------------------------------------------------------------- A. z boku
ax = new_ax(fig, [0.026, 0.370, 0.480, 0.510], (-300, 330), (-90, 330))
ax.set_title("A — WIDOK Z BOKU (jeden bok; drugi identyczny, lustrzany)",
             fontsize=9.8, loc="left", pad=4)

ax.add_patch(Rectangle((BASE_Y0, -20), BASE_Y1 - BASE_Y0, 20, facecolor=LIGHT,
                       edgecolor="#555", lw=0.8, hatch="////", zorder=2))
ax.add_patch(Rectangle((C0[0] - 26, -4), 52, 10, facecolor="white", edgecolor=GREY,
                       lw=0.5, ls=(0, (4, 2)), zorder=2.5))

# --- pozycja dolna / gorna (ghost)
draw_bar(ax, A, P1L, fc="none", ec=GREY, lw=0.6, z=3, ls=(0, (3, 3)))
draw_bar(ax, B, P2L, fc="none", ec=GREY, lw=0.6, z=3, ls=(0, (3, 3)))
ax.add_patch(Rectangle((P1L[0] - 30, P1L[1]), PLAT_D, PLAT, facecolor="none",
                       edgecolor=GREY, lw=0.6, ls=(0, (3, 3)), zorder=3))
ax.text(P1L[0] - 24, P1L[1] - 18, "pozycja złożona", fontsize=6.2, color="#666", ha="right")

# --- wsporniki czopow bazy
for base_pt in (A, B):
    ax.add_patch(Rectangle((base_pt[0] - 24, 0), 48, 30, facecolor="#f7f7f7",
                           edgecolor=INK, lw=0.8, zorder=5))

# --- ramiona
draw_bar(ax, A, P1S)
draw_bar(ax, B, P2S)
bore(ax, A); bore(ax, B); bore(ax, P1S); bore(ax, P2S)

# --- platforma + klawiatura
ax.add_patch(Rectangle((PLAT_Y0, PLAT_Z), PLAT_D, PLAT, facecolor=LIGHT,
                       edgecolor=INK, lw=1.1, zorder=8))
ax.add_patch(FancyBboxPatch((PLAT_Y0 + 55, PLAT_Z + PLAT + 2), 150, 20,
                            boxstyle="round,pad=0,rounding_size=4",
                            facecolor="#3a3a3a", edgecolor=INK, lw=0.6, zorder=9))
ax.text(PLAT_Y0 + 130, PLAT_Z + PLAT + 12, "klawiatura", color="white",
        ha="center", va="center", fontsize=6.6, zorder=10)
ax.add_patch(Rectangle((C1S[0] - 14, C1S[1]), 28, PLAT_Z - C1S[1] + 2,
                       facecolor="#f7f7f7", edgecolor=INK, lw=0.7, zorder=7))

# --- silownik
draw_actuator(ax, C0, C1S)
ax.add_patch(Rectangle((C0[0] - 18, 0), 36, 25, facecolor="#f7f7f7", edgecolor=INK, lw=0.8, zorder=6))

# --- osie / luk
for base_pt in (A, B):
    ax.add_patch(Arc(base_pt, 2 * L, 2 * L, theta1=PHI_H - 2, theta2=PHI_L + 2,
                     color=GREY, lw=0.4, ls=(0, (2, 3)), zorder=1))
ax.plot([-260, 310], [Z0, Z0], color=GREY, lw=0.35, ls=(0, (6, 3)), zorder=1)

# --- wymiary
ax.annotate("", xy=(P1L[0], 306), xytext=(P1H[0], 306),
            arrowprops=dict(arrowstyle="<|-|>", lw=0.6, color=BLUE, shrinkA=0, shrinkB=0, mutation_scale=6))
ax.plot([P1L[0], P1L[0]], [P1L[1] + PLAT, 308], color=BLUE, lw=0.4)
ax.plot([P1H[0], P1H[0]], [P1H[1] + PLAT, 308], color=BLUE, lw=0.4)
ax.text((P1L[0] + P1H[0]) / 2, 309, f"wysuw {SLIDE:.0f}", ha="center", va="bottom",
        fontsize=6.8, color=BLUE)
dim_v(ax, P1L[1], P1H[1] + PLAT, 300, f"skok {RISE + PLAT:.0f}", right=True, color=BLUE)
dim_h(ax, A[0], B[0], -46, "180 (rozstaw czopów bazy)", up=False, fs=6.6)
leader(ax, (A[0] - 6, A[1] - 12), (-148, -34), "czopy bazy", fs=6.2)
leader(ax, (-65, 120), (-290, 86),
       "siłownik śrubowy\nM8×1,25 + N20\n(czopy przegubowe)", fs=6.2)

balloon(ax, A, (-66, -34), 1)
balloon(ax, P1S, (-120, 274), 2)
balloon(ax, P2S, (108, 262), 3)
balloon(ax, C0, (-142, 52), 5)

fig.text(0.047, 0.336,
         "1 — czop bazy (2× na bok)   2,3 — czopy platformy (2× na bok)   5 — czop siłownika na bazie   ·   16 łożysk 6×21×7\n"
         "Równoległobok: platforma pozostaje pozioma, ale NIE jedzie pionowo — porusza się po łuku (podniesienie + wysuw do przodu).\n"
         "Siłownik jest zaczepiony przegubowo z obu stron → nie potrzeba żadnych rowków ani prowadnic pod platformą.",
         fontsize=6.7, va="top", color="#222")

# --------------------------------------------- box z obliczeniami
axt = fig.add_axes([0.058, 0.075, 0.262, 0.185])
axt.set_xlim(0, 1); axt.set_ylim(0, 1); axt.axis("off")
axt.add_patch(FancyBboxPatch((0.01, 0.02), 0.98, 0.96, boxstyle="round,pad=0.01,rounding_size=0.02",
                             facecolor="#f7f9fb", edgecolor=BLUE, lw=0.8))
axt.text(0.04, 0.90, "NAPĘD — dlaczego to działa z N20", fontsize=8.2, fontweight="bold", color=BLUE)
alpha = degrees(atan2(abs(C1S[1] - C0[1]), abs(C1S[0] - C0[0])))
F_act = FV / sin(radians(alpha))
T = F_act * (PITCH / 1000) / (2 * pi * ETA)
axt.text(0.04, 0.74,
         "Siłownik przenosi tylko ciężar platformy:\n"
         f"F = Fv / sin α ≈ {F_act:.0f} N   (α ≈ {alpha:.0f}°)\n"
         f"T = F·p / (2π·η) = {T*1000:.0f} mN·m = {T*10.2:.2f} kg·cm\n"
         f"v = n·p ≈ 100·1,25 = 125 mm/min\n"
         f"skok siłownika {STROKE_ACT:.0f} mm  →  ok. {STROKE_ACT/125*60:.0f} s",
         fontsize=6.9, va="top", color="#222")
axt.text(0.04, 0.21,
         "N20 12 V / 100 obr/min ma ok. 0,5 kg·cm ciągłego\nmomentu → zapas ok. 1,5–2×.  Śruba M8×1,25 jest\nsamohamowna (3,2° < kąt tarcia) — platforma stoi\npo wyłączeniu zasilania.",
         fontsize=6.5, va="top", color="#444")

# ------------------------------------------------------------- B. z przodu
ax2 = new_ax(fig, [0.545, 0.600, 0.440, 0.290], (-380, 380), (-60, 300))
ax2.set_title("B — WIDOK Z PRZODU (od strony użytkownika)", fontsize=9.8, loc="left", pad=4)

ax2.add_patch(Rectangle((-BASE_W / 2, -20), BASE_W, 20, facecolor=LIGHT, edgecolor="#555",
                        lw=0.8, hatch="////", zorder=2))
for sgn in (-1, 1):
    for xp in (PLANE_IN, PLANE_OUT):
        ax2.add_patch(Rectangle((sgn * xp - BT / 2, Z0), BT, PLAT_Z - Z0, facecolor=LIGHT,
                                edgecolor=INK, lw=0.8, zorder=4))
    ax2.plot([sgn * SIDE, sgn * SIDE], [Z0, PLAT_Z], color=GREY, lw=0.35, ls=(0, (6, 3)))
    ax2.add_patch(Rectangle((sgn * SIDE - 24, 0), 48, 30, facecolor="#f7f7f7",
                            edgecolor=INK, lw=0.8, zorder=5))
ax2.add_patch(Rectangle((-270, PLAT_Z), 540, PLAT, facecolor=LIGHT, edgecolor=INK, lw=1.1, zorder=8))
ax2.add_patch(FancyBboxPatch((-220, PLAT_Z + PLAT + 2), 440, 20, boxstyle="round,pad=0,rounding_size=4",
                             facecolor="#3a3a3a", edgecolor=INK, lw=0.6, zorder=9))
ax2.text(0, PLAT_Z + PLAT + 12, "klawiatura 440 (przykład)", color="white",
         ha="center", va="center", fontsize=6.6, zorder=10)
ax2.add_patch(Rectangle((-9, 25), 18, C1S[1] - 25, facecolor=MID, edgecolor=INK, lw=0.7, zorder=6))
ax2.add_patch(Rectangle((-14, C1S[1] - 4), 28, PLAT_Z - C1S[1] + 4, facecolor="#f7f7f7",
                        edgecolor=INK, lw=0.7, zorder=6))
ax2.add_patch(Rectangle((-14, 0), 28, 25, facecolor="#4a4a4a", edgecolor=INK, lw=0.8, zorder=7))
ax2.text(0, -34, "siłownik (w osi X = 0)", ha="center", va="top", fontsize=6.2)

dim_h(ax2, -PLANE_OUT, PLANE_OUT, 286, "526 — rozstaw zewnętrzny płaszczyzn", fs=6.6)
dim_h(ax2, -BASE_W / 2, BASE_W / 2, -44, "640 — baza", up=False, fs=6.6)
leader(ax2, (PLANE_OUT, Z0 + 70), (PLANE_OUT + 22, Z0 + 70),
       "4 płaskowniki 30×8 / stronę\n(2 płaszczyzny × 2 ramiona)", fs=6.0)

# ---------------------------------------------------------------- C. z gory
ax3 = new_ax(fig, [0.545, 0.060, 0.440, 0.500], (-360, 360), (-230, 320))
ax3.set_title("C — WIDOK Z GÓRY (4 płaskowniki na stronę są tu dobrze widoczne)", fontsize=9.8, loc="left", pad=4)

ax3.add_patch(Rectangle((-BASE_W / 2, BASE_Y0), BASE_W, BASE_Y1 - BASE_Y0,
                        facecolor="white", edgecolor=INK, lw=1.0, zorder=2))
ax3.add_patch(Rectangle((-BASE_W / 2, BASE_Y0), BASE_W, BASE_Y1 - BASE_Y0,
                        facecolor="none", edgecolor=INK, lw=1.0, hatch="\\\\\\\\", alpha=0.12, zorder=1))
ax3.add_patch(Rectangle((-270, PLAT_Y0), 540, PLAT_D, facecolor="none",
                        edgecolor=GREY, lw=0.7, ls=(0, (5, 3)), zorder=3))
ax3.add_patch(Rectangle((-270, P1L[0] - 30), 540, PLAT_D, facecolor="none",
                        edgecolor="#c9c9c9", lw=0.5, ls=(0, (3, 3)), zorder=2))

for sgn in (-1, 1):
    for xp in (PLANE_IN, PLANE_OUT):
        ax3.add_patch(Rectangle((sgn * xp - BT / 2, P1S[0]), BT, -P1S[0],
                                facecolor=LIGHT, edgecolor=INK, lw=0.6, zorder=4))
        ax3.add_patch(Rectangle((sgn * xp - BT / 2, P2S[0]), BT, B[0] - P2S[0],
                                facecolor=LIGHT, edgecolor=INK, lw=0.6, zorder=4))
        ax3.plot([sgn * xp, sgn * xp], [P1S[0], B[0]], color=GREY, lw=0.3, ls=(0, (5, 3)), zorder=5)
    for q in [(P1S[0], sgn * SIDE), (P2S[0], sgn * SIDE), (A[0], sgn * SIDE), (B[0], sgn * SIDE)]:
        ax3.add_patch(Circle(q, 10.5, facecolor="white", edgecolor=INK, lw=0.6, zorder=6))
        ax3.add_patch(Circle(q, 3.0, facecolor="white", edgecolor=INK, lw=0.5, zorder=7))

ax3.add_patch(Circle((0, C0[0]), 13, facecolor=MID, edgecolor=INK, lw=0.7, zorder=6))
ax3.add_patch(Circle((0, C0[0]), 4, facecolor="white", edgecolor=INK, lw=0.5, zorder=7))
ax3.text(24, C0[0] - 18, "siłownik (oś X = 0)", fontsize=6.2, ha="left", va="top")

ax3.add_patch(FancyBboxPatch((-220, -95), 440, 150, boxstyle="round,pad=0,rounding_size=6",
                             facecolor="none", edgecolor="#333", lw=0.8, ls=(0, (4, 2)), zorder=8))
ax3.text(0, -20, "klawiatura 440 × 150", ha="center", va="center", fontsize=7.0, color="#333")

dim_h(ax3, -PLANE_OUT, PLANE_OUT, -215, "526 (płaszczyzny)", fs=6.6)
leader(ax3, (-BASE_W / 2 + 10, -150), (-BASE_W / 2 + 42, -185), "baza 640 × 460", fs=6.2)
leader(ax3, (PLANE_OUT + 4, -60), (PLANE_OUT + 30, -110), "4 płaskowniki / stronę", fs=6.2)

fig.text(0.030, 0.030, "UWAGA: to NIE jest winda pionowa. Platforma porusza się po łuku — przy podnoszeniu wysuwa się do przodu o ok. "
                       f"{SLIDE:.0f} mm. Taki ruch jest zwykle pożądany przy klawiaturze w szufladzie, ale trzeba go potwierdzić.",
         fontsize=7.0, color=ACC)
fig.text(0.030, 0.014, "Rys. 1/2 · szuflada / podnoszona klawiatura · koncept C (równoległobok)", fontsize=6.8, color="#555")
fig.text(0.970, 0.014, "1:2 (A3)", fontsize=6.8, color="#555", ha="right")

fig.savefig("/home/p/git/other/szuflada/koncept/01_widoki.png", dpi=190)
plt.close(fig)
print("ok 01")
