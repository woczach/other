#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Zasada dzialania sruby + poprawione miejsce sruby w mechanizmie."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch, FancyArrowPatch
import numpy as np
from math import sin, cos, radians, degrees, sqrt, atan2

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.6,
                     "hatch.linewidth": 0.35, "savefig.facecolor": "white", "pdf.fonttype": 42})
INK = "#111111"; GREY = "#8f8f8f"; LIGHT = "#e9e9e9"; MID = "#c7c7c7"; DARK = "#666666"
ACC = "#b03a2e"; BLUE = "#1f4e79"

fig = plt.figure(figsize=(16.54, 9.6))

fig.text(0.5, 0.99, "ARCHIWUM — zasada śruby (napęd zastąpiony listwą z otworami + bolcem)", ha="center", fontsize=8.2, color="#b03a2e")
fig.text(0.025, 0.955, "ŚRUBA SIĘ NIE WYDŁUŻA — kręci się, a nakrętka po niej jedzie", fontsize=14.5, fontweight="bold")
fig.text(0.025, 0.915, "To dlatego śruba 200 mm nie może „schować się” do 97 mm. Cały zespół ma zawsze min. śruba + silnik + końcówki.",
         fontsize=8.8, color="#333")

# ---------------------------------------------------------------- zasada
ax = fig.add_axes([0.025, 0.44, 0.94, 0.42])
ax.set_xlim(-60, 400); ax.set_ylim(-20, 290); ax.set_aspect("equal", adjustable="box"); ax.axis("off")
ax.set_title("ZASADA: trzy stany tego samego siłownika (śruba ta sama, 200 mm)", fontsize=9.6, loc="left", pad=4)

states = [(30, 0), (90, 95), (150, 190)]
for xn, yy in states:
    # silnik
    ax.add_patch(Rectangle((-34, yy - 6), 30, 12, facecolor="#4a4a4a", edgecolor=INK, lw=0.8, zorder=3))
    ax.text(-19, yy - 12, "N20", ha="center", va="top", fontsize=5.8)
    # sruba (stala dlugosc 200)
    ax.add_patch(Rectangle((0, yy - 4), 200, 8, facecolor=MID, edgecolor=INK, lw=0.6, zorder=3))
    for xx in np.arange(4, 198, 6):
        ax.plot([xx, xx + 2.4], [yy - 3.4, yy + 3.4], color=INK, lw=0.3, zorder=4)
    # lozysko podporowe na koncu sruby
    ax.add_patch(Rectangle((196, yy - 7), 6, 14, facecolor="#d0d0d0", edgecolor=INK, lw=0.5, zorder=4))
    # nakretka
    ax.add_patch(Rectangle((xn - 10, yy - 13), 20, 26, facecolor="#b9b9b9", edgecolor=INK, lw=0.8, zorder=6))
    # rura/tloczysko (przezroczysta, widac srube w srodku)
    ax.add_patch(Rectangle((xn, yy - 10), 190, 20, facecolor="none", edgecolor=BLUE, lw=1.0, zorder=5))
    ax.add_patch(Circle((xn + 190, yy), 8, facecolor="white", edgecolor=BLUE, lw=1.0, zorder=7))
    ax.add_patch(Circle((xn + 190, yy), 3, facecolor="white", edgecolor=BLUE, lw=0.6, zorder=8))
    # wymiar dlugosci zespole
    ax.annotate("", xy=(-34, yy + 26), xytext=(xn + 190, yy + 26),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.5, color=ACC, shrinkA=0, shrinkB=0, mutation_scale=5))
    ax.text((xn + 190 - 34) / 2, yy + 29, f"{xn + 190 + 34:.0f} mm", ha="center", fontsize=6.4, color=ACC)

ax.annotate("", xy=(30, -24), xytext=(150, -24),
            arrowprops=dict(arrowstyle="<|-|>", lw=0.7, color=INK, shrinkA=0, shrinkB=0, mutation_scale=6))
ax.text(90, -27, "nakrętka jedzie 120 mm", ha="center", va="bottom", fontsize=6.6)
ax.annotate("", xy=(220, 232), xytext=(340, 232),
            arrowprops=dict(arrowstyle="<|-|>", lw=0.7, color=BLUE, shrinkA=0, shrinkB=0, mutation_scale=6))
ax.text(280, 235, "tłoczysko wysuwa się 120 mm", ha="center", va="bottom", fontsize=6.6, color=BLUE)
ax.annotate("śruba 200 mm — ZAWSZE TAKA SAMA,\ntylko się obraca", xy=(100, 95), xytext=(120, 268),
            fontsize=7.0, color=ACC, ha="left",
            arrowprops=dict(arrowstyle="-", lw=0.6, color=ACC, shrinkA=1, shrinkB=1))
ax.text(4, 250, "długość całego zespołu: 254 → 374 mm", fontsize=7.0, color=ACC, fontweight="bold")

# ---------------------------------------------------------------- mechanizm
ax2 = fig.add_axes([0.025, 0.05, 0.46, 0.34])
ax2.set_xlim(-290, 240); ax2.set_ylim(-65, 195); ax2.set_aspect("equal", adjustable="box"); ax2.axis("off")
ax2.set_title("Gdzie jest śruba w mechanizmie — leży w bazie (pozycja złożona)", fontsize=9.6, loc="left", pad=4)

L = 220.0; A = np.array([0.0, 30.0]); B = np.array([180.0, 30.0]); BW = 30.0; EXT = 18.0
RISER = 12.0; PHI = 168.0; a = 110.0; ZS = 20.0; ROD = 140.0
P1 = A + L * np.array([cos(radians(PHI)), sin(radians(PHI))])
P2 = B + L * np.array([cos(radians(PHI)), sin(radians(PHI))])
LEV = A + a * np.array([cos(radians(PHI)), sin(radians(PHI))])
YN = LEV[0] - sqrt(ROD ** 2 - (LEV[1] - ZS) ** 2)


def bar_poly(p1, p2, w=BW, ext=EXT):
    p1 = np.array(p1, float); p2 = np.array(p2, float)
    u = (p2 - p1) / np.linalg.norm(p2 - p1); n = np.array([-u[1], u[0]])
    aa = p1 - u * ext; bb = p2 + u * ext
    return [aa + n * w / 2, bb + n * w / 2, bb - n * w / 2, aa - n * w / 2]


ax2.add_patch(Rectangle((-270, -18), 510, 18, facecolor=LIGHT, edgecolor="#555", lw=0.8, hatch="////", zorder=1))
# kanal bazy ze sruba
ax2.add_patch(Rectangle((-260, 0), 230, 42, facecolor="#f4f4f4", edgecolor=INK, lw=0.8, zorder=2))
ax2.add_patch(Rectangle((-256, 4), 222, 34, facecolor="white", edgecolor=GREY, lw=0.5, ls=(0, (3, 2)), zorder=2.2))
# sruba w kanale
ax2.add_patch(Rectangle((-250, ZS - 4), 220, 8, facecolor=MID, edgecolor=INK, lw=0.6, zorder=3))
for xx in np.arange(-246, -34, 6):
    ax2.plot([xx, xx + 2.4], [ZS - 3.4, ZS + 3.4], color=INK, lw=0.3, zorder=4)
ax2.add_patch(Rectangle((-256, ZS - 6), 7, 12, facecolor="#d0d0d0", edgecolor=INK, lw=0.5, zorder=4))
ax2.add_patch(Rectangle((-37, ZS - 6), 7, 12, facecolor="#d0d0d0", edgecolor=INK, lw=0.5, zorder=4))
# nakretka
ax2.add_patch(Rectangle((YN - 10, ZS - 11), 20, 22, facecolor="#b9b9b9", edgecolor=INK, lw=0.8, zorder=6))
# ramiona
for p1, p2 in ((A, P1), (B, P2)):
    ax2.add_patch(Polygon(bar_poly(p1, p2), closed=True, facecolor=LIGHT, edgecolor=INK, lw=1.0, zorder=4))
    for q in (p1, p2):
        ax2.add_patch(Circle(q, 10.5, facecolor="white", edgecolor=INK, lw=0.7, zorder=6))
        ax2.add_patch(Circle(q, 3, facecolor="white", edgecolor=INK, lw=0.5, zorder=7))
# dzwignia
ax2.add_patch(Polygon(bar_poly(A, LEV, w=18, ext=8), closed=True, facecolor="#c9d8e8", edgecolor=BLUE, lw=1.0, zorder=7))
ax2.add_patch(Circle(A, 4, facecolor=BLUE, edgecolor=INK, lw=0.4, zorder=9))
# korbowod
ax2.plot([YN, LEV[0]], [ZS, LEV[1]], color=BLUE, lw=2.0, solid_capstyle="round", zorder=8)
ax2.add_patch(Circle((YN, ZS), 4, facecolor="white", edgecolor=BLUE, lw=1.0, zorder=9))
ax2.add_patch(Circle(tuple(LEV), 4, facecolor="white", edgecolor=BLUE, lw=1.0, zorder=9))
# platforma
py0 = P1[0] - 30
ax2.add_patch(Rectangle((py0, P1[1] + RISER), 240, 18, facecolor=LIGHT, edgecolor=INK, lw=1.1, zorder=9))
ax2.add_patch(FancyBboxPatch((py0 + 70, P1[1] + RISER + 20), 110, 16,
                             boxstyle="round,pad=0,rounding_size=4", facecolor="#3a3a3a", edgecolor=INK, lw=0.6, zorder=10))

ax2.annotate("śruba leży w kanale bazy\n(200 mm, nigdy się nie przesuwa)", xy=(-150, 20), xytext=(-282, -56),
             fontsize=6.4, color=ACC, arrowprops=dict(arrowstyle="-", lw=0.55, color=ACC, shrinkA=1, shrinkB=1))
ax2.annotate("dźwignia 110 mm + korbowód\n(w osi X=0, pod ramieniem)",
             xy=tuple(A + (LEV - A) * 0.55), xytext=(-275, 130), fontsize=6.4,
             arrowprops=dict(arrowstyle="-", lw=0.5, color=BLUE, shrinkA=1, shrinkB=1))

# ---------------------------------------------------------------- notatka
axn = fig.add_axes([0.515, 0.05, 0.465, 0.34])
axn.set_xlim(0, 1); axn.set_ylim(0, 1); axn.axis("off")
axn.add_patch(FancyBboxPatch((0.005, 0.005), 0.99, 0.99, boxstyle="round,pad=0.005,rounding_size=0.015",
                             facecolor="#fffdf7", edgecolor="#b8860b", lw=0.9))
axn.text(0.03, 0.93, "CO TO ZMIENIA", fontsize=9.0, fontweight="bold", color="#7a5b00")
axn.text(0.03, 0.83,
         "1. Śruba NIE jest siłownikiem teleskopowym między bazą a platformą —\n"
         "    tam się nie zmieści (200 mm + silnik = min. ~230 mm).\n\n"
         "2. Śruba leży POZIOMO w kanale bazy (200 mm) i tylko się obraca.\n"
         "    Po niej jeździ nakrętka (168 mm), a ona przez korbowód\n"
         "    popycha krótką dźwignię na osi ramienia.\n\n"
         "3. Dzięki temu śruba jest ZAWSZE w bazie — przy złożeniu pod\n"
         "    platformą, przy podnoszeniu w tym samym miejscu. Nic nie\n"
         "    musi się „chować”, bo nic się nie wydłuża.\n\n"
         "4. Dźwignia daje moment bezpośrednio na oś — dlatego mechanizm\n"
         "    może ruszyć nawet z pozycji prawie płaskiej (siłownik liniowy\n"
         "    w osi nie da rady — siła dąży do nieskończoności).",
         fontsize=6.9, va="top", color="#222")
axn.text(0.03, 0.265, "KOSZT: siła na dole", fontsize=8.6, fontweight="bold", color=ACC)
axn.text(0.03, 0.175,
         "Im bardziej płasko, tym większy moment trzeba włożyć w oś:\n"
         "12° → ~1,2 kg·cm,  20° → ~0,8 kg·cm,  88° → ~0,03 kg·cm.\n"
         "N20 100 (~0,5 kg·cm) uciągnie dopiero od ~50°; na dole potrzebny\n"
         "N20 30–50 obr/min, przekładnia albo sprężyna wyrównująca.",
         fontsize=6.7, va="top", color="#333")

fig.text(0.025, 0.018, "Zasada śruby i poprawione miejsce napędu · koncept C · szkic koncepcyjny",
         fontsize=6.6, color="#555")

fig.savefig("/home/p/git/other/szuflada/koncept/04_zasada_sruby.png", dpi=190)
plt.close(fig)
print("ok 04")
