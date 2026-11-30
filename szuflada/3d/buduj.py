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


def make_sector():
    """Sektor indeksujacy (8 x Ø6 na R60) zintegrowany z tylnym ramieniem."""
    b = P["blokada"]
    y0, y1 = b["y"]
    r0 = P["ramie"]["hub_d"] / 2 - 0.5
    r1 = b["r_out"]
    a0, a1 = b["sektor"]
    n = 28

    def ang(t):
        return math.radians(t)

    pts = [V(r1 * math.cos(ang(a0 + (a1 - a0) * i / n)), y0,
             r1 * math.sin(ang(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    pts += [V(r0 * math.cos(ang(a1 - (a1 - a0) * i / n)), y0,
              r0 * math.sin(ang(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
    sec = Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(V(0, y1 - y0, 0))
    for i in range(b["liczba"]):
        a = ang(b["kat_start"] + i * b["kat_step"])
        sec = sub(sec, cyl_y(b["otwor"] / 2 + 0.1,
                             b["r_holes"] * math.cos(a),
                             b["r_holes"] * math.sin(a), y0 - 1, y1 + 1))
    return sec


def make_arm(sector=False):
    """Ramie: pelny profil zaokraglony 120 x h (R9) + tuleja Ø35 na koncach."""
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
        hz = H / 2 + 2
        hole = box(x0 - w2, x0 + w2, -(ry - w2), ry - w2, -hz, hz)
        hole = fuse(hole, [cyl_z(w2, x0, -(ry - w2), -hz, hz),
                           cyl_z(w2, x0, ry - w2, -hz, hz)])
        arm = sub(arm, hole)

    Dp = P["lozysko"]["D"] + P["lozysko"]["luz"]
    hp = P["lozysko"]["B"] + P["lozysko"]["zapas"]
    for x in (0.0, L):
        arm = sub(arm, [
            cyl_y(Dp / 2, x, 0, hy0, hy0 + hp),
            cyl_y(Dp / 2, x, 0, hy1 - hp, hy1),
            cyl_y(r["otwor"] / 2, x, 0, hy0 - 1, hy1 + 1),
        ])
    if sector:
        arm = fuse(arm, make_sector())
    return arm


def make_slide(y0, y1):
    """Uproszczony model prowadnicy (kanal C + dolna scianka) plasko."""
    s = P["slizgi"]
    x0, x1 = s["x"]
    z0, z1 = s["z"]
    t = 1.2
    b = box(x0, x1, y0, y1, z1 - t, z1)
    b = fuse(b, [box(x0, x1, y0, y0 + t, z0, z1 - t),
                 box(x0, x1, y1 - t, y1, z0, z1 - t)])
    dw0, dw1 = z1 - 3.7, z1 - 5.7
    b = fuse(b, box(x0, x1, y0, y1, dw1, dw0))
    yc = (y0 + y1) / 2
    for x in s["ucho_x"]:
        for yy in (yc - 9.0, yc + 9.0):
            b = sub(b, cyl_z(2.25, x + 6, yy, z1 - t - 1, z1 + 1))
        b = sub(b, cyl_z(3.0, x + 6, yc, dw1 - 1, dw0 + 1))
    return b


def make_frame():
    """Niska rama: dwie sciany tylko wokol czopow + slupki z uszkami do prowadnic."""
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

    # slupki + uszka do prowadnic (tylko gora)
    s = P["slizgi"]
    for sx in s["ucho_x"]:
        for yy in (yl0, yr0):
            f = fuse(f, box(sx, sx + 12, yy, yy + 8, z1, s["ucho_z"][0]))
            f = fuse(f, box(sx - 4, sx + 20, yy, yy + 8,
                            s["ucho_z"][0], s["ucho_z"][1]))
            f = sub(f, cyl_z(2.25, sx + 6, yy + 4,
                             s["ucho_z"][0] - 1, s["ucho_z"][1] + 1))

    for px, pz in (b["A"], b["B"]):
        f = sub(f, [cyl_y(6.25, px, pz, yl0 - 1, yl1 + 1),
                    cyl_y(6.25, px, pz, yr0 - 1, yr1 + 1)])
    return f


def make_desk_plate():
    """Plyta pod blat: prowadnica na pinach, 4 wkrety na krawedziach."""
    s = P["slizgi"]
    x0, x1 = s["plyta_x"]
    y0, y1 = s["plyta_y"]
    z0, z1 = s["plyta_z"]
    b = box(x0, x1, y0, y1, z0, z1)
    for x in s["ucho_x"]:
        for yy in (s["pin_y"] - 9.0, s["pin_y"] + 9.0):
            b = sub(b, cyl_z(2.25, x + 6, yy, z0 - 1, z1 + 1))
            b = fuse(b, cyl_z(2.0, x + 6, yy, z0 - 3.0, z0))
        for yy in (y0 + 5.0, y1 - 5.0):
            b = sub(b, cyl_z(2.25, x + 6, yy, z0 - 1, z1 + 1))
    return b


def make_bracket():
    """Wspornik platformy: dwie sciany (tyl skoszony pod rame) + plyta."""
    p = P["platforma"]
    x0, x1 = p["x"]
    z0, z1 = p["z"]
    yl0, yl1 = -88.0, -80.0
    yr0, yr1 = 80.0, 88.0

    # gorna krawedz sciany od tylu musi zostac ponizej ramy przy 26 st.
    b = P["baza"]
    kmin = math.radians(b["kat_min"])
    zs = b["z"][0] - (b["A"][1] - P["ramie"]["L"] * math.sin(kmin))
    xt, xs = 60.0, 95.0

    prof = [V(x0, yl0, z0), V(x1, yl0, z0), V(x1, yl0, z1), V(xs, yl0, z1),
            V(xt, yl0, zs), V(x0, yl0, zs)]
    wl = Part.Face(Part.makePolygon(prof + [prof[0]])).extrude(V(0, yl1 - yl0, 0))
    wr = wl.copy()
    wr.translate(V(0, yr0 - yl0, 0))
    bkt = fuse(wl, [wr])

    for yy0, yy1 in ((yl0, yl1), (yr0, yr1)):
        bkt = sub(bkt, box(75, 140, yy0 - 1, yy1 + 1, -22, 42))

    for px in (0.0, p["dx"]):
        bkt = sub(bkt, [cyl_y(6.25, px, 0, yl0 - 1, yl1 + 1),
                        cyl_y(6.25, px, 0, yr0 - 1, yr1 + 1)])
    for sy in (-84.0, 84.0):
        bkt = sub(bkt, cyl_x(3.25, sy, 67.0, x1 - 12, x1 + 2))
    return bkt


def make_slide_bracket():
    """Katownik do blatu pod prowadnice (na sztorc): plyta + stopka."""
    s = P["slizgi"]
    x0, x1 = s["wsp_x"]
    y0, y1 = s["wsp_y"]
    z0, z1 = s["z"]
    fy0, fy1 = s["flans_y"]
    fz0, fz1 = s["flans_z"]

    b = box(x0, x1, y0, y1, z0, z1)
    b = fuse(b, box(x0, x1, fy0, fy1, fz0, fz1))
    zc = (z0 + z1) / 2
    for x in s["sruba_x"]:
        b = sub(b, cyl_y(s["m4_w"] / 2, x, zc, y0 - 1, y1 + 1))
        b = sub(b, cyl_z(s["drewno"] / 2, x, (fy0 + fy1) / 2, fz0 - 1, fz1 + 1))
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


def make_pin(px, pz):
    return fuse(cyl_y(3.0, px, pz, 62.0, 97.0),
                cyl_y(8.0, px, pz, 97.0, 104.0))


def make_spring(px, pz):
    return sub(cyl_y(5.4, px, pz, 89.0, 97.0),
               cyl_y(4.2, px, pz, 88.0, 98.0))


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
                       ("SLIZGI", "SLIZGI"),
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
    rh = P["blokada"]["r_holes"]
    pa = math.radians(P["blokada"]["pin_kat"])
    PX = A.x + rh * math.cos(pa)
    PZ = A.z + rh * math.sin(pa)

    # ---------- rama ----------
    frame = make_frame()
    # wykusz pod bolec (ponizej dolnej krawedzi sciany) + boss
    frame = fuse(frame, box(PX - 12.0, PX + 12.0, 76.0, 88.0, PZ + 10.0, P["baza"]["z"][0]))
    frame = fuse(frame, cyl_y(10.0, PX, PZ, 76.0, 88.0))
    frame = sub(frame, cyl_y(3.1, PX, PZ, 75.0, 90.0))
    add("Rama", frame, (0.55, 0.60, 0.66, 1.0), "RAMA")

    # ---------- ramiona ----------
    add("Ramie_A", make_arm(sector=True), (0.75, 0.62, 0.38, 1.0), "RAMIONA",
        pos=(A.x, 0, A.z), rotation=rot)
    add("Ramie_B", make_arm(), (0.75, 0.62, 0.38, 1.0), "RAMIONA",
        pos=(Bp.x, 0, Bp.z), rotation=rot)

    # ---------- platforma + prowadnice ----------
    s = P["slizgi"]
    for tag, sy in (("L", -1), ("P", 1)):
        y0, y1 = s["y"]
        z0, z1 = s["z"]
        yy0, yy1 = (y0, y1) if sy > 0 else (-y1, -y0)
        add(f"Prowadnica_{tag}", make_slide(yy0, yy1),
            (0.60, 0.62, 0.65, 1.0), "SLIZGI", printable=False)
        pl = make_desk_plate()
        if sy < 0:
            pl = pl.mirror(App.Vector(0, 0, 0), App.Vector(0, 1, 0))
        add(f"Plyta_slizgu_{tag}", pl, (0.55, 0.60, 0.66, 1.0), "SLIZGI")

    add("Wspornik", make_bracket(), (0.62, 0.70, 0.78, 1.0), "PLATFORMA",
        pos=(C.x, 0, C.z))
    add("Plyta_deski", make_board_plate(), (0.70, 0.78, 0.85, 1.0),
        "PLATFORMA", pos=(C.x, 0, C.z))

    # ---------- blokada: bolec w ramie przy czopie A ----------
    add("Bolec", make_pin(PX, PZ), (0.80, 0.20, 0.20, 1.0), "BLOKADA")
    add("Sprezyna", make_spring(PX, PZ), (0.75, 0.75, 0.80, 1.0), "BLOKADA")

    # ---------- lozyska (2 na kazdy czop, w ramieniu) ----------
    bearing = make_bearing()
    yb = (P["ramie"]["hub_y"][0] + P["lozysko"]["B"] / 2 + P["lozysko"]["zapas"] / 2,
          P["ramie"]["hub_y"][1] - P["lozysko"]["B"] / 2 - P["lozysko"]["zapas"] / 2)
    joints = [(A, A), (A, C), (Bp, Bp), (Bp, D)]
    pos_list = []
    for _, pt in joints:
        for yy in yb:
            pos_list.append((pt.x, yy, pt.z))
    for i, (px, py, pz) in enumerate(pos_list, 1):
        add(f"Lozysko_{i:02d}", bearing, (0.85, 0.85, 0.88, 1.0), "LOZYSKA",
            printable=False, pos=(px, py, pz))

    # ---------- sworznie Ø12 ----------
    for tag, pt in (("A", A), ("C", C), ("B", Bp), ("D", D)):
        sh = make_bolt(176.0, head_h=5.0)
        sh = place(sh, (pt.x, -88.0, pt.z))
        add(f"Sworzen_{tag}", sh, (0.55, 0.55, 0.58, 1.0), "SRUBY",
            printable=False)

    # ---------- arkusz ----------
    sh = doc.addObject("Spreadsheet::Sheet", "Parametry")
    rows = [("Lozysko", "6801-2RS 12x21x5"),
            ("d", P["lozysko"]["d"]), ("D", P["lozysko"]["D"]),
            ("B", P["lozysko"]["B"]),
            ("Ramie L", P["ramie"]["L"]),
            ("Ramie szer.", P["ramie"]["w"]),
            ("Ramie wys.", P["ramie"]["h"]),
            ("Kat min", P["baza"]["kat_min"]), ("Kat max", P["baza"]["kat_max"]),
            ("Sektor otwor", P["blokada"]["otwor"]),
            ("Sektor R", P["blokada"]["r_holes"]),
            ("Sektor otworow", P["blokada"]["liczba"])]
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
    print(f"C=({C.x:.1f},{C.z:.1f})  bolec=({PX:.1f},{PZ:.1f})")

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
