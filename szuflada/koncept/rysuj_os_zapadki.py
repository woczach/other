#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blokada na osi ramienia: tarcza z otworami + wsuwany bolec/haczyk."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch, FancyArrowPatch
import numpy as np
from math import sin, cos, radians

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                     "hatch.linewidth": 0.35, "savefig.facecolor": "white", "pdf.fonttype": 42})
INK = "#111111"; GREY = "#8f8f8f"; LIGHT = "#e9e9e9"; MID = "#c7c7c7"; DARK = "#666666"
ACC = "#b03a2e"; BLUE = "#1f4e79"; GREEN = "#1e6b3a"

L = 220.0; A = np.array([0.0, 40.0]); B = np.array([180.0, 40.0])
BW, BT, EXT = 30.0, 8.0, 18.0
PLAT, RISER = 18.0, 12.0
PHI = 130.0
R_DISC = 60.0
HOLE_STEP = 5.0
PHI_MIN, PHI_MAX = 80.0, 190.0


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


def sector(ax, c, r, a0, a1, fc="#dfdfdf", ec=INK, lw=1.0, z=5, inner=42.0):
    pts = [(c[0] + r * cos(radians(a)), c[1] + r * sin(radians(a))) for a in np.arange(a0, a1 + .01, 2)]
    pts += [(c[0] + inner * cos(radians(a)), c[1] + inner * sin(radians(a))) for a in np.arange(a1, a0 - .01, -2)]
    ax.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, lw=lw, zorder=z))


fig = plt.figure(figsize=(16.54, 10.4))
fig.text(0.025, 0.958, "BLOKADA NA OSI RAMIENIA — tarcza z otworami + wsuwany bolec („haczyk”)",
         fontsize=14.5, fontweight="bold")
fig.text(0.025, 0.918, "Podnosisz ręką, bolec wsuwasz w otwór — blokada mechaniczna na wybranej wysokości. Bez silnika i bez sprężyny gazowej.",
         fontsize=8.8, color="#333")

# ---------------------------------------------------------------- A. widok z boku
ax = new_ax(fig, [0.020, 0.405, 0.555, 0.485], (-310, 350), (-80, 350))
ax.set_title("A — WIDOK Z BOKU (tarcza na końcu osi, poza platformą)", fontsize=9.8, loc="left", pad=4)

ax.add_patch(Rectangle((-280, -18), 610, 18, facecolor=LIGHT, edgecolor="#555",
                       lw=0.8, hatch="////", zorder=1))
for p in (A, B):
    ax.add_patch(Rectangle((p[0] - 24, 0), 48, 40, facecolor="#f7f7f7", edgecolor=INK, lw=0.8, zorder=5))

v = L * np.array([cos(radians(PHI)), sin(radians(PHI))])
P1, P2 = A + v, B + v
for p1, p2 in ((A, P1), (B, P2)):
    ax.add_patch(Polygon(bar_poly(p1, p2), closed=True, facecolor=LIGHT, edgecolor=INK, lw=1.0, zorder=4))
for q in (A, B, P1, P2):
    bore(ax, q)

py0 = P1[0] - 30
ax.add_patch(Rectangle((py0, P1[1] + RISER), 240, PLAT, facecolor=LIGHT, edgecolor=INK, lw=1.1, zorder=8))
ax.add_patch(FancyBboxPatch((py0 + 60, P1[1] + RISER + PLAT + 2), 120, 18,
                            boxstyle="round,pad=0,rounding_size=4", facecolor="#3a3a3a",
                            edgecolor=INK, lw=0.6, zorder=9))
ax.text(py0 + 120, P1[1] + RISER + PLAT + 11, "klawiatura", color="white",
        ha="center", va="center", fontsize=6.2, zorder=10)

# tarcza
sector(ax, A, R_DISC, PHI_MIN, PHI_MAX, fc="#d9d9d9", lw=1.1, z=6)
for ang in np.arange(PHI_MIN + 5, PHI_MAX, HOLE_STEP):
    q = (A[0] + R_DISC * cos(radians(ang)), A[1] + R_DISC * sin(radians(ang)))
    ax.add_patch(Circle(q, 4.0, facecolor="white", edgecolor=INK, lw=0.7, zorder=7))
ax.add_patch(Circle(A, 5, facecolor=INK, edgecolor=INK, zorder=9))

# bolec (w otworze na 135 deg) + prowadnica + sprezyna + raczka
ang = 135.0
u = np.array([cos(radians(ang)), sin(radians(ang))])
pin_in = A + R_DISC * u
pin_out = A + (R_DISC + 45) * u
ax.plot([pin_in[0], pin_out[0]], [pin_in[1], pin_out[1]], color=ACC, lw=4.0,
        solid_capstyle="round", zorder=12)
guide = A + (R_DISC + 30) * u
ax.add_patch(Circle(guide, 7, facecolor="#f0f0f0", edgecolor=INK, lw=0.9, zorder=13))
ax.plot([A[0] + (R_DISC + 20) * u[0], pin_out[0]], [A[1] + (R_DISC + 20) * u[1], pin_out[1]],
        color=GREY, lw=2.0, zorder=11)
ax.add_patch(Circle(pin_out, 4.5, facecolor="#e8e8e8", edgecolor=INK, lw=0.8, zorder=14))
# wspornik bolca
ax.add_patch(Rectangle((guide[0] - 6, 0), 12, guide[1] - 6, facecolor="#f4f4f4",
                       edgecolor=INK, lw=0.7, zorder=3))
leader = None
ax.annotate("bolec wsuwany w otwór\n(8 mm, stal)", xy=pin_in, xytext=(-300, 190), fontsize=6.6,
            arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=1, shrinkB=1))
ax.annotate("tarcza z otworami co 5°\n(R = 60, Al/stal 6 mm)", xy=tuple(A + 55 * np.array([cos(radians(160)), sin(radians(160))])),
            xytext=(-300, 285), fontsize=6.6,
            arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=1, shrinkB=1))
ax.annotate("sprężyna dociska bolec", xy=tuple(guide), xytext=(-120, 150), fontsize=6.2,
            arrowprops=dict(arrowstyle="-", lw=0.5, color=GREY, shrinkA=1, shrinkB=1))
ax.annotate("", xy=(P1[0] + 45, P1[1] + 30), xytext=(P1[0] + 15, P1[1] + 45),
            arrowprops=dict(arrowstyle="-|>", lw=1.1, color=GREEN, mutation_scale=10))
ax.text(P1[0] + 20, P1[1] + 52, "ręka: ~4 kg", fontsize=6.8, color=GREEN)

# ---------------------------------------------------------------- B. widok z przodu
ax2 = new_ax(fig, [0.600, 0.430, 0.385, 0.460], (-370, 370), (-90, 320))
ax2.set_title("B — WIDOK Z PRZODU (tarcze poza platformą)", fontsize=9.8, loc="left", pad=4)
ax2.add_patch(Rectangle((-320, -18), 640, 18, facecolor=LIGHT, edgecolor="#555",
                        lw=0.8, hatch="////", zorder=1))
for sgn in (-1, 1):
    for xp in (237, 263):
        ax2.add_patch(Rectangle((sgn * xp - 4, 40), 8, P1[1] - 40, facecolor=LIGHT,
                                edgecolor=INK, lw=0.8, zorder=4))
    ax2.add_patch(Rectangle((sgn * 250 - 24, 0), 48, 40, facecolor="#f7f7f7",
                            edgecolor=INK, lw=0.8, zorder=5))
ax2.add_patch(Rectangle((-270, P1[1] + RISER), 540, PLAT, facecolor=LIGHT, edgecolor=INK, lw=1.1, zorder=8))
ax2.plot([-300, 300], [40, 40], color=INK, lw=3.0, zorder=6)
for sgn in (-1, 1):
    ax2.add_patch(Rectangle((sgn * 300 - 3, 40 - R_DISC), 6, 2 * R_DISC, facecolor="#cfcfcf",
                            edgecolor=INK, lw=0.8, zorder=7))
    ax2.plot([sgn * 300, sgn * 300], [40 + R_DISC, 40 + R_DISC + 20], color=ACC, lw=3.0, zorder=8)
ax2.text(0, -8, "oś ramienia (przechodzi przez obie tarcze)", ha="center", fontsize=6.2)
ax2.annotate("tarcza Ø120 przy x = ±300\n(platforma ma ±270 → nie koliduje)",
             xy=(300, 40 + 30), xytext=(40, 150), fontsize=6.4,
             arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=1, shrinkB=1))
ax2.text(-365, 285, "platforma 540", fontsize=6.4, color=GREY)

# ---------------------------------------------------------------- C. detal
ax3 = new_ax(fig, [0.600, 0.085, 0.385, 0.290], (-95, 95), (-60, 70))
ax3.set_title("C — DETAL: bolec w otworze", fontsize=9.8, loc="left", pad=4)
c = np.array([0.0, 20.0])
sector(ax3, c, 45, 100, 175, fc="#d9d9d9", lw=1.0, z=3, inner=32)
for ang in np.arange(105, 175, 5):
    q = (c[0] + 45 * cos(radians(ang)), c[1] + 45 * sin(radians(ang)))
    ax3.add_patch(Circle(q, 3.0, facecolor="white", edgecolor=INK, lw=0.6, zorder=4))
ax3.add_patch(Circle(c, 3.5, facecolor=INK, zorder=4))
u = np.array([cos(radians(140)), sin(radians(140))])
p_in = c + 45 * u
p_out = c + 72 * u
ax3.plot([p_in[0], p_out[0]], [p_in[1], p_out[1]], color=ACC, lw=5, solid_capstyle="round", zorder=8)
ax3.add_patch(Circle(c + 60 * u, 5.5, facecolor="#f0f0f0", edgecolor=INK, lw=0.8, zorder=9))
tvec = np.array([u[1], -u[0]])          # styczna (kierunek obciazenia)
p_f = c + 45 * u
ax3.annotate("", xy=tuple(p_f + 22 * tvec), xytext=tuple(p_f + 4 * tvec),
             arrowprops=dict(arrowstyle="-|>", lw=1.4, color=ACC, mutation_scale=11))
ax3.text(-92, 62, "F ≈ 140 N stycznie\n(≈530 N z rękami)", fontsize=6.4, color=ACC)
ax3.text(-92, -20, "Bolec Ø8 w otworze Ø8,2; tarcza 6 mm.\nOpór na otworze ~11 MPa →\nspokojnie stal/Al.\nKrok 5° → platforma 4–15 mm.", fontsize=6.3, va="top")

# ---------------------------------------------------------------- notatka
axn = fig.add_axes([0.020, 0.055, 0.555, 0.300])
axn.set_xlim(0, 1); axn.set_ylim(0, 1); axn.axis("off")
axn.add_patch(FancyBboxPatch((0.004, 0.02), 0.992, 0.96, boxstyle="round,pad=0.004,rounding_size=0.01",
                             facecolor="#fffdf7", edgecolor="#b8860b", lw=0.9))
axn.text(0.02, 0.90, "JAK DZIAŁA", fontsize=8.8, fontweight="bold", color="#7a5b00")
axn.text(0.02, 0.77,
         "1. Podnosisz platformę ręką (~4 kg) — tarcza obraca się razem z osią.\n"
         "2. Wsuwasz bolec w najbliższy otwór → platforma zablokowana.\n"
         "3. Chcesz opuścić: wyciągasz bolec, opuszczasz, wsuwasz w inny otwór.\n"
         "4. Sprężyna dociska bolec — sam nie wypadnie.",
         fontsize=7.0, va="top", color="#222")
axn.text(0.02, 0.48, "DLACZEGO TAK", fontsize=8.8, fontweight="bold", color="#7a5b00")
axn.text(0.02, 0.35,
         "• Blokada jest na osi napędu (tak jak chciałeś) — nie na łuku platformy.\n"
         "• Tarcze są na końcach osi (x = ±300), poza platformą (±270) → nic nie koliduje.\n"
         "• Moment: 8,6 N·m (samo) / 32 N·m (z rękami) → na R = 60 to 143 N / 533 N na bolcu.\n"
         "• Koszt: 2 tarcze (laser/Al) + 2 bolce + sprężyny + uchwyty ≈ 80–150 zł.",
         fontsize=7.0, va="top", color="#222")

fig.savefig("/home/p/git/other/szuflada/koncept/07_zapadki_na_osi.png", dpi=190)
plt.close(fig)
print("ok 07")
