#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
podnosnik_klawiatury — parametryczny model 3D (FreeCAD 1.1)

    freecadcmd buduj.py

Zmien dowolna liczbe w slowniku P i uruchom ponownie — model odtworzy sie
od zera. Wynik:
    podnosnik_klawiatury.FCStd
    eksport/zlozenie.step
    eksport/<czesc>.step i <czesc>.stl
"""

import math
import os
import sys

import FreeCAD as App
import Part

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
sys.path.insert(0, HERE)
from parametry3d import P

DOCNAME = "podnosnik_klawiatury"
OUT = HERE


# =====================================================================
#  NARZEDZIA
# =====================================================================

def V(x, y, z=0.0):
    return App.Vector(x, y, z)


def box(x0, x1, y0, y1, z0, z1):
    return Part.makeBox(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0),
                        V(min(x0, x1), min(y0, y1), min(z0, z1)))


def cyl_y(r, x, z, y0, y1):
    return Part.makeCylinder(r, abs(y1 - y0), V(x, min(y0, y1), z), V(0, 1, 0))


def cyl_z(r, x, y, z0, z1):
    return Part.makeCylinder(r, abs(z1 - z0), V(x, y, min(z0, z1)), V(0, 0, 1))


def cyl_x(r, y, z, x0, x1):
    return Part.makeCylinder(r, abs(x1 - x0), V(min(x0, x1), y, z), V(1, 0, 0))


def sub(shape, tools):
    if not isinstance(tools, (list, tuple)):
        tools = [tools]
    return shape.cut([t for t in tools if t is not None])


def fuse(shape, tools):
    if not isinstance(tools, (list, tuple)):
        tools = [tools]
    return shape.fuse(tools)


def mirror_y(shape):
    return shape.mirror(V(0, 0, 0), V(0, 1, 0))


def look_rot(xdir):
    """Rotacja mapujaca +X na xdir, z lokalnym +Y mozliwie blisko globalnego +Y."""
    x = App.Vector(xdir).normalize()
    up = V(0, 1, 0)
    y = up - x * up.dot(x)
    if y.Length < 1e-6:
        y = V(0, 0, 1)
    y.normalize()
    z = x.cross(y)
    m = App.Matrix(x.x, x.y, x.z, 0,
                   y.x, y.y, y.z, 0,
                   z.x, z.y, z.z, 0,
                   0, 0, 0, 1)
    return App.Placement(m).Rotation


def place(shape, pos, rot=None):
    s = shape.copy()
    m = App.Matrix()
    if rot is not None:
        m = rot.toMatrix()
    m.move(App.Vector(pos))
    s.transformShape(m)
    return s


def bb(shape):
    b = shape.BoundBox
    return (b.XLength, b.YLength, b.ZLength)


# =====================================================================
#  CZESCI
# =====================================================================

def make_bearing():
    d, D, B = P["lozysko"]["d"], P["lozysko"]["D"], P["lozysko"]["B"]
    t = 1.6
    outer = sub(cyl_y(D / 2, 0, 0, 0, B), cyl_y(D / 2 - t, 0, 0, -1, B + 1))
    inner = sub(cyl_y(d / 2 + t, 0, 0, 0, B), cyl_y(d / 2, 0, 0, -1, B + 1))
    balls = []
    rm = (d + D) / 4.0
    br = (D - d) / 4.0 - 0.9
    for i in range(8):
        a = math.radians(i * 45.0)
        balls.append(Part.makeSphere(br, V(rm * math.cos(a), B / 2, rm * math.sin(a))))
    return fuse(outer, balls + [inner])


def make_arm():
    r = P["ramie"]
    L, W, H = r["L"], r["W"], r["H"]
    tf, tw = r["tf"], r["tw"]
    body = box(0, L, -W / 2, W / 2, -H / 2, H / 2)
    body = sub(body, [
        box(-1, L + 1, -W / 2, -tw / 2, -(H / 2 - tf), H / 2 - tf),
        box(-1, L + 1, tw / 2, W / 2, -(H / 2 - tf), H / 2 - tf),
    ])
    arm = fuse(body, [cyl_y(r["boss_r"], 0, 0, -W / 2, W / 2),
                      cyl_y(r["boss_r"], L, 0, -W / 2, W / 2)])
    arm = sub(arm, [cyl_y(r["otwor"] / 2, 0, 0, -W / 2 - 1, W / 2 + 1),
                    cyl_y(r["otwor"] / 2, L, 0, -W / 2 - 1, W / 2 + 1)])
    return arm


def make_frame():
    b = P["baza"]
    y0, y1 = b["sciana"]
    by0, by1 = b["boss"]
    x0, x1 = b["x"]
    z0, z1 = b["dol"], b["gora"]
    fy0, fy1, fz0, fz1 = b["stopka"]

    f = fuse(box(x0, x1, y0, y1, z0, z1), [
        box(x0 + 8, x1 - 8, fy0, fy1, fz0, fz1),
        cyl_y(17, b["A"][0], b["A"][1], by0, by1),
        cyl_y(17, b["B"][0], b["B"][1], by0, by1),
    ])
    Dp = P["lozysko"]["D"] + P["lozysko"]["luz"]
    hp = P["lozysko"]["B"] + P["lozysko"]["zapas"]
    cuts = []
    for px, pz in (b["A"], b["B"]):
        cuts += [cyl_y(Dp / 2, px, pz, by0, by0 + hp),
                 cyl_y(17 / 2, px, pz, by0 + hp - 0.01, y1 + 0.5)]
    f = sub(f, cuts)
    for sx in (x0 + 18, (x0 + x1) / 2, x1 - 18):
        f = sub(f, cyl_z(b["sruba_stol"] / 2, sx, (fy0 + fy1) / 2 - 10,
                         fz0 - 1, fz1 + 1))
    return f


def make_bracket():
    p = P["platforma"]
    wy0, wy1 = p["sciana"]
    by0, by1 = p["boss"]
    x0, x1 = p["x"]
    z0, z1 = p["dol"], p["gora"]

    b = fuse(box(x0, x1, wy0, wy1, z0, z1), [
        box(x0, x1, p["pion"][0], wy1, z0, p["reling"]),
        box(x0, x1, p["pion"][0], p["pion"][1], z0, 0),
        cyl_y(17, 0, 0, by0, by1),
        cyl_y(17, p["dx"], 0, by0, by1),
    ])
    Dp = P["lozysko"]["D"] + P["lozysko"]["luz"]
    hp = P["lozysko"]["B"] + P["lozysko"]["zapas"]
    cuts = []
    for px in (0.0, p["dx"]):
        cuts += [cyl_y(Dp / 2, px, 0, by1 - hp, by1),
                 cyl_y(17 / 2, px, 0, p["pion"][1] - 0.5, by1 - hp + 0.01)]
    b = sub(b, cuts)
    for sx in (20, 60, 100, 140):
        b = sub(b, cyl_z(2.1, sx, (p["pion"][0] + p["pion"][1]) / 2, -12, 1))
    return b


def make_deck_segment(width, ycenter):
    p = P["platforma"]
    x0, x1 = 0.0, p["blat_x"]
    y0, y1 = ycenter - width / 2, ycenter + width / 2
    t = p["blat_t"]
    seg = box(x0, x1, y0, y1, 0, t)
    rt, rh = p["zebro"]
    for f in (-1 / 3, 1 / 3):
        yy = ycenter + f * width
        seg = fuse(seg, box(x0 + 6, x1 - 6, yy - rt / 2, yy + rt / 2, -rh, 0))
    for sx in (20, 60, 100, 140):
        for sy in (-192.5, 192.5):
            if y0 + 4 < sy < y1 - 4:
                seg = sub(seg, cyl_z(2.1, sx, sy, -1, t + 1))
    return seg


def make_splice():
    return box(40, 140, -15, 15, -4, 0)


def make_lever():
    ax, ay = P["blokada"]["dzwignia"]
    y0, y1 = 17.0, 25.0

    lev = fuse(box(ax - 20, ax + 30, y0, y1, -16, 16),
               box(ax - 15, ax + 15, y0, y1, -ay, -16))
    for sx in (ax - 10, ax + 20):
        for sz in (-13.0, 13.0):
            lev = sub(lev, cyl_y(2.25, sx, sz, y0 - 1, y1 + 1))

    tri = Part.makePolygon([V(ax - 9, y0 - 2, -24), V(ax + 9, y0 - 2, -24),
                            V(ax, y0 - 2, -(ay - 14)), V(ax - 9, y0 - 2, -24)])
    lev = sub(lev, Part.Face(tri).extrude(V(0, (y1 - y0) + 4, 0)))

    lev = fuse(lev, cyl_y(14, ax, -ay, y0, y1))
    lev = sub(lev, cyl_y(6.2, ax, -ay, y0 - 2, y1 + 2))
    return lev


def make_rod(length):
    w, t = 10.0, 10.0
    rod = box(0, length, -w / 2, w / 2, -t / 2, t / 2)
    rod = sub(rod, box(8, length - 8, -1.0, 1.0, -t, t))
    rod = fuse(rod, [cyl_z(12, 0, 0, -t / 2, t / 2),
                     cyl_z(6.5, length, 0, -t / 2, t / 2)])
    return rod


def make_bar():
    b = P["blokada"]
    z0, z1 = b["z"]
    y0, y1 = b["y"]
    L = b["dlugosc"]
    ym = (y0 + y1) / 2

    bar = box(0, L, y0, y1, z0, z1)
    # widelec na korbowod z tylu
    bar = fuse(bar, [box(-12, 0, y0, ym - 7, z0, z1),
                     box(-12, 0, ym + 7, y1, z0, z1)])
    # otwor sworznia korbowodu
    bar = sub(bar, cyl_y(6.15, -6, b["z_zaczep"], y0 - 1, y1 + 1))

    x0 = (L - (b["otworow"] - 1) * b["podzialka"]) / 2
    for i in range(b["otworow"]):
        bar = sub(bar, cyl_y(b["otwor"] / 2 + 0.1, x0 + i * b["podzialka"],
                             (z0 + z1) / 2, y0 - 1, y1 + 1))
    return bar


def make_guide(x0, length, pin_x):
    b = P["blokada"]
    z0, z1 = b["z"]
    y0, y1 = b["y"]
    gz0 = z0 - 9
    x1 = x0 + length

    # sciany boczne (poza szerokoscia listwy)
    g = box(x0, x1, y0 - 7, y0 - 0.3, gz0, z1 + 6)
    g = fuse(g, box(x0, x1, y1 + 0.3, y1 + 7, gz0, z1 + 6))
    # dno tylko pod krawedziami listwy - srodek otwarty na korbowod
    g = fuse(g, box(x0, x1, y0 - 7, y0 + 3, gz0, z0))
    g = fuse(g, box(x0, x1, y1 - 3, y1 + 7, gz0, z0))
    # mostek bolca (tylko w tej polowce, w ktorej jest bolec)
    if x0 - 1 <= pin_x <= x1 + 1:
        g = fuse(g, box(pin_x - 18, pin_x + 18, y1 + 1, y1 + 12, z0 - 6, z1 + 6))
        g = sub(g, cyl_y(3.1, pin_x, (z0 + z1) / 2, y1 - 1, y1 + 13))
    # wieszak do stolu
    hx = x0 + length / 2
    g = fuse(g, box(hx - 13, hx + 13, y1 + 7, y1 + 13, z1 + 6, 0))
    g = sub(g, cyl_z(2.2, hx, y1 + 10, -2, 6))
    return g


def make_pin(pin_x):
    z = (P["blokada"]["z"][0] + P["blokada"]["z"][1]) / 2
    y1 = P["blokada"]["y"][1]
    return fuse(cyl_y(3.0, pin_x, z, y1 - 26, y1 + 25),
                cyl_y(8.0, pin_x, z, y1 + 25, y1 + 32))


def make_spring(pin_x):
    z = (P["blokada"]["z"][0] + P["blokada"]["z"][1]) / 2
    y1 = P["blokada"]["y"][1]
    return sub(cyl_y(5.2, pin_x, z, y1 + 13.0, y1 + 24.0),
               cyl_y(4.0, pin_x, z, y1 + 12.0, y1 + 25.0))


def make_bolt(length, head_d=19.0, head_h=5.0, shaft_d=12.0):
    return fuse(cyl_y(shaft_d / 2, 0, 0, 0, length),
                cyl_y(head_d / 2, 0, 0, -head_h, 0))


# =====================================================================
#  BUDOWA
# =====================================================================

def main():
    for d in list(App.listDocuments()):
        if d == DOCNAME:
            App.closeDocument(d)
    doc = App.newDocument(DOCNAME)
    doc.Label = "Podnosnik klawiatury"

    phi = math.radians(P["baza"]["kat_montaz"])
    A = V(P["baza"]["A"][0], 0, P["baza"]["A"][1])
    Bp = V(P["baza"]["B"][0], 0, P["baza"]["B"][1])
    u = V(math.cos(phi), 0, -math.sin(phi))
    Larm = P["ramie"]["L"]
    C = A + u * Larm
    D = Bp + u * Larm
    rot = App.Rotation(V(0, 1, 0), math.degrees(phi))

    root = doc.addObject("App::DocumentObjectGroup", "ZLOZENIE")
    groups = {}
    for key, label in (("RAMA", "RAMA"), ("RAMIONA", "RAMIONA"),
                       ("PLATFORMA", "PLATFORMA"), ("BLOKADA", "BLOKADA"),
                       ("LOZYSKA", "LOZYSKA"), ("SRUBY", "SRUBY")):
        g = doc.addObject("App::DocumentObjectGroup", key)
        g.Label = label
        root.addObject(g)
        groups[key] = g

    items = []

    def add(name, shape, color, group, printable=True, pos=None, rotation=None):
        local = bb(shape)
        if pos is not None or rotation is not None:
            shape = place(shape, pos or (0, 0, 0), rotation)
        o = doc.addObject("Part::Feature", name)
        o.Shape = shape
        if o.ViewObject is not None:
            o.ViewObject.ShapeColor = color
        groups[group].addObject(o)
        items.append((name, o, printable, local))
        return o

    # ---------- geometria blokady ----------
    ax, ay = P["blokada"]["dzwignia"]
    pl_arm = App.Placement(
        App.Vector(A.x, P["baza"]["rozstaw_ramion"] / 2, A.z), rot)
    Ev = pl_arm.multVec(App.Vector(ax, 0, -ay))
    E = App.Vector(Ev.x, 250.0, Ev.z)

    ybar = (P["blokada"]["y"][0] + P["blokada"]["y"][1]) / 2
    zbar = P["blokada"]["z_zaczep"]
    Lr = P["blokada"]["korbowod"]
    rem = Lr ** 2 - (zbar - E.z) ** 2 - (ybar - E.y) ** 2
    Rx = E.x - math.sqrt(max(rem, 1.0))
    R = App.Vector(Rx, ybar, zbar)
    pin_x = Rx + 6.0 + P["blokada"]["otwor_bolca"]

    # ---------- rama ----------
    frame = make_frame()
    for side, sgn in (("P", 1), ("L", -1)):
        add(f"Rama_{side}", frame if sgn > 0 else mirror_y(frame),
            (0.55, 0.60, 0.66, 1.0), "RAMA")

    # ---------- ramiona ----------
    arm = make_arm()
    for side, sgn in (("P", 1), ("L", -1)):
        for tag, base in (("A", A), ("B", Bp)):
            add(f"Ramie_{tag}_{side}", arm, (0.75, 0.62, 0.38, 1.0), "RAMIONA",
                pos=(base.x, sgn * P["baza"]["rozstaw_ramion"] / 2, base.z),
                rotation=rot)

    # ---------- platforma ----------
    ycur = -P["platforma"]["blat_y"] / 2
    for i, w in enumerate(P["platforma"]["segmenty"]):
        yc = ycur + w / 2
        add(f"Blat_{i+1}", make_deck_segment(w, yc),
            (0.86, 0.80, 0.66, 1.0), "PLATFORMA", pos=(C.x, 0, C.z))
        ycur += w

    for side, sgn in (("P", 1), ("L", -1)):
        add(f"Wspornik_{side}", make_bracket() if sgn > 0 else mirror_y(make_bracket()),
            (0.62, 0.70, 0.78, 1.0), "PLATFORMA", pos=(C.x, 0, C.z))

    for i, yy in enumerate((-67.0, 67.0)):
        add(f"Lacznik_{i+1}", make_splice(), (0.70, 0.70, 0.72, 1.0),
            "PLATFORMA", pos=(C.x, yy, C.z))

    # ---------- blokada ----------
    add("Dzwignia_V", make_lever(), (0.85, 0.45, 0.30, 1.0), "BLOKADA",
        pos=(A.x, P["baza"]["rozstaw_ramion"] / 2, A.z), rotation=rot)

    d = R - E
    rod = make_rod(Lr)
    rod = place(rod, E, look_rot(d))
    rod = sub(rod, [cyl_y((P["lozysko"]["D"] + P["lozysko"]["luz"]) / 2,
                          E.x, E.z, E.y - 12, E.y + 12),
                    cyl_y(6.2, E.x, E.z, E.y - 14, E.y + 14),
                    cyl_y(3.1, R.x, R.z, R.y - 14, R.y + 14)])
    add("Korbowod_V", rod, (0.85, 0.45, 0.30, 1.0), "BLOKADA")

    add("Listwa", make_bar(), (0.72, 0.72, 0.72, 1.0), "BLOKADA", pos=(Rx + 6.0, 0, 0))

    gx0 = P["blokada"]["prowadnica_x0"]
    half = P["blokada"]["prowadnica_dl"] / 2
    for tag, off in (("A", 0.0), ("B", half)):
        add(f"Prowadnica_{tag}", make_guide(gx0 + off, half, pin_x),
            (0.62, 0.70, 0.78, 1.0), "BLOKADA")

    add("Bolec", make_pin(pin_x), (0.80, 0.20, 0.20, 1.0), "BLOKADA")
    add("Sprezyna", make_spring(pin_x), (0.75, 0.75, 0.80, 1.0), "BLOKADA")

    # ---------- lozyska ----------
    bearing = make_bearing()
    positions = []
    for sgn in (1, -1):
        for px, pz in (P["baza"]["A"], P["baza"]["B"]):
            positions.append((px, sgn * (P["baza"]["boss"][0] + 2.5), pz))
    for sgn in (1, -1):
        for px in (0.0, P["platforma"]["dx"]):
            positions.append((C.x + px, sgn * (P["platforma"]["boss"][1] - 2.5), C.z))
    positions += [(E.x, E.y, E.z)]
    for i, (px, py, pz) in enumerate(positions, 1):
        add(f"Lozysko_{i:02d}", bearing, (0.85, 0.85, 0.88, 1.0), "LOZYSKA",
            printable=False, pos=(px, py, pz))

    # ---------- osie ----------
    bolt = make_bolt(70.0)
    for side, sgn in (("P", 1), ("L", -1)):
        for tag, (px, pz) in (("A", P["baza"]["A"]), ("B", P["baza"]["B"])):
            sh = bolt if sgn > 0 else mirror_y(bolt)
            add(f"Os_{tag}_{side}", place(sh, (px, sgn * 182.0, pz)),
                (0.55, 0.55, 0.58, 1.0), "SRUBY", printable=False)

    bolt2 = mirror_y(make_bolt(70.0))
    for side, sgn in (("P", 1), ("L", -1)):
        for tag, px in (("A", 0.0), ("B", P["platforma"]["dx"])):
            sh = bolt2 if sgn > 0 else mirror_y(bolt2)
            add(f"OsP_{tag}_{side}", place(sh, (C.x + px, sgn * 259.0, C.z)),
                (0.55, 0.55, 0.58, 1.0), "SRUBY", printable=False)

    shE = make_bolt(40.0, head_d=18.0)
    add("OsK_E", place(shE, (E.x, E.y + 20.0, E.z)),
        (0.55, 0.55, 0.58, 1.0), "SRUBY", printable=False)
    shR = make_bolt(30.0, head_d=11.0, head_h=4.0, shaft_d=6.0)
    add("OsK_R", place(shR, (R.x, R.y + 10.0, R.z)),
        (0.55, 0.55, 0.58, 1.0), "SRUBY", printable=False)

    # ---------- arkusz parametrow ----------
    sh = doc.addObject("Spreadsheet::Sheet", "Parametry")
    rows = [
        ("Lozysko", "6801-2RS 12x21x5"),
        ("d", P["lozysko"]["d"]), ("D", P["lozysko"]["D"]),
        ("B", P["lozysko"]["B"]),
        ("Ramie L", P["ramie"]["L"]), ("Ramie W", P["ramie"]["W"]),
        ("Ramie H", P["ramie"]["H"]),
        ("Kat min", P["baza"]["kat_min"]), ("Kat max", P["baza"]["kat_max"]),
        ("Blat Y", P["platforma"]["blat_y"]),
        ("Blat X", P["platforma"]["blat_x"]),
        ("Listwa otwor", P["blokada"]["otwor"]),
        ("Listwa podzialka", P["blokada"]["podzialka"]),
        ("Listwa otworow", P["blokada"]["otworow"]),
    ]
    sh.set("A1", "Parametr")
    sh.set("B1", "Wartosc")
    for i, (k, v) in enumerate(rows, 2):
        sh.set(f"A{i}", k)
        sh.set(f"B{i}", v if isinstance(v, str) else str(v))

    doc.recompute()

    print("=" * 74)
    bad = 0
    for name, obj, printable, dim in items:
        if printable:
            over = max(dim) > 180.01
            bad += 1 if over else 0
            print(f"{name:22s} {dim[0]:7.1f} x {dim[1]:7.1f} x {dim[2]:7.1f}"
                  f"   {'>>> PONAD 180' if over else 'ok'}")
        else:
            print(f"{name:22s} {dim[0]:7.1f} x {dim[1]:7.1f} x {dim[2]:7.1f}   (kupne)")
    print("=" * 74)
    print("czesc poza 180:", bad)
    print(f"platforma C=({C.x:.1f},{C.z:.1f})  listwa R=({R.x:.1f},{R.z:.1f})"
          f"  bolec x={pin_x:.1f}")

    path = os.path.join(OUT, DOCNAME + ".FCStd")
    doc.saveAs(path)
    print("zapisano:", path)

    ex = os.path.join(OUT, "eksport")
    os.makedirs(ex, exist_ok=True)
    Part.export([it[1] for it in items], os.path.join(ex, "zlozenie.step"))
    for name, obj, printable, dim in items:
        if not printable:
            continue
        Part.export([obj], os.path.join(ex, name + ".step"))
        obj.Shape.exportStl(os.path.join(ex, name + ".stl"), 0.35)
    print("eksport:", ex)


if __name__ == "__main__":
    main()
