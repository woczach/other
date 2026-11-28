#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
podnosnik_klawiatury — wersja CENTRALNA (jeden profil X na ogniwo)

    freecadcmd buduj.py

Bez blatu: wspornik ma 4 otwory Ø5,5 pod deske uzytkownika.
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


# ---------------------------------------------------------------------
#  narzedzia
# ---------------------------------------------------------------------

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


def place(shape, pos, rot=None):
    s = shape.copy()
    m = App.Matrix()
    if rot is not None:
        m = rot.toMatrix()
    m.move(App.Vector(pos))
    s.transformShape(m)
    return s


def look_rot(xdir):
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


def bb(shape):
    b = shape.BoundBox
    return (b.XLength, b.YLength, b.ZLength)


# ---------------------------------------------------------------------
#  czesci
# ---------------------------------------------------------------------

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
    """Ramie: pelny profil zaokraglony 120x56 (R14) + tuleja Ø34 na koncach."""
    r = P["ramie"]
    L, W, H, rc = r["L"], r["w"], r["h"], r["rc"]
    hy0, hy1 = r["hub_y"]

    a = box(0, L, -(W / 2 - rc), W / 2 - rc, -H / 2, H / 2)
    b = box(0, L, -W / 2, W / 2, -(H / 2 - rc), H / 2 - rc)
    corners = []
    for y in (-(W / 2 - rc), W / 2 - rc):
        for z in (-(H / 2 - rc), H / 2 - rc):
            corners.append(cyl_x(rc, y, z, 0, L))
    arm = fuse(a, [b] + corners)

    for x in (0.0, L):
        arm = fuse(arm, cyl_y(r["hub_d"] / 2, x, 0, hy0, hy1))

    # 3 otwory odchudzajace przez Z (widoczne z gory/dolu), stadium 26 x 60
    w2, ry = 26.0 / 2, 60.0 / 2
    for x0 in (22.0, 61.0, 100.0):
        hole = box(x0 - w2, x0 + w2, -(ry - w2), ry - w2, -29, 29)
        hole = fuse(hole, [cyl_z(w2, x0, -(ry - w2), -29, 29),
                           cyl_z(w2, x0, ry - w2, -29, 29)])
        arm = sub(arm, hole)

    Dp = P["lozysko"]["D"] + P["lozysko"]["luz"]
    hp = P["lozysko"]["B"] + P["lozysko"]["zapas"]
    for x in (0.0, L):
        arm = sub(arm, [
            cyl_y(Dp / 2, x, 0, hy0, hy0 + hp),
            cyl_y(Dp / 2, x, 0, hy1 - hp, hy1),
            cyl_y(r["otwor"] / 2, x, 0, hy0 - 1, hy1 + 1),
        ])
    return arm


def make_frame():
    """Rama: dwie sciany boczne z otworami na sworznie + stopka do stolu."""
    b = P["baza"]
    x0, x1 = b["x"]
    y0, y1 = b["y"]
    z0, z1 = b["z"]
    fz0, fz1 = b["stopka"]
    yl0, yl1 = y0, y0 + 8.0
    yr0, yr1 = y1 - 8.0, y1

    f = fuse(box(x0, x1, yl0, yl1, z0, z1), [
        box(x0, x1, yr0, yr1, z0, z1),
        box(x0 + 5, x1 - 5, y0, y1, fz0, fz1),
    ])
    f = sub(f, [box(x0 + 22, x1 - 12, yl0 - 1, yl1 + 1, -58, -18),
                box(x0 + 22, x1 - 12, yr0 - 1, yr1 + 1, -58, -18)])
    for px, pz in (b["A"], b["B"]):
        f = sub(f, [cyl_y(6.25, px, pz, yl0 - 1, yl1 + 1),
                    cyl_y(6.25, px, pz, yr0 - 1, yr1 + 1)])
    for sx in (x0 + 20, (x0 + x1) / 2, x1 - 20):
        for sy in (y0 + 20, y1 - 20):
            f = sub(f, cyl_z(b["sruba_stol"] / 2, sx, sy, fz0 - 1, fz1 + 1))
    return f


def make_bracket():
    """Wspornik platformy: dwie sciany + plyta z 4 otworami pod deske."""
    p = P["platforma"]
    x0, x1 = p["x"]
    z0, z1 = p["z"]
    yl0, yl1 = -88.0, -80.0
    yr0, yr1 = 80.0, 88.0
    pz0, pz1 = p["plyta_z"]

    b = fuse(box(x0, x1, yl0, yl1, z0, z1), [
        box(x0, x1, yr0, yr1, z0, z1),
    ])
    b = sub(b, [box(x0 + 35, 95, yl0 - 1, yl1 + 1, -22, 42),
                box(x0 + 35, 95, yr0 - 1, yr1 + 1, -22, 42),
                box(145, 172, yl0 - 1, yl1 + 1, -22, 42),
                box(145, 172, yr0 - 1, yr1 + 1, -22, 42)])
    for px in (0.0, p["dx"]):
        b = sub(b, [cyl_y(6.25, px, 0, yl0 - 1, yl1 + 1),
                    cyl_y(6.25, px, 0, yr0 - 1, yr1 + 1)])
    # otwory na sruby mocujace plyte deski (wzdluz X, na koncu)
    for sy in (-84.0, 84.0):
        b = sub(b, cyl_x(3.25, sy, 67.0, x1 - 12, x1 + 2))
    return b


def make_board_plate():
    """Osobna plyta z 4 otworami pod deske uzytkownika."""
    p = P["platforma"]
    x0, x1 = p["plyta_x"]
    pz0, pz1 = p["plyta_z"]
    b = box(x0, x1, -88.0, 88.0, pz0, pz1)
    for sx in p["sruby_x"]:
        for sy in p["sruby_y"]:
            b = sub(b, cyl_z(p["sruba_deska"] / 2, sx, sy, pz0 - 1, pz1 + 1))
    for sy in (-84.0, 84.0):
        b = sub(b, cyl_x(3.25, sy, 67.0, x0 - 2, x0 + 12))
    return b


def make_lever():
    """Dzwignia V: zacisk na tulei ramienia (y 61..77) + ramie w dol."""
    r = P["blokada"]["dzwignia"]
    y0, y1 = 61.0, 77.0

    lev = fuse(cyl_y(36, 0, 0, y0, y1), box(-15, 15, y0, y1, -r, -28))
    lev = sub(lev, cyl_y(28, 0, 0, y0 - 1, y1 + 1))
    # szczelina zacisku + sruba M5
    lev = sub(lev, [box(-1.6, 1.6, y0 - 1, y1 + 1, 28, 36),
                    cyl_x(2.6, 69.0, 32.5, -18, 18)])
    # trojkatny "V" w ramieniu (mniejszy - wiecej materialu)
    tri = Part.makePolygon([V(-9, y0 - 2, -38), V(9, y0 - 2, -38),
                            V(0, y0 - 2, -(r - 14)), V(-9, y0 - 2, -38)])
    lev = sub(lev, Part.Face(tri).extrude(V(0, 18, 0)))
    # oko na korbowod
    lev = fuse(lev, cyl_y(17, 0, -r, y0, y1))
    lev = sub(lev, [cyl_y((P["lozysko"]["D"] + P["lozysko"]["luz"]) / 2, 0, -r,
                          y0 - 1, y1 + 1),
                    cyl_y(6.2, 0, -r, y0 - 2, y1 + 2)])
    return lev


def make_rod(length):
    w, t = 20.0, 10.0
    rod = box(0, length, -w / 2, w / 2, -t / 2, t / 2)
    rod = fuse(rod, [cyl_z(14, 0, 0, -t / 2, t / 2),
                     cyl_z(9, length, 0, -t / 2, t / 2)])
    return rod


def make_bar():
    b = P["blokada"]
    z0, z1 = b["z"]
    y0, y1 = b["y"]
    L = b["dlugosc"]
    ym = (y0 + y1) / 2

    bar = box(0, L, y0, y1, z0, z1)
    bar = fuse(bar, [box(-12, 0, y0, ym - 7, z0, z1),
                     box(-12, 0, ym + 7, y1, z0, z1)])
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
    gz0 = z0 - 12
    x1 = x0 + length

    # sciany 10 mm, dno 12 mm
    g = box(x0, x1, y0 - 10, y0 - 0.3, gz0, z1 + 6)
    g = fuse(g, box(x0, x1, y1 + 0.3, y1 + 10, gz0, z1 + 6))
    g = fuse(g, box(x0, x1, y0 - 10, y0 + 3, gz0, z0))
    g = fuse(g, box(x0, x1, y1 - 3, y1 + 10, gz0, z0))
    # mostek bolca 44 x 14
    if x0 + 0.5 <= pin_x <= x1 - 0.5:
        g = fuse(g, box(pin_x - 22, pin_x + 22, y1 + 2, y1 + 16, z0 - 8, z1 + 6))
        g = sub(g, cyl_y(3.1, pin_x, (z0 + z1) / 2, y1 - 1, y1 + 17))
    # wieszak trapezowy (26 mm u dolu, 60 mm u gory), 12 mm gruby
    hx = x0 + length / 2
    poly = Part.makePolygon([V(hx - 13, y1 + 10, gz1_ := z1 + 6),
                             V(hx + 13, y1 + 10, gz1_),
                             V(hx + 30, y1 + 10, 0),
                             V(hx - 30, y1 + 10, 0),
                             V(hx - 13, y1 + 10, gz1_)])
    g = fuse(g, Part.Face(poly).extrude(V(0, 12, 0)))
    for sx in (hx - 18, hx + 18):
        g = sub(g, cyl_z(2.2, sx, y1 + 16, -2, 6))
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


# ---------------------------------------------------------------------
#  budowa
# ---------------------------------------------------------------------

def main():
    for d in list(App.listDocuments()):
        if d == DOCNAME:
            App.closeDocument(d)
    doc = App.newDocument(DOCNAME)
    doc.Label = "Podnosnik klawiatury - centralny X"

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
    a_lev = P["blokada"]["dzwignia"]
    ylev = 82.0
    pl = App.Placement(A, rot)
    ev = pl.multVec(V(0, 0, -a_lev))
    E = V(ev.x, ylev, ev.z)

    ybar = (P["blokada"]["y"][0] + P["blokada"]["y"][1]) / 2
    zbar = P["blokada"]["z_zaczep"]
    Lr = P["blokada"]["korbowod"]
    rem = Lr ** 2 - (zbar - E.z) ** 2 - (ybar - E.y) ** 2
    Rx = E.x - math.sqrt(max(rem, 1.0))
    R = V(Rx, ybar, zbar)
    pin_x = Rx + 6.0 + P["blokada"]["otwor_bolca"]

    # ---------- rama ----------
    add("Rama", make_frame(), (0.55, 0.60, 0.66, 1.0), "RAMA")

    # ---------- ramiona ----------
    arm = make_arm()
    for tag, base in (("A", A), ("B", Bp)):
        add(f"Ramie_{tag}", arm, (0.75, 0.62, 0.38, 1.0), "RAMIONA",
            pos=(base.x, 0, base.z), rotation=rot)

    # ---------- platforma ----------
    add("Wspornik", make_bracket(), (0.62, 0.70, 0.78, 1.0), "PLATFORMA",
        pos=(C.x, 0, C.z))
    add("Plyta_deski", make_board_plate(), (0.70, 0.78, 0.85, 1.0),
        "PLATFORMA", pos=(C.x, 0, C.z))

    # ---------- blokada ----------
    add("Dzwignia_V", make_lever(), (0.85, 0.45, 0.30, 1.0), "BLOKADA",
        pos=(A.x, 0, A.z), rotation=rot)

    d = R - E
    rod = place(make_rod(Lr), E, look_rot(d))
    rod = sub(rod, [cyl_y((P["lozysko"]["D"] + P["lozysko"]["luz"]) / 2,
                          E.x, E.z, E.y - 12, E.y + 12),
                    cyl_y(6.2, E.x, E.z, E.y - 14, E.y + 14),
                    cyl_y(3.1, R.x, R.z, R.y - 14, R.y + 14)])
    add("Korbowod_V", rod, (0.85, 0.45, 0.30, 1.0), "BLOKADA")

    add("Listwa", make_bar(), (0.72, 0.72, 0.72, 1.0), "BLOKADA",
        pos=(Rx + 6.0, 0, 0))

    gx0 = P["blokada"]["prowadnica_x0"]
    gs = P["blokada"]["prowadnica_split"]
    add("Prowadnica_A", make_guide(gx0, gs - gx0, pin_x),
        (0.62, 0.70, 0.78, 1.0), "BLOKADA")
    add("Prowadnica_B", make_guide(gs, gx0 + P["blokada"]["prowadnica_dl"] - gs, pin_x),
        (0.62, 0.70, 0.78, 1.0), "BLOKADA")

    add("Bolec", make_pin(pin_x), (0.80, 0.20, 0.20, 1.0), "BLOKADA")
    add("Sprezyna", make_spring(pin_x), (0.75, 0.75, 0.80, 1.0), "BLOKADA")

    # ---------- lozyska (2 na kazdy czop, w ramieniu) ----------
    bearing = make_bearing()
    yb = (P["ramie"]["hub_y"][0] + P["lozysko"]["B"] / 2 + P["lozysko"]["zapas"] / 2,
          P["ramie"]["hub_y"][1] - P["lozysko"]["B"] / 2 - P["lozysko"]["zapas"] / 2)
    joints = [(A, A), (A, C), (Bp, Bp), (Bp, D)]
    pos_list = []
    for _, pt in joints:
        for yy in yb:
            pos_list.append((pt.x, yy, pt.z))
    pos_list.append((E.x, E.y, E.z))
    for i, (px, py, pz) in enumerate(pos_list, 1):
        add(f"Lozysko_{i:02d}", bearing, (0.85, 0.85, 0.88, 1.0), "LOZYSKA",
            printable=False, pos=(px, py, pz))

    # ---------- sworznie Ø12 ----------
    for tag, pt in (("A", A), ("C", C), ("B", Bp), ("D", D)):
        sh = make_bolt(176.0, head_h=5.0)
        sh = place(sh, (pt.x, -88.0, pt.z))
        add(f"Sworzen_{tag}", sh, (0.55, 0.55, 0.58, 1.0), "SRUBY",
            printable=False)

    sh = make_bolt(30.0, head_d=18.0)
    add("OsK_E", place(sh, (E.x, 59.0, E.z)),
        (0.55, 0.55, 0.58, 1.0), "SRUBY", printable=False)
    sh = make_bolt(26.0, head_d=11.0, head_h=4.0, shaft_d=6.0)
    add("OsK_R", place(sh, (R.x, 95.0, R.z)),
        (0.55, 0.55, 0.58, 1.0), "SRUBY", printable=False)

    # ---------- arkusz ----------
    sh = doc.addObject("Spreadsheet::Sheet", "Parametry")
    rows = [("Lozysko", "6801-2RS 12x21x5"),
            ("d", P["lozysko"]["d"]), ("D", P["lozysko"]["D"]),
            ("B", P["lozysko"]["B"]),
            ("Ramie L", P["ramie"]["L"]),
            ("Ramie szer.", P["ramie"]["w"]),
            ("Ramie wys.", P["ramie"]["h"]),
            ("Kat min", P["baza"]["kat_min"]), ("Kat max", P["baza"]["kat_max"]),
            ("Listwa otwor", P["blokada"]["otwor"]),
            ("Listwa podzialka", P["blokada"]["podzialka"]),
            ("Listwa otworow", P["blokada"]["otworow"])]
    sh.set("A1", "Parametr")
    sh.set("B1", "Wartosc")
    for i, (k, v) in enumerate(rows, 2):
        sh.set(f"A{i}", k)
        sh.set(f"B{i}", v if isinstance(v, str) else str(v))

    doc.recompute()

    print("=" * 72)
    bad = 0
    for name, obj, printable, dim in items:
        if printable:
            over = max(dim) > 180.01
            bad += 1 if over else 0
            print(f"{name:18s} {dim[0]:7.1f} x {dim[1]:7.1f} x {dim[2]:7.1f}"
                  f"  {'>>> PONAD 180' if over else 'ok'}")
    print("=" * 72)
    print("czesc poza 180:", bad)
    print(f"C=({C.x:.1f},{C.z:.1f})  R=({R.x:.1f},{R.z:.1f})  bolec x={pin_x:.1f}")

    path = os.path.join(OUT, DOCNAME + ".FCStd")
    doc.saveAs(path)
    print("zapisano:", path)

    ex = os.path.join(OUT, "eksport")
    os.makedirs(ex, exist_ok=True)
    for f in os.listdir(ex):
        if f.endswith((".step", ".stl")):
            os.remove(os.path.join(ex, f))
    Part.export([it[1] for it in items], os.path.join(ex, "zlozenie.step"))
    for name, obj, printable, dim in items:
        if not printable:
            continue
        Part.export([obj], os.path.join(ex, name + ".step"))
        obj.Shape.exportStl(os.path.join(ex, name + ".stl"), 0.35)
    print("eksport:", ex)


if __name__ == "__main__":
    main()
