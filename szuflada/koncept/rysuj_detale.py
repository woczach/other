#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rys. 2/2 — detale, BOM, zalozenia dla konceptu C (rownoleglobok)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch, FancyArrowPatch
import numpy as np

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 7.6,
    "axes.linewidth": 0,
    "savefig.facecolor": "white",
    "hatch.linewidth": 0.35,
    "pdf.fonttype": 42,
})
INK = "#111111"; GREY = "#8f8f8f"; LIGHT = "#e9e9e9"; MID = "#c7c7c7"; DARK = "#666666"
ACC = "#b03a2e"; BLUE = "#1f4e79"


def new_ax(fig, pos, xlim, ylim):
    ax = fig.add_axes(pos)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")
    return ax


def leader(ax, xy, xytext, text, fs=6.8, ha="left", va="center"):
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va, fontsize=fs,
                arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=1, shrinkB=1), zorder=30)


def dim_h(ax, x1, x2, y, label, up=True, fs=6.8, color=INK, tick=4, dy=3.0):
    ax.annotate("", xy=(x1, y), xytext=(x2, y),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.5, color=color, shrinkA=0, shrinkB=0, mutation_scale=5))
    s = 1 if up else -1
    ax.plot([x1, x1], [y, y + s * tick], color=color, lw=0.4)
    ax.plot([x2, x2], [y, y + s * tick], color=color, lw=0.4)
    ax.text((x1 + x2) / 2, y + s * dy, label, ha="center", va="bottom" if up else "top", fontsize=fs, color=color)


def dim_v(ax, y1, y2, x, label, right=True, fs=6.8, color=INK, tick=4, dx=3.0):
    ax.annotate("", xy=(x, y1), xytext=(x, y2),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.5, color=color, shrinkA=0, shrinkB=0, mutation_scale=5))
    s = 1 if right else -1
    ax.plot([x, x + s * tick], [y1, y1], color=color, lw=0.4)
    ax.plot([x, x + s * tick], [y2, y2], color=color, lw=0.4)
    ax.text(x + s * dx, (y1 + y2) / 2, label, ha="left" if right else "right", va="center",
            rotation=90, fontsize=fs, color=color)


fig = plt.figure(figsize=(16.54, 11.69))
fig.text(0.030, 0.958, "KONCEPT C — DETALE, MATERIAŁY I ZAŁOŻENIA", fontsize=15, fontweight="bold")
fig.text(0.030, 0.928, "Podnoszona podstawa klawiatury · równoległobok (pantograf) · 4 płaskowniki 30×8 na stronę · łożyska 6×21×7 · siłownik śrubowy M8×1,25 + N20",
         fontsize=8.8, color="#333")

# ---------------------------------------------------------------- D. przegub
ax = new_ax(fig, [0.030, 0.560, 0.300, 0.330], (-55, 135), (-62, 58))
ax.set_title("D — PRZEGUB (węzeł 1/2/3) — przekrój przez oś czopa", fontsize=9.6, loc="left", pad=4)

ax.plot([-45, 125], [0, 0], color=GREY, lw=0.4, ls=(0, (6, 3)), zorder=1)
# sruba (trzpien)
ax.add_patch(Rectangle((-18, -3), 62, 6, facecolor="#cfcfcf", edgecolor=INK, lw=0.5, zorder=2))
ax.add_patch(Rectangle((-30, -9), 12, 18, facecolor="#dcdcdc", edgecolor=INK, lw=0.8, zorder=3))
ax.add_patch(Circle((-24, 0), 3.2, facecolor="white", edgecolor=INK, lw=0.6, zorder=4))
# podkladki
for xx in (-18, 34):
    ax.add_patch(Rectangle((xx, -8), 2, 16, facecolor="#ececec", edgecolor=INK, lw=0.5, zorder=5))
# plaskowniki (przekroj 8 x 30) + lozysko (8 x 21)
for x0 in (0, 26):
    ax.add_patch(Rectangle((x0, -15), 8, 30, facecolor=LIGHT, edgecolor=INK, lw=0.9, zorder=5))
    ax.add_patch(Rectangle((x0, -10.5), 8, 21, facecolor="white", edgecolor=INK, lw=0.7, zorder=6))
    ax.add_patch(Rectangle((x0, -3), 8, 6, facecolor="#cfcfcf", edgecolor=INK, lw=0.5, zorder=7))
# wspornik miedzy plaszczyznami (18 x 30)
ax.add_patch(Rectangle((8, -15), 18, 30, facecolor="#dcdcdc", edgecolor=INK, lw=0.8, zorder=5))
ax.add_patch(Rectangle((8, -3), 18, 6, facecolor="white", edgecolor=INK, lw=0.5, zorder=6))
# nakretka
ax.add_patch(Rectangle((36, -7), 8, 14, facecolor="#dcdcdc", edgecolor=INK, lw=0.7, zorder=5))

dim_h(ax, 4, 30, -32, "26 (oś–oś płaszczyzn)", up=False, fs=6.4)
dim_h(ax, 8, 26, -40, "18", up=False, fs=6.2)
dim_h(ax, 0, 8, -48, "8", up=False, fs=6.2)
leader(ax, (4, 14.5), (-22, 30), "płaskownik 30×8\n(4 szt. / stronę)", fs=6.2, ha="right")
leader(ax, (4, 9.5), (46, 34), "łożysko 6×21×7 wciśnięte\nw płaskownik (pasowanie H7)", fs=6.2)
leader(ax, (17, -13), (56, -26), "wspornik 18 mm — trzyma obie\npłaszczyzny i przenosi czop", fs=6.2)
leader(ax, (-24, 8), (-46, -18), "śruba M6, trzpień\nØ6 h9 + nakrętka", fs=6.2, ha="left")
ax.text(-50, -60, "Łożysko pracuje na zewnętrznym pierścieniu; wspornik dociska pierścienie wewnętrzne.\n"
                  "Kasowanie luzu: nakrętka samohamowna + podkładka sprężysta.", fontsize=6.0, color="#444")

# ---------------------------------------------------------------- E. silownik
ax = new_ax(fig, [0.350, 0.545, 0.315, 0.355], (-35, 285), (-55, 55))
ax.set_title("E — SIŁOWNIK ŚRUBOWY (rura + ruchoma śruba, nakrętka obrotowa)", fontsize=9.6, loc="left", pad=4)

# rura
ax.add_patch(Rectangle((8, -10), 100, 20, facecolor="#e3e3e3", edgecolor=INK, lw=0.9, zorder=4))
ax.add_patch(Rectangle((8, -10), 100, 20, facecolor="none", edgecolor=INK, lw=0.9, zorder=4))
# prowadnica wewnatrz
ax.add_patch(Rectangle((8, -4), 100, 8, facecolor="none", edgecolor=GREY, lw=0.4, ls=(0, (2, 2)), zorder=5))
# sruba (wysunieta)
ax.add_patch(Rectangle((98, -4), 100, 8, facecolor=MID, edgecolor=INK, lw=0.6, zorder=6))
for xx in np.arange(102, 196, 5):
    ax.plot([xx, xx + 2.2], [-3.4, 3.4], color=INK, lw=0.35, zorder=7)
# nakretka obrotowa + kolo pasowe
ax.add_patch(Rectangle((88, -10), 20, 20, facecolor="#b9b9b9", edgecolor=INK, lw=0.8, zorder=7))
ax.add_patch(Circle((98, 0), 8.5, facecolor="white", edgecolor=INK, lw=0.6, zorder=8))
ax.add_patch(Circle((98, 0), 3.2, facecolor="white", edgecolor=INK, lw=0.5, zorder=9))
# lozyska 608 po bokach
for yy in (-12.5, 12.5):
    ax.add_patch(Rectangle((90, yy - 2.5), 16, 5, facecolor="#d0d0d0", edgecolor=INK, lw=0.5, zorder=8))
# N20 + pasek
ax.add_patch(Rectangle((76, -34), 26, 10, facecolor="#4a4a4a", edgecolor=INK, lw=0.8, zorder=7))
ax.add_patch(Circle((105, -29), 5, facecolor=MID, edgecolor=INK, lw=0.6, zorder=8))
ax.plot([105, 98], [-24, -8.5], color=INK, lw=0.8, zorder=7)
ax.plot([109, 106.5], [-24, -8.5], color=INK, lw=0.8, zorder=7)
# czopy
ax.add_patch(Circle((8, 0), 7, facecolor="white", edgecolor=INK, lw=0.9, zorder=10))
ax.add_patch(Circle((202, 0), 7, facecolor="white", edgecolor=INK, lw=0.9, zorder=10))
ax.add_patch(Circle((8, 0), 2.4, facecolor="white", edgecolor=INK, lw=0.5, zorder=11))
ax.add_patch(Circle((202, 0), 2.4, facecolor="white", edgecolor=INK, lw=0.5, zorder=11))

# polozenie schowane
ax.plot([106, 106], [-14, 14], color=GREY, lw=0.5, ls=(0, (3, 2)))
dim_h(ax, 106, 202, -48, "skok 98", up=False, fs=6.6, color=BLUE)

leader(ax, (55, 8), (40, 36), "rura 20×20, L≈100", fs=6.2)
leader(ax, (150, 4), (142, 32), "śruba M8×1,25 — ruchoma, nie obraca się", fs=6.2)
leader(ax, (98, -9), (142, -30), "nakrętka obrotowa + 2 łożyska 608ZZ", fs=6.2)
leader(ax, (88, -30), (50, -44), "N20 + pasek", fs=6.2, ha="right")
ax.text(-30, -60, "Długość min. ≈112 mm, max ≈210 mm. Śruba jest samohamowna — platforma stoi bez zasilania.\n"
                  "Wariant prostszy: gotowy siłownik liniowy 12/24 V o skoku ~100 mm, mocowany w tych samych czopach.",
        fontsize=6.1, color="#444", va="top")

# ---------------------------------------------------------------- F. sterowanie
ax = new_ax(fig, [0.690, 0.545, 0.285, 0.355], (-10, 210), (-40, 90))
ax.set_title("F — STEROWANIE (schemat blokowy)", fontsize=9.6, loc="left", pad=4)
ax.axis("off")


def box(ax, x, y, w, h, t, fc="#f7f9fb", ec=BLUE, fs=6.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=4",
                                facecolor=fc, edgecolor=ec, lw=0.8, zorder=3))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=fs, zorder=4)


def arr(ax, p1, p2):
    ax.annotate("", xy=p2, xytext=p1,
                arrowprops=dict(arrowstyle="-|>", lw=0.8, color="#333", shrinkA=2, shrinkB=2, mutation_scale=8))


box(ax, 0, 62, 60, 18, "Zasilacz\n12 V / 2 A")
box(ax, 75, 62, 55, 18, "DRV8871\n(H-most)")
box(ax, 145, 62, 50, 18, "N20")
box(ax, 0, 20, 60, 18, "ESP32 /\nArduino")
box(ax, 75, 20, 55, 18, "2× krańcówka")
box(ax, 145, 20, 50, 18, "2× przycisk")
arr(ax, (60, 71), (75, 71))
arr(ax, (130, 71), (145, 71))
arr(ax, (60, 29), (75, 29))
arr(ax, (75, 32), (60, 32))
arr(ax, (60, 24), (75, 24))
arr(ax, (100, 38), (100, 62))
arr(ax, (30, 62), (30, 38))
ax.text(0, 4, "Krańcówki góra/dół + wyłącznik prądowy.\nBrak enkodera — pozycja z czasu lub z krańcówek.",
        fontsize=6.2, color="#444", va="top")

# ---------------------------------------------------------------- BOM
axb = fig.add_axes([0.030, 0.055, 0.500, 0.430])
axb.axis("off")
axb.set_title("BOM — lista materiałów (przykład)", fontsize=9.6, loc="left", pad=4)
rows = [
    ["Poz.", "Element", "Wymiar / uwaga", "Ilość"],
    ["1", "Płaskownik Al 30×8", "L≈256 (czopy 220), 4 szt./stronę", "8"],
    ["2", "Łożysko 6×21×7", "potwierdzić! najbliższe: 626 = 6×19×6", "16"],
    ["3", "Śruba przegubu M6", "trzpień Ø6 h9, L≈45", "8"],
    ["4", "Nakrętka M6 + podkładka", "samohamowna / klej do gwintów", "8"],
    ["5", "Wspornik czopu", "Al 18 mm między płaszczyznami", "8"],
    ["6", "Baza", "Al 640×460×8 (lub sklejka 12)", "1"],
    ["7", "Platforma", "Al 540×240×6 + pianka antypoślizgowa", "1"],
    ["8", "Rura siłownika 20×20", "Al, L≈100", "1"],
    ["9", "Śruba M8×1,25", "L≈105, kl. 8.8", "1"],
    ["10", "Nakrętka obrotowa POM/brąz", "w 2 łożyskach 608ZZ", "1"],
    ["11", "N20 12 V", "≈100 obr/min, przekładnia metalowa", "1"],
    ["12", "Pasek + 2 koła pasowe", "np. GT2, przełożenie 1:1", "1 kpl"],
    ["13", "Sterownik DRV8871/TB6612", "+ ESP32 / Arduino Nano", "1"],
    ["14", "Krańcówki", "góra / dół", "2"],
    ["15", "Zasilacz 12 V 2 A", "lub akumulator 3S", "1"],
]
tbl = axb.table(cellText=rows[1:], colLabels=rows[0], colWidths=[0.08, 0.33, 0.47, 0.09],
                bbox=[0.0, 0.0, 1.0, 1.0], cellLoc="left")
tbl.auto_set_font_size(False)
tbl.set_fontsize(6.6)
for (r, c), cell in tbl.get_celld().items():
    cell.set_linewidth(0.45)
    cell.set_edgecolor("#888888")
    if r == 0:
        cell.set_text_props(weight="bold")
        cell.set_facecolor("#eaeef3")
    if r % 2 == 0 and r > 0:
        cell.set_facecolor("#fafafa")

# ---------------------------------------------------------------- zalozenia
axn = fig.add_axes([0.545, 0.055, 0.430, 0.430])
axn.set_xlim(0, 1); axn.set_ylim(0, 1); axn.axis("off")
axn.add_patch(FancyBboxPatch((0.005, 0.005), 0.99, 0.99, boxstyle="round,pad=0.005,rounding_size=0.01",
                             facecolor="#fffdf7", edgecolor="#b8860b", lw=0.9))
axn.text(0.03, 0.955, "ZAŁOŻENIA (przykład) — do potwierdzenia", fontsize=8.6, fontweight="bold", color="#7a5b00")
axn.text(0.03, 0.905,
         "• ramię L = 220 mm, baza 640 × 460 mm, platforma 540 × 240 mm\n"
         "• kąt ramion 105°…150°  →  skok 102 mm, wysuw do przodu 134 mm\n"
         "• 8 płaskowników 30×8, 16 łożysk 6×21×7, 8 czopów M6\n"
         "• napęd: śruba M8×1,25 (samohamowna) + N20 ≈100 obr/min\n"
         "• siła w siłowniku ≈43 N, moment ≈0,29 kg·cm → N20 ma zapas\n"
         "• czas pełnego skoku ≈47 s, zasilanie 12 V",
         fontsize=6.9, va="top", color="#222")
axn.text(0.03, 0.645, "DO POTWIERDZENIA / DECYZJE", fontsize=8.2, fontweight="bold", color=ACC)
axn.text(0.03, 0.600,
         "1. Czy platforma ma się wysuwać do przodu (≈134 mm), czy tylko podnosić?\n"
         "2. Gdzie montaż: szuflada, pod blatem, wnętrze szafy? (głębokość ≥ 460 mm)\n"
         "3. Jaki skok jest potrzebny (60 / 100 / 150 mm)?\n"
         "4. Obciążenie: klawiatura + ręce (chwilowo 10–15 kg)?\n"
         "5. Łożysko 6×21×7 — czy to dokładnie ten wymiar? (typowe: 626 = 6×19×6)\n"
         "6. Napęd: własny siłownik z N20 czy gotowy siłownik liniowy?\n"
         "7. Sterowanie: przyciski, pilot, czujnik obecności?",
         fontsize=6.8, va="top", color="#222")
axn.text(0.03, 0.265, "RYZYKA / UWAGI", fontsize=8.2, fontweight="bold", color=ACC)
axn.text(0.03, 0.220,
         "• 16 przegubów = 16 potencjalnych luzów → platforma może się kiwać.\n"
         "   Zalecane kasowanie luzu (nakrętki, tuleje zaciskowe) i kontrola tolerancji.\n"
         "• Przy złożeniu ramiona leżą płasko — uważać na palce i krawędzie (osłony).\n"
         "• Baza 640 × 460 mm jest duża — sprawdzić, czy mieści się w szufladzie.\n"
         "• N20 jest na granicy przy większym obciążeniu — opcja: N20 50 obr/min\n"
         "   (wolniej, ale większy moment) lub gotowy siłownik.",
         fontsize=6.7, va="top", color="#333")

fig.text(0.030, 0.022, "Rys. 2/2 · szuflada / podnoszona klawiatura · koncept C (równoległobok) · szkic koncepcyjny, wymiary przykładowe",
         fontsize=6.8, color="#555")
fig.text(0.970, 0.022, "1:1 (A3)", fontsize=6.8, color="#555", ha="right")

fig.savefig("/home/p/git/other/szuflada/koncept/02_detale.png", dpi=190)
plt.close(fig)
print("ok 02")
