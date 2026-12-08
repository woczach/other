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


def rod(p1, p2, r):
    """Pret okragly (r) miedzy dwoma punktami."""
    a, b = App.Vector(p1), App.Vector(p2)
    d = b - a
    return Part.makeCylinder(r, d.Length, a, d.normalize())


def make_arm(sector=False):
    """Ramie: kratownica 6 x pas 8x8 + X Ø6 w kazdym polu + tuleje Ø30."""
    r = P["ramie"]
    L = r["L"]
    hy0, hy1 = r["hub_y"]
    py, pz = r["pas_y"], r["pas_z"]
    c, d, bays = r["pas"], r["skos"], r["pola"]
    mid = int(r.get("pas_srodek", 0))

    arm = fuse(cyl_y(r["hub_d"] / 2, 0, 0, hy0, hy1),
               cyl_y(r["hub_d"] / 2, L, 0, hy0, hy1))

    # 4 pasy
    for sy in (-1.0, 1.0):
        for sz in (-1.0, 1.0):
            arm = fuse(arm, box(0, L, sy * py - c / 2, sy * py + c / 2,
                                sz * pz - c / 2, sz * pz + c / 2))

    # dodatkowa para pasow na y=0 (srodek szerokosci, gora i dol)
    if mid:
        for sz in (-1.0, 1.0):
            arm = fuse(arm, box(0, L, -c / 2, c / 2,
                                sz * pz - c / 2, sz * pz + c / 2))

    # ramki miedzy polami (prety Y i Z)
    for i in range(1, bays):
        xm = L * i / bays
        for sz in (-1.0, 1.0):
            arm = fuse(arm, rod((xm, -py, sz * pz), (xm, py, sz * pz), d / 2))
        for sy in (-1.0, 1.0):
            arm = fuse(arm, rod((xm, sy * py, -pz), (xm, sy * py, pz), d / 2))

    # krzyzulce: X w kazdym polu na wszystkich 4 scianach
    for i in range(bays):
        x0, x1 = L * i / bays, L * (i + 1) / bays
        for sz in (-1.0, 1.0):
            arm = fuse(arm, rod((x0, -py, sz * pz), (x1, py, sz * pz), d / 2))
            arm = fuse(arm, rod((x0, py, sz * pz), (x1, -py, sz * pz), d / 2))
        for sy in (-1.0, 1.0):
            arm = fuse(arm, rod((x0, sy * py, -pz), (x1, sy * py, pz), d / 2))
            arm = fuse(arm, rod((x0, sy * py, pz), (x1, sy * py, -pz), d / 2))

    # kieszenie lozysk + otwor czopa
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


HYE = P["ramie"]["hub_y"][0] + 0.2    # czoło pierscienia: 0,2 mm w łożysko


def hex_prism(af, y0, y1, cx, cz):
    """Szesciokat o rozmiarze pod klucz `af`, os wzdluz Y."""
    rr = af / math.sqrt(3.0)
    pts = [V(cx + rr * math.cos(math.radians(60 * i)), y0,
             cz + rr * math.sin(math.radians(60 * i))) for i in range(6)]
    return Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(V(0, y1 - y0, 0))


def make_keeper(z0, z1, pz):
    """Wielka plytka na calej zewnetrznej scianie - zamyka oba walki.

    z0..z1 - zakres Z sciany, pz - wysokosc czopow; 2 x M3 na kazdy czop.
    """
    bb, k = P["baza"], P["baza"]["keeper"]
    x0, x1 = bb["x"]
    pl = box(x0, x1, 0, k["t"], z0, z1)
    # po jednej srubie na czop, od wewnetrznej strony (ku srodkowi plytki)
    for px, sgn in ((bb["A"][0], 1.0), (bb["B"][0], -1.0)):
        pl = sub(pl, cyl_y(k["d3"] / 2, px + sgn * k["x"], pz, -1, k["t"] + 1))
    return pl


def ring_boss(px, pz, y0, y1):
    """Pierscien opierajacy sie tylko o pierscien wewnetrzny lozyska (OD 14,5)."""
    return sub(cyl_y(7.25, px, pz, y0, y1), cyl_y(6.25, px, pz, y0 - 1, y1 + 1))


def make_frame():
    """Niska rama: dwie sciany tylko wokol czopow + slupki z uszkami do prowadnic."""
    b = P["baza"]
    s = P["slizgi"]
    x0, x1 = b["x"]
    y0, y1 = b["y"]
    z0, z1 = b["z"]
    fz0, fz1 = b["stopka"]
    w = b.get("sciana", 8.0)
    yl0, yl1 = y0, y0 + w
    yr0, yr1 = y1 - w, y1

    # rama = dwie sciany (6 mm) + JEDNA WIELKA PLYTA (7,5 mm) u gory
    f = fuse(box(x0, x1, yl0, yl1, z0, z1), [
        box(x0, x1, yr0, yr1, z0, z1),
    ])
    pz0, pz1 = b["plyta_z"]
    top = box(x0, x1, y0, y1, pz0, pz1)
    # gniazda pod inserty M4, wiercone od gory NA WYLOT (7,5 mm plyty)
    for x in b["insert_x"]:
        for yy in (b["insert_y"], -b["insert_y"]):
            top = sub(top, cyl_z(b["insert_d"] / 2, x, yy, pz0 - 1.0, pz1 + 1.0))
    f = fuse(f, top)

    for px, pz in (b["A"], b["B"]):
        f = sub(f, [cyl_y(6.25, px, pz, yl0 - 1, yl1 + 1),
                    cyl_y(6.25, px, pz, yr0 - 1, yr1 + 1)])
        k = b["keeper"]
        sgn = 1.0 if px == b["A"][0] else -1.0
        sx = px + sgn * k["x"]
        f = sub(f, [cyl_y(k["d"] / 2, sx, pz, yl0 - 1, yl0 + k["gleb"]),
                    cyl_y(k["d"] / 2, sx, pz, yr1 - k["gleb"], yr1 + 1)])
        # sciana 6 mm jest za cienka na insert M3 (5,7) - od srodka dochodzi
        # boss, ktory daje oparcie pod gniazdem
        f = fuse(f, [cyl_y(k["boss_d"] / 2, sx, pz, yl1, yl1 + k["boss_h"]),
                     cyl_y(k["boss_d"] / 2, sx, pz, yr0 - k["boss_h"], yr0)])
        # czopy dystansowe: tylko pierscien wewnetrzny lozyska
        f = fuse(f, [ring_boss(px, pz, yl1, HYE),
                     ring_boss(px, pz, -HYE, yr0)])
    return f


def make_bracket():
    """Dolna brama = lustro ramy: dwie sciany 6 mm + plyta 11,3 mm na dole.

    Ta sama konstrukcja co gora, tylko obrocona: plyta na dole, sciany do gory,
    czopy 19,8 mm pod gorna krawedzia scian. Bez trapezu (to tylko rama).
    Plyta ma 4 otwory M5 na blat - blat lezy na niej i jest wkrecany od spodu.
    """
    p = P["platforma"]
    x0, x1 = p["x"]
    y0, y1 = p["y"]
    w = p["sciana"]
    z0, z1 = p["z"]
    pz0, pz1 = p["plyta_z"]
    yl0, yl1 = y0, y0 + w
    yr0, yr1 = y1 - w, y1

    b = fuse(box(x0, x1, yl0, yl1, pz0 + 0.5, z1), [
        box(x0, x1, yr0, yr1, pz0 + 0.5, z1),
    ])
    b = fuse(b, box(x0, x1, y0, y1, pz0, pz1))

    for px in (0.0, p["dx"]):
        b = sub(b, [cyl_y(6.25, px, 0, yl0 - 1, yl1 + 1),
                    cyl_y(6.25, px, 0, yr0 - 1, yr1 + 1)])
        k = P["baza"]["keeper"]
        sgn = 1.0 if px == 0.0 else -1.0
        sx = px + sgn * k["x"]
        b = sub(b, [cyl_y(k["d"] / 2, sx, 0, yl0 - 1, yl0 + k["gleb"]),
                    cyl_y(k["d"] / 2, sx, 0, yr1 - k["gleb"], yr1 + 1)])
        b = fuse(b, [cyl_y(k["boss_d"] / 2, sx, 0, yl1, yl1 + k["boss_h"]),
                     cyl_y(k["boss_d"] / 2, sx, 0, yr0 - k["boss_h"], yr0)])
        b = fuse(b, [ring_boss(px, 0, yl1, HYE),
                     ring_boss(px, 0, -HYE, yr0)])

    # gniazda pod inserty M4, wiercone OD SPODU NA WYLOT (7,5 mm plyty):
    # kwadrat 130 (25 mm od krawedzi) + kwadrat 100 na jego przekatnych
    cx = (x0 + x1) / 2
    for sq in (p["sruby"], p["sruby2"]):
        r = sq / 2
        for sx in (cx - r, cx + r):
            for sy in (-r, r):
                b = sub(b, cyl_z(p["insert_d"] / 2, sx, sy,
                                 pz0 - 1.0, pz1 + 1.0))
    return b


def make_pin(px, pz):
    """Bolec Ø10 wchodzi w sektor od zewnatrz; rece chwytaja za uchwyt Ø20."""
    y_out = P["baza"]["y"][1]
    tip = P["blokada"]["y"][0] + 4.0      # 4 mm zapasu przed druga scianka sektora
    shaft = y_out + 7.0                   # koniec pretu za sciana
    return fuse(cyl_y(5.0, px, pz, tip, shaft),
                cyl_y(10.0, px, pz, shaft, y_out + 14.0))


def make_spring(px, pz):
    y_out = P["baza"]["y"][1]
    return sub(cyl_y(7.0, px, pz, y_out, y_out + 7.0),
               cyl_y(5.6, px, pz, y_out - 1.0, y_out + 8.0))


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
                       ("ZABEZPIECZENIA", "ZABEZPIECZENIA"),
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
    # trapezowy jezor pod bolec (zamiast prostokata + kolka)
    # jeden trapez, ktory pochłania oprawe bolca (zero kolka)
    y_in = P["baza"]["y"][1] - P["baza"]["sciana"]
    wall = P["baza"]["sciana"]
    poly = Part.makePolygon([
        V(PX - 22.0, y_in, -60.0), V(PX + 22.0, y_in, -60.0),
        V(PX + 16.0, y_in, PZ - 10.0), V(PX - 16.0, y_in, PZ - 10.0),
        V(PX - 22.0, y_in, -60.0)])
    frame = fuse(frame, Part.Face(poly).extrude(V(0, wall, 0)))
    frame = sub(frame, cyl_y(5.1, PX, PZ, y_in - 5.0, P["baza"]["y"][1] + 1.0))
    add("Rama", frame, (0.55, 0.60, 0.66, 1.0), "RAMA")

    # ---------- ramiona ----------
    add("Ramie_A", make_arm(sector=True), (0.75, 0.62, 0.38, 1.0), "RAMIONA",
        pos=(A.x, 0, A.z), rotation=rot)
    add("Ramie_B", make_arm(), (0.75, 0.62, 0.38, 1.0), "RAMIONA",
        pos=(Bp.x, 0, Bp.z), rotation=rot)

    add("Wspornik", make_bracket(), (0.62, 0.70, 0.78, 1.0), "PLATFORMA",
        pos=(C.x, 0, C.z))

    # ---------- plytki zabezpieczajace walki (8 szt.) ----------
    kt = P["baza"]["keeper"]["t"]
    y0 = P["baza"]["y"][0]
    y1 = P["baza"]["y"][1]
    kfr = make_keeper(P["baza"]["z"][0], P["baza"]["z"][1], P["baza"]["A"][1])
    kpl = make_keeper(P["platforma"]["z"][0], P["platforma"]["z"][1], 0.0)
    for side, sy in (("L", y0), ("P", y1)):
        yy = sy if side == "P" else sy - kt
        add(f"KeeperRama_{side}", place(kfr, (0.0, yy, 0.0)),
            (0.85, 0.55, 0.25, 1.0), "ZABEZPIECZENIA", printable=True)
        add(f"KeeperWsp_{side}", place(kpl, (C.x, yy, C.z)),
            (0.85, 0.55, 0.25, 1.0), "ZABEZPIECZENIA", printable=True)

    # ---------- blokada: bolec w ramie przy czopie A ----------
    add("Bolec", make_pin(PX, PZ), (0.80, 0.20, 0.20, 1.0), "BLOKADA")
    add("Sprezyna", make_spring(PX, PZ), (0.75, 0.75, 0.80, 1.0), "BLOKADA")

    # ---------- lozyska (2 na kazdy czop, w ramieniu) ----------
    bearing = make_bearing()
    # lozysko liczone od y=0 do B: lewa strona od hub_y[0], prawa od hub_y[1]-B
    yb = (P["ramie"]["hub_y"][0],
          P["ramie"]["hub_y"][1] - P["lozysko"]["B"])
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
        # pret Ø12 przyciety na rowno ze scianami (150) - zamykaja go plytki
        sh = cyl_y(P["lozysko"]["d"] / 2, 0, 0, 0.0, P["baza"]["sworzen"])
        sh = place(sh, (pt.x, P["baza"]["y"][0], pt.z))
        add(f"Sworzen_{tag}", sh, (0.55, 0.55, 0.58, 1.0), "SRUBY",
            printable=False)

    # ---------- arkusz ----------
    sh = doc.addObject("Spreadsheet::Sheet", "Parametry")
    rows = [("Lozysko", "6801-2RS 12x21x5"),
            ("d", P["lozysko"]["d"]), ("D", P["lozysko"]["D"]),
            ("B", P["lozysko"]["B"]),
            ("Ramie L", P["ramie"]["L"]),
            ("Pas", f"4 x {P['ramie']['pas']:.0f} x {P['ramie']['pas']:.0f}"),
            ("Krzyzulce", f"Ø{P['ramie']['skos']:.0f}"),
            ("Pola", P["ramie"]["pola"]),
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


def _is_entry():
    """FreeCAD 1.1 uruchamia skrypt z __name__ = nazwa pliku (nie __main__)."""
    if __name__ == "__main__":
        return True
    me = os.path.basename(globals().get("__file__", ""))
    return bool(me) and os.path.basename(sys.argv[-1]) == me


if _is_entry():
    main()
