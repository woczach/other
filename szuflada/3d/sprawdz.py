#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kontrola kolizji: ramiona + sektor vs rama/platforma, w calym zakresie."""
import math
import os
import sys

import FreeCAD as App

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buduj as B

HERE = os.path.dirname(os.path.abspath(__file__))
doc = App.openDocument(os.path.join(HERE, B.DOCNAME + ".FCStd"))
P = B.P
KMIN, KMAX = P["baza"]["kat_min"], P["baza"]["kat_max"]


def sh(n):
    return doc.getObject(n).Shape


def vol(a, b):
    try:
        return a.common(b).Volume
    except Exception:
        return 0.0


SKIP = ("Lozysko", "Os", "Sworzen", "Bolec", "Sprezyna")


def pose(ang):
    ph = math.radians(ang)
    return App.Vector(P["baza"]["A"][0] + P["ramie"]["L"] * math.cos(ph), 0,
                      P["baza"]["A"][1] - P["ramie"]["L"] * math.sin(ph))


C0 = pose(P["baza"]["kat_montaz"])
A0 = App.Vector(P["baza"]["A"][0], 0, P["baza"]["A"][1])
B0 = App.Vector(P["baza"]["B"][0], 0, P["baza"]["B"][1])

names = [o.Name for o in doc.Objects if o.TypeId == "Part::Feature"
         and not o.Name.startswith(SKIP)]

print("=== kolizje, pozycja montazowa ===")
bad = 0
for i, n in enumerate(names):
    for m in names[i + 1:]:
        v = vol(sh(n), sh(m))
        if v > 1.0:
            print(f"  {n:14s} x {m:14s} {v:9.1f} mm3")
            bad += 1
print("kolizji:", bad)

print("\n=== bolec w otworze (pozycja montazowa) ===")
v = vol(sh("Bolec"), sh("Ramie_A"))
print(f"  Bolec x Ramie_A: {v:.2f} mm3  {'OK' if v < 0.5 else 'KOLIZJA'}")

print("\n=== wspornik + plyta vs rama, 26..90 st. ===")
rama = sh("Rama")
bkt, plt = B.make_bracket(), B.make_board_plate()
for ang in range(int(KMIN), int(KMAX) + 1, 8):
    p = pose(ang)
    vb = vol(B.place(bkt, (p.x, 0, p.z)), rama)
    vp = vol(B.place(plt, (p.x, 0, p.z)), rama)
    if vb > 1.0 or vp > 1.0:
        print(f"  kat {ang}: wspornik {vb:.1f}, plyta {vp:.1f}")

print("\n=== ramiona + sektor vs reszta, wybrane polozenia ===")
arm_s, arm_p = B.make_arm(sector=True), B.make_arm()
pin = sh("Bolec")
for ang in (KMIN, 34, 50, 58, 74, 90):
    rot = App.Rotation(App.Vector(0, 1, 0), ang)
    p = pose(ang)
    dC = p - C0
    stat = {}
    for n in names:
        if n in ("Wspornik", "Plyta_deski"):
            s = sh(n).copy()
            s.translate(dC)
            stat[n] = s
        elif n.startswith("Rama"):
            stat[n] = sh(n)
    for tag, base, shp in (("A", A0, arm_s), ("B", B0, arm_p)):
        s = B.place(shp, (base.x, 0, base.z), rot)
        for n, st in stat.items():
            v = vol(s, st)
            if v > 1.0:
                print(f"  kat {ang}: Ramie_{tag} x {n} {v:9.1f}")
    s = B.place(arm_s, (A0.x, 0, A0.z), rot)
    v = vol(s, pin)
    print(f"  kat {ang}: Bolec x sektor {v:.2f} mm3  "
          f"{'OK' if v < 0.5 else 'KOLIZJA'}")
print("\nkoniec")
