import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

sys.path.insert(0, "/home/p/git/other/szuflada/3d")
from parametry3d import P

p = P["platforma"]
x0, x1 = p["x"]
y0, y1 = p["sciana_y"]
pz0, pz1 = p["plyta_z"]
ly = p["listwa_y"]
ox0, ox1 = p["otwor_x"]
R = p["sruby"] / 2
cx = (x0 + x1) / 2

fig, ax = plt.subplots(figsize=(9.5, 7.2), dpi=130)
ax.set_aspect("equal")

# plyta
ax.add_patch(Rectangle((x0, -y1), x1 - x0, 2 * y1, facecolor="#f1e3bd",
                       edgecolor="#222", lw=1.4, zorder=2))
# otwor
ax.add_patch(Rectangle((ox0, -ly), ox1 - ox0, 2 * ly, facecolor="white",
                       edgecolor="#222", lw=1.4, zorder=3))
# sciany
for s in (-1, 1):
    ax.add_patch(Rectangle((x0, s * y0 if s > 0 else -y1), x1 - x0,
                           y1 - y0, facecolor="#8fa3b5", edgecolor="#222",
                           lw=0.8, alpha=0.55, zorder=4))
# czopy - leza w scianach (pod listwami), wiec tylko znaczniki osi
for px in (0, p["dx"]):
    for sy in (-1, 1):
        ax.plot([px], [sy * 78.0], marker="+", color="#8c4a2f", ms=7, zorder=9)
# sruby
for sx in (cx - R, cx + R):
    for sy in (-R, R):
        ax.add_patch(Circle((sx, sy), 5.5, facecolor="white", edgecolor="#111",
                            lw=1.3, zorder=8))
        ax.add_patch(Circle((sx, sy), 2.75, facecolor="#111", zorder=9))

# wymiary
ax.annotate("", xy=(cx - R, -88), xytext=(cx + R, -88),
            arrowprops=dict(arrowstyle="<|-|>", color="#111", lw=1.1,
                            shrinkA=0, shrinkB=0, mutation_scale=10))
ax.text(cx, -85, "140", ha="center", va="bottom", fontsize=12)
ax.annotate("", xy=(cx - R, -R), xytext=(cx - R, R),
            arrowprops=dict(arrowstyle="<|-|>", color="#111", lw=1.1,
                            shrinkA=0, shrinkB=0, mutation_scale=10))
ax.text(cx - R + 4, 0, "140", ha="left", va="center", fontsize=12, rotation=90)
ax.annotate("", xy=(x0, 92), xytext=(x1, 92),
            arrowprops=dict(arrowstyle="<|-|>", color="#111", lw=1.0,
                            shrinkA=0, shrinkB=0, mutation_scale=9))
ax.text(cx, 94, "175", ha="center", va="bottom", fontsize=11)
ax.annotate("", xy=(-14, -y1), xytext=(-14, y1),
            arrowprops=dict(arrowstyle="<|-|>", color="#111", lw=1.0,
                            shrinkA=0, shrinkB=0, mutation_scale=9))
ax.text(-17, 0, "158,8", ha="center", va="center", fontsize=11, rotation=90)

ax.text(cx, -74.0, "listwa 17,4", ha="center", va="center", fontsize=9.5, color="#333")
ax.text(70, 0, "otwór na ramię\n(-8 … 155  ×  ±62)", ha="center", va="center",
        fontsize=10.5, color="#555")
ax.text(0, -92, "oś czopa", fontsize=9, color="#8c4a2f", ha="center")
ax.text(135, -92, "oś czopa", fontsize=9, color="#8c4a2f", ha="center")
ax.set_xlim(-24, 182)
ax.set_ylim(-102, 104)
ax.axis("off")
fig.text(0.5, 0.965, "Wspornik (dolna brama) — widok z góry: płyta, otwór na ramię, 4 × M5",
         ha="center", fontsize=13, weight="bold")
fig.text(0.5, 0.935, "płyta 11,3 mm, listwy 62…79,4 · blat przykręcany od spodu",
         ha="center", fontsize=9.5, color="#555")
fig.savefig("/home/p/git/other/szuflada/3d/platforma_wymiary.png", facecolor="white")
print("ok")
