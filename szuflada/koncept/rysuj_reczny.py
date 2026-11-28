#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wariant reczny: podnoszenie reka + zapadka (zebatka lukowa / wal z haczykami)."""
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

L = 220.0; A = np.array([0.0, 40.0]); B = np.array([180.0, 40.0])
BW, BT, EXT = 30.0, 8.0, 18.0
PLAT, RISER = 18.0, 12.0
PHI = 130.0
R_SEC = 60.0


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


fig = plt.figure(figsize=(16.54, 10.0))
fig.text(0.025, 0.955, "WARIANT RĘCZNY — podnosisz ręką, blokuje „wał z haczykami” (zapadka)",
         fontsize=14.5, fontweight="bold")
fig.text(0.025, 0.915, "Bez silnika, śruby, sterownika i zasilania. Siła ręki ≈ 4 kg, a blokada trzyma nawet czyjś ciężar.",
         fontsize=8.8, color="#333")

# ---------------------------------------------------------------- A. widok
ax = new_ax(fig, [0.025, 0.36, 0.56, 0.52], (-320, 340), (-80, 350))
ax.set_title("A — WIDOK Z BOKU (pozycja robocza, ramiona 50°)", fontsize=10, loc="left", pad=4)

ax.add_patch(Rectangle((-280, -18), 600, 18, facecolor=LIGHT, edgecolor="#555",
                       lw=0.8, hatch="////", zorder=1))
# wsporniki czopow
for p in (A, B):
    ax.add_patch(Rectangle((p[0] - 24, 0), 48, 40, facecolor="#f7f7f7", edgecolor=INK, lw=0.8, zorder=5))

v = L * np.array([cos(radians(PHI)), sin(radians(PHI))])
P1, P2 = A + v, B + v
for p1, p2 in ((A, P1), (B, P2)):
    ax.add_patch(Polygon(bar_poly(p1, p2), closed=True, facecolor=LIGHT, edgecolor=INK, lw=1.0, zorder=4))
for q in (A, B, P1, P2):
    bore(ax, q)

# platforma
py0 = P1[0] - 30
ax.add_patch(Rectangle((py0, P1[1] + RISER), 240, PLAT, facecolor=LIGHT, edgecolor=INK, lw=1.1, zorder=8))
ax.add_patch(FancyBboxPatch((py0 + 60, P1[1] + RISER + PLAT + 2), 120, 18,
                            boxstyle="round,pad=0,rounding_size=4",
                            facecolor="#3a3a3a", edgecolor=INK, lw=0.6, zorder=9))
ax.text(py0 + 120, P1[1] + RISER + PLAT + 11, "klawiatura", color="white",
        ha="center", va="center", fontsize=6.2, zorder=10)

# zebatka lukowa (sektor) na osi
pts = []
a0, a1, step = 78, 188, 5
for ang in np.arange(a0, a1 + 0.1, step):
    r = R_SEC
    pts.append((A[0] + r * cos(radians(ang)), A[1] + r * sin(radians(ang))))
    r2 = R_SEC - 5
    pts.append((A[0] + r2 * cos(radians(ang + step / 2)), A[1] + r2 * sin(radians(ang + step / 2))))
inner = [(A[0] + 42 * cos(radians(ang)), A[1] + 42 * sin(radians(ang)))
         for ang in np.arange(a1, a0 - 0.1, -step)]
ax.add_patch(Polygon(pts + inner, closed=True, facecolor="#cfcfcf", edgecolor=INK, lw=1.0, zorder=6))
ax.add_patch(Circle(A, 4, facecolor=INK, edgecolor=INK, zorder=10))

# zapadka na bazie
paw_piv = np.array([-108.0, 30.0])
paw_tip = np.array([A[0] + (R_SEC + 2) * cos(radians(163)), A[1] + (R_SEC + 2) * sin(radians(163))])
ax.add_patch(Polygon(bar_poly(paw_piv, paw_tip, w=10, ext=6), closed=True,
                     facecolor="#e2e2e2", edgecolor=INK, lw=1.0, zorder=11))
ax.add_patch(Circle(paw_piv, 4, facecolor="white", edgecolor=INK, lw=0.8, zorder=12))
ax.plot([paw_piv[0] - 4, paw_piv[0] - 10], [paw_piv[1] - 4, paw_piv[1] - 14], color=INK, lw=1.2, zorder=12)
ax.add_patch(Arc((paw_piv[0] - 14, paw_piv[1] - 18), 14, 18, theta1=250, theta2=80, color=INK, lw=0.8, zorder=12))
ax.text(-135, 4, "sprężyna", fontsize=6.2, ha="center")

# linka do dzwigni z przodu
ax.plot([paw_piv[0] - 6, 250], [paw_piv[1] + 2, 34], color=BLUE, lw=1.2, ls=(0, (6, 2)), zorder=9)
ax.add_patch(FancyBboxPatch((245, 26), 40, 12, boxstyle="round,pad=0,rounding_size=3",
                            facecolor="#e8eef6", edgecolor=BLUE, lw=0.9, zorder=10))
ax.text(265, 18, "dźwignia / pedał", fontsize=6.4, ha="center", va="top", color=BLUE)

ax.annotate("zębatka łukowa (R = 60)\nna osi tylnego ramienia", xy=(A[0] + 60 * cos(radians(120)),
            A[1] + 60 * sin(radians(120))), xytext=(-300, 250), fontsize=6.6,
            arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=1, shrinkB=1))
ax.annotate("zapadka ze sprężyną\n(blokuje opadanie)", xy=tuple(paw_tip), xytext=(-300, 120), fontsize=6.6,
            arrowprops=dict(arrowstyle="-", lw=0.55, color=INK, shrinkA=1, shrinkB=1))
ax.annotate("linka → dźwignia\n(zwolnienie)", xy=(120, 32), xytext=(170, 120), fontsize=6.4,
            color=BLUE, arrowprops=dict(arrowstyle="-", lw=0.5, color=BLUE, shrinkA=1, shrinkB=1))
ax.annotate("", xy=(P1[0] + 40, P1[1] + 30), xytext=(P1[0] + 10, P1[1] + 45),
            arrowprops=dict(arrowstyle="-|>", lw=1.1, color=GREEN, mutation_scale=10))
ax.text(P1[0] + 15, P1[1] + 52, "ręka: ~4 kg", fontsize=6.8, color=GREEN)

dim_h = None
ax.annotate("", xy=(py0, 300), xytext=(py0 + 240, 300),
            arrowprops=dict(arrowstyle="<|-|>", lw=0.6, color=GREY, shrinkA=0, shrinkB=0, mutation_scale=6))
ax.text(py0 + 120, 303, "platforma 240", ha="center", fontsize=6.4, color=GREY)

# ---------------------------------------------------------------- B. detal
ax2 = new_ax(fig, [0.62, 0.40, 0.36, 0.44], (-105, 55), (-40, 110))
ax2.set_title("B — DETAL ZAPADKI", fontsize=10, loc="left", pad=4)

c = np.array([0.0, 40.0])
pts2 = []
for ang in np.arange(95, 176, 5):
    pts2.append((c[0] + 60 * cos(radians(ang)), c[1] + 60 * sin(radians(ang))))
    pts2.append((c[0] + 55 * cos(radians(ang + 2.5)), c[1] + 55 * sin(radians(ang + 2.5))))
inner2 = [(c[0] + 45 * cos(radians(ang)), c[1] + 45 * sin(radians(ang)))
          for ang in np.arange(175, 94, -5)]
ax2.add_patch(Polygon(pts2 + inner2, closed=True, facecolor="#cfcfcf", edgecolor=INK, lw=1.0, zorder=4))
ax2.add_patch(Circle(c, 4, facecolor=INK, zorder=6))
ax2.plot([c[0] - 8, c[0] + 8], [c[1], c[1]], color=GREY, lw=0.5, ls=(0, (2, 2)))
ax2.plot([c[0], c[0]], [c[1] - 8, c[1] + 8], color=GREY, lw=0.5, ls=(0, (2, 2)))

piv = np.array([-78.0, 30.0])
tip = np.array([c[0] + 62 * cos(radians(160)), c[1] + 62 * sin(radians(160))])
ax2.add_patch(Polygon(bar_poly(piv, tip, w=10, ext=7), closed=True, facecolor="#e2e2e2",
                      edgecolor=INK, lw=1.1, zorder=7))
ax2.add_patch(Circle(piv, 4, facecolor="white", edgecolor=INK, lw=0.8, zorder=8))
ax2.add_patch(Arc((piv[0] - 12, piv[1] - 16), 12, 16, theta1=250, theta2=80, color=INK, lw=0.8, zorder=8))
ax2.plot([piv[0] - 4, -95], [piv[1] - 2, piv[1] - 18], color=BLUE, lw=1.1, ls=(0, (5, 2)), zorder=7)

ax2.annotate("", xy=(c[0] + 52 * cos(radians(150)) + 6, c[1] + 52 * sin(radians(150)) + 2),
             xytext=(c[0] + 52 * cos(radians(150)) + 24, c[1] + 52 * sin(radians(150)) + 10),
             arrowprops=dict(arrowstyle="-|>", lw=1.2, color=ACC, mutation_scale=10))
ax2.text(-102, 88, "F ≈ 140 N\n(≈530 N z rękami)", fontsize=6.4, color=ACC)

ax2.text(-100, -8, "Stal/aluminium 4–6 mm. Ząb 5° →\nkrok platformy 4–15 mm. Zarys zęba\njednostronny: w górę przeskakuje,\nw dół blokuje.", fontsize=6.3, va="top")
ax2.annotate("Oś obrotu", xy=(0, 40), xytext=(12, 52), fontsize=6.0, color="#555",
             arrowprops=dict(arrowstyle="-", lw=0.4, color="#555", shrinkA=0, shrinkB=2))

# ---------------------------------------------------------------- C. notatka
axn = fig.add_axes([0.025, 0.045, 0.94, 0.26])
axn.set_xlim(0, 1); axn.set_ylim(0, 1); axn.axis("off")
axn.add_patch(FancyBboxPatch((0.004, 0.02), 0.992, 0.96, boxstyle="round,pad=0.004,rounding_size=0.01",
                             facecolor="#fffdf7", edgecolor="#b8860b", lw=0.9))
axn.text(0.015, 0.88, "JAK TO DZIAŁA", fontsize=8.6, fontweight="bold", color="#7a5b00")
axn.text(0.015, 0.74,
         "• Podnosisz platformę ręką (~4 kg) — zapadka przeskakuje po zębach i blokuje na wybranej wysokości.\n"
         "• Opuszczasz: naciskasz dźwignię/pedał z przodu → linka odchyla zapadkę → platforma schodzi.\n"
         "• Sprężyna zawsze dociska zapadkę (bezpieczeństwo: brak zasilania nie ma znaczenia).\n"
         "• Ząb jednostronny = w górę „klik-klik”, w dół twarda blokada.",
         fontsize=7.0, va="top", color="#222")
axn.text(0.015, 0.46, "LICZBY", fontsize=8.6, fontweight="bold", color="#7a5b00")
axn.text(0.015, 0.32,
         "Moment na osi: 8,6 N·m (samo) / 32 N·m (z rękami)  ·  siła na zębie przy R = 60: 143 N / 533 N\n"
         "Krok: 5° → platforma skacze 4–15 mm (gęściej przy górze — tam gdzie się pracuje)  ·  koszt ~80–150 zł\n"
         "Zaleta: brak silnika, sterownika, zasilania i hałasu; trzyma bez prądu.  Wada: ręczne, skokowe.",
         fontsize=7.0, va="top", color="#222")
axn.text(0.015, 0.13, "WARIANTY", fontsize=8.6, fontweight="bold", color="#7a5b00")
axn.text(0.015, 0.02,
         "A) zapadka + zębatka (powyżej) — najprostsza, jedna ręka w górę.   "
         "B) tarcza z otworami + bolec — gęstszy skok, ale trzeba wyciągać bolec w górę i w dół.   "
         "C) zacisk cierny — bezstopniowy, ale może się zsuwać pod ciężarem rąk.",
         fontsize=7.0, va="bottom", color="#222")

fig.savefig("/home/p/git/other/szuflada/koncept/06_reczny_ratchet.png", dpi=190)
plt.close(fig)
print("ok 06")
