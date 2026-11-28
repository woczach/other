#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Skrajne pozycje + gdzie chowa sie sruba (koncept C, rownoleglobok)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch, Arc
import numpy as np
from math import sin, cos, radians, degrees, atan2, sqrt

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.6,
                     "hatch.linewidth": 0.35, "savefig.facecolor": "white", "pdf.fonttype": 42})
INK = "#111111"; GREY = "#8f8f8f"; LIGHT = "#e9e9e9"; MID = "#c7c7c7"; DARK = "#666666"
ACC = "#b03a2e"; BLUE = "#1f4e79"; GREEN = "#1e6b3a"

L = 220.0
A = np.array([0.0, 30.0]); B = np.array([180.0, 30.0])
BW, BT, EXT = 30.0, 8.0, 18.0
PLAT = 18.0; RISER = 12.0
C0 = np.array([-100.0, 15.0])
PHI_D, PHI_U = 168.0, 92.0
SIDE, PGAP = 250.0, 26.0


def arm(phi, base):
    return base + L * np.array([cos(radians(phi)), sin(radians(phi))])


P1D, P2D = arm(PHI_D, A), arm(PHI_D, B)
P1U, P2U = arm(PHI_U, A), arm(PHI_U, B)
C1D, C1U = P1D + np.array([30, -RISER]), P1U + np.array([30, -RISER])
L_D, L_U = np.linalg.norm(C1D - C0), np.linalg.norm(C1U - C0)
ANG_D = degrees(atan2(C1D[1] - C0[1], C1D[0] - C0[0]))
ANG_U = degrees(atan2(C1U[1] - C0[1], C1U[0] - C0[0]))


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


def draw_bar(ax, p1, p2, fc=LIGHT, ec=INK, lw=1.0, z=4):
    ax.add_patch(Polygon(bar_poly(p1, p2), closed=True, facecolor=fc, edgecolor=ec, lw=lw, zorder=z))


def bore(ax, p, z=6):
    ax.add_patch(Circle(p, 10.5, facecolor="white", edgecolor=INK, lw=0.7, zorder=z))
    ax.add_patch(Circle(p, 3.0, facecolor="white", edgecolor=INK, lw=0.6, zorder=z + 1))


def leader(ax, xy, xytext, text, fs=6.8, ha="left", va="center"):
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va, fontsize=fs,
                arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=1, shrinkB=1), zorder=30)


def dim_h(ax, x1, x2, y, label, up=False, fs=6.6, color=INK):
    ax.annotate("", xy=(x1, y), xytext=(x2, y),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.55, color=color, shrinkA=0, shrinkB=0, mutation_scale=6))
    s = 1 if up else -1
    ax.text((x1 + x2) / 2, y + s * 3.5, label, ha="center", va="bottom" if up else "top", fontsize=fs, color=color)


def dim_v(ax, y1, y2, x, label, right=True, fs=6.6, color=INK):
    ax.annotate("", xy=(x, y1), xytext=(x, y2),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.55, color=color, shrinkA=0, shrinkB=0, mutation_scale=6))
    s = 1 if right else -1
    ax.text(x + s * 4, (y1 + y2) / 2, label, ha="left" if right else "right", va="center",
            rotation=90, fontsize=fs, color=color)


def draw_actuator(ax, p0, p1, tube=70.0, z=12):
    p0 = np.array(p0, float); p1 = np.array(p1, float)
    u = (p1 - p0) / np.linalg.norm(p1 - p0); n = np.array([-u[1], u[0]])
    b = p0 + u * tube
    ax.add_patch(Polygon([p0 + n * 11, b + n * 11, b - n * 11, p0 - n * 11],
                         closed=True, facecolor="#dedede", edgecolor=INK, lw=0.9, zorder=z))
    ax.add_patch(Polygon([p0 + u * 4 + n * 7, p0 + u * 28 + n * 7,
                          p0 + u * 28 - n * 7, p0 + u * 4 - n * 7],
                         closed=True, facecolor="#4a4a4a", edgecolor=INK, lw=0.6, zorder=z + 1))
    ax.add_patch(Polygon([b + n * 5.5, p1 + n * 5.5, p1 - n * 5.5, b - n * 5.5],
                         closed=True, facecolor=MID, edgecolor=INK, lw=0.7, zorder=z + 1))
    for q in (p0, p1):
        ax.add_patch(Circle(q, 5.5, facecolor="white", edgecolor=INK, lw=0.9, zorder=z + 2))
        ax.add_patch(Circle(q, 2.0, facecolor="white", edgecolor=INK, lw=0.5, zorder=z + 3))


def draw_scene(ax, P1, P2, title, note, down=False):
    # baza
    ax.add_patch(Rectangle((-280, -18), 560, 18, facecolor=LIGHT, edgecolor="#555",
                           lw=0.8, hatch="////", zorder=1))
    # kanal bazy na srube
    ax.add_patch(Rectangle((-265, 0), 245, 44, facecolor="#f4f4f4", edgecolor=INK,
                           lw=0.8, zorder=2))
    ax.add_patch(Rectangle((-261, 4), 237, 36, facecolor="white", edgecolor=GREY,
                           lw=0.5, ls=(0, (3, 2)), zorder=2.2))
    zs = 20.0
    ax.add_patch(Rectangle((-255, zs - 4), 225, 8, facecolor=MID, edgecolor=INK, lw=0.6, zorder=3))
    for xx in np.arange(-251, -35, 6):
        ax.plot([xx, xx + 2.4], [zs - 3.4, zs + 3.4], color=INK, lw=0.3, zorder=4)
    for xx in (-261, -36):
        ax.add_patch(Rectangle((xx, zs - 7), 7, 14, facecolor="#d0d0d0", edgecolor=INK, lw=0.5, zorder=4))
    # dzwignia + korbowod + nakretka
    u = (P1 - A) / L
    E = A + 110.0 * u
    yn = E[0] - sqrt(140.0 ** 2 - (E[1] - zs) ** 2)
    ax.add_patch(Polygon(bar_poly(A, E, w=16, ext=6), closed=True, facecolor="#c9d8e8",
                         edgecolor=BLUE, lw=1.0, zorder=7))
    ax.plot([yn, E[0]], [zs, E[1]], color=BLUE, lw=2.2, solid_capstyle="round", zorder=8)
    ax.add_patch(Rectangle((yn - 10, zs - 11), 20, 22, facecolor="#b9b9b9", edgecolor=INK, lw=0.8, zorder=9))
    ax.add_patch(Circle((yn, zs), 4, facecolor="white", edgecolor=BLUE, lw=1.0, zorder=10))
    ax.add_patch(Circle(tuple(E), 4, facecolor="white", edgecolor=BLUE, lw=1.0, zorder=10))
    # wsporniki czopow
    for p in (A, B):
        ax.add_patch(Rectangle((p[0] - 24, 0), 48, 30, facecolor="#f7f7f7", edgecolor=INK,
                               lw=0.8, zorder=5))
    # ramiona
    draw_bar(ax, A, P1); draw_bar(ax, B, P2)
    for q in (A, B, P1, P2):
        bore(ax, q)
    # platforma
    py0 = P1[0] - 30
    ax.add_patch(Rectangle((py0, P1[1] + RISER), 240, PLAT, facecolor=LIGHT,
                           edgecolor=INK, lw=1.1, zorder=10))
    ax.add_patch(FancyBboxPatch((py0 + 60, P1[1] + RISER + PLAT + 2), 120, 18,
                                boxstyle="round,pad=0,rounding_size=4",
                                facecolor="#3a3a3a", edgecolor=INK, lw=0.6, zorder=11))
    ax.text(py0 + 120, P1[1] + RISER + PLAT + 11, "klawiatura", color="white",
            ha="center", va="center", fontsize=6.2, zorder=12)
    ax.set_title(title, fontsize=10.5, loc="left", pad=4)
    return E, yn


fig = plt.figure(figsize=(16.54, 10.2))
fig.text(0.5, 0.99, "ARCHIWUM — napęd śrubowy (zastąpiony przez 09_listwa_otwory.png)", ha="center", fontsize=8.2, color="#b03a2e")
fig.text(0.02, 0.965, "SKRAJNE POZYCJE — „totalnie na dół / totalnie w górę” i gdzie jest śruba",
         fontsize=14.5, fontweight="bold")
fig.text(0.02, 0.925, "Koncept C (równoległobok). Śruba leży poziomo w kanale bazy — nie zmienia długości ani położenia; jeździ po niej nakrętka i popycha dźwignię.",
         fontsize=8.8, color="#333")

axD = new_ax(fig, [0.015, 0.415, 0.465, 0.49], (-300, 310), (-70, 340))
ED, ynD = draw_scene(axD, P1D, P2D, "A — TOTALNIE NA DÓŁ  (ramiona 12° nad poziomem)", "")
dim_v(axD, 0, P1D[1] + RISER, -285, f"{P1D[1] + RISER:.0f}", right=False)
leader(axD, (-150, 20), (-150, -50), "śruba 200 mm w kanale bazy —\nleży i tylko się obraca", fs=6.4, ha="center")
leader(axD, (-70, 44), (30, 120), "dźwignia 110 mm + korbowód\n(w osi X=0 — na rysunku pokrywa się z ramieniem)", fs=6.2)

axU = new_ax(fig, [0.515, 0.415, 0.465, 0.49], (-300, 310), (-70, 340))
EU, ynU = draw_scene(axU, P1U, P2U, "B — TOTALNIE W GÓRĘ  (ramiona 88°)", "")
dim_v(axU, 0, P1U[1] + RISER, -285, f"{P1U[1] + RISER:.0f}", right=False)
leader(axU, (-150, 20), (-200, -50), "ta sama śruba, to samo miejsce w bazie", fs=6.4, ha="center")
leader(axU, (EU[0], EU[1]), (60, 200), "dźwignia podniesiona — śruba cały czas\nw tym samym miejscu w bazie", fs=6.2)

# wspolne wymiary ruchu

# ---------------------------------------------------------------- tabela
axt = fig.add_axes([0.045, 0.06, 0.52, 0.30])
axt.axis("off")
axt.set_title("Dlaczego „totalnie na dół” nie znaczy 0° — i co to znaczy dla śruby", fontsize=9.4, loc="left", pad=4)
rows = [
    ["kąt ramion", "platforma nad bazą", "siła w korbowodzie", "moment śruby", "N20 100 / 50 obr/min"],
    ["0° (płasko)", "~42 mm", "≈1120 N", "≈7,6 kg·cm", "nie / nie"],
    ["5°", "~61 mm", "≈353 N", "≈2,4 kg·cm", "nie / nie"],
    ["12°  ← pokazane", "~88 mm", "≈181 N", "≈1,2 kg·cm", "nie / granica"],
    ["20°", "~117 mm", "≈117 N", "≈0,8 kg·cm", "nie / OK"],
    ["30°", "~152 mm", "≈82 N", "≈0,55 kg·cm", "granica / OK"],
    ["88° (pion)", "~262 mm", "≈5 N", "≈0,03 kg·cm", "OK / OK"],
]
tbl = axt.table(cellText=rows[1:], colLabels=rows[0], colWidths=[0.17, 0.20, 0.20, 0.20, 0.23],
                bbox=[0, 0, 1, 1], cellLoc="center")
tbl.auto_set_font_size(False); tbl.set_fontsize(6.8)
for (r, c), cell in tbl.get_celld().items():
    cell.set_linewidth(0.45); cell.set_edgecolor("#888")
    if r == 0:
        cell.set_text_props(weight="bold"); cell.set_facecolor("#eaeef3")
    if r == 3:
        cell.set_facecolor("#eaf3ea")
    if r == 1:
        cell.set_facecolor("#fbe9e7")

# ---------------------------------------------------------------- notatki
axn = fig.add_axes([0.59, 0.055, 0.39, 0.31])
axn.set_xlim(0, 1); axn.set_ylim(0, 1); axn.axis("off")
axn.add_patch(FancyBboxPatch((0.005, 0.005), 0.99, 0.99, boxstyle="round,pad=0.005,rounding_size=0.015",
                             facecolor="#fffdf7", edgecolor="#b8860b", lw=0.9))
axn.text(0.03, 0.93, "GDZIE CHOWA SIĘ ŚRUBA", fontsize=8.6, fontweight="bold", color="#7a5b00")
axn.text(0.03, 0.84,
         "Śruba 200 mm leży poziomo w kanale bazy i NIE zmienia położenia.\n"
         "Kręcąc się, przesuwa nakrętkę (120 mm), a ta przez korbowód\n"
         "popycha dźwignię na osi ramienia.\n"
         "• przy złożeniu (A) śruba jest pod platformą, w kanale,\n"
         "• przy podniesieniu (B) zostaje w tym samym miejscu, w bazie.\n"
         "Kanał można zabudować osłoną — śruba jest niewidoczna\n"
         "w obu położeniach. Nic nie musi się „chować”.",
         fontsize=6.8, va="top", color="#222")
axn.text(0.03, 0.40, "OGRANICZENIE — WAŻNE", fontsize=8.4, fontweight="bold", color=ACC)
axn.text(0.03, 0.32,
         "Im bardziej płasko, tym większy moment trzeba włożyć w oś.\n"
         "Dźwignia pozwala ruszyć nawet z 0°, ale wtedy potrzeba ~7,6 kg·cm.\n"
         "N20 50 obr/min (~1,0 kg·cm) pracuje od ~20° (platforma ~117 mm),\n"
         "N20 100 (~0,5 kg·cm) dopiero od ~50° (platforma ~183 mm).\n\n"
         "Wniosek: N20 100 sam NIE podniesie z dołu — potrzebna sprężyna\n"
         "(~30 N), mocniejszy silnik/przekładnia albo dłuższa dźwignia\n"
         "(mniejsza siła, ale dłuższa śruba) — do optymalizacji w 3D.",
         fontsize=6.7, va="top", color="#333")

fig.text(0.02, 0.012, "Skrajne pozycje · koncept C · skok 174 mm, wysuw 208 mm · wymiary przykładowe",
         fontsize=6.6, color="#555")
fig.text(0.975, 0.012, "1:2 (A3)", fontsize=6.6, color="#555", ha="right")

fig.savefig("/home/p/git/other/szuflada/koncept/03_skrajne.png", dpi=190)
plt.close(fig)
print("ok 03")
