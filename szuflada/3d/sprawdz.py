#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kontrola kolizji i mieszczenia sie czesci (uruchaniac w 3d/)."""
import math
import os
import sys

import FreeCAD as App

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buduj as B

HERE = os.path.dirname(os.path.abspath(__file__))
doc = App.openDocument(os.path.join(HERE, B.DOCNAME + ".FCStd"))


def sh(n):
    return doc.getObject(n).Shape


def vol(a, b):
    try:
        return a.common(b).Volume
    except Exception:
        return 0.0


def pose(ang):
    ph = math.radians(ang)
    u = App.Vector(math.cos(ph), 0, -math.sin(ph))
    return App.Vector(B.P["baza"]["A"][0], 0, B.P["baza"]["A"][1]) + u * B.P["ramie"]["L"]


C46 = pose(B.P["baza"]["kat_montaz"])
A0 = App.Vector(B.P["baza"]["A"][0], 0, B.P["baza"]["A"][1])
B0 = App.Vector(B.P["baza"]["B"][0], 0, B.P["baza"]["B"][1])

names = [o.Name for o in doc.Objects if o.TypeId == "Part::Feature"
         and not o.Name.startswith(("Lozysko", "Os"))]

# pary, ktore stykaja sie celowo (montaz)
pairs_ok = {("Blat_1", "Wspornik_P"), ("Blat_2", "Wspornik_P"),
            ("Blat_3", "Wspornik_P"), ("Blat_1", "Wspornik_L"),
            ("Blat_2", "Wspornik_L"), ("Blat_3", "Wspornik_L"),
            ("Dzwignia_V", "Ramie_A_P"), ("Korbowod_V", "Dzwignia_V"),
            ("Korbowod_V", "Listwa")}

print("=== kolizje, pozycja 46 st. ===")
bad = 0
for i, n in enumerate(names):
    for m in names[i + 1:]:
        if (n, m) in pairs_ok or (m, n) in pairs_ok:
            continue
        v = vol(sh(n), sh(m))
        if v > 1.0:
            print(f"  {n:16s} x {m:16s} {v:9.1f} mm3")
            bad += 1
print("kolizji:", bad)

print("\n=== ramiona + dzwignia, skrajne polozenia ===")
arm = B.make_arm()
lev = B.make_lever()
for ang in (B.P["baza"]["kat_min"], B.P["baza"]["kat_max"]):
    rot = App.Rotation(App.Vector(0, 1, 0), ang)
    dC = pose(ang) - C46
    stat = {}
    for n in names:
        if n.startswith(("Wspornik", "Blat")):
            s = sh(n).copy()
            s.translate(dC)
            stat[n] = s
        elif n.startswith(("Rama", "Prowadnica", "Listwa")):
            stat[n] = sh(n)
    for side, sgn in (("P", 1), ("L", -1)):
        for tag, base in (("A", A0), ("B", B0)):
            s = B.place(arm, (base.x, sgn * 220.0, base.z), rot)
            for n, st in stat.items():
                v = vol(s, st)
                if v > 1.0:
                    print(f"  kat {ang}: Ramie_{tag}_{side} x {n} {v:9.1f}")
        s = B.place(lev, (A0.x, sgn * 220.0, A0.z), rot)
        for n, st in stat.items():
            v = vol(s, st)
            if v > 1.0:
                print(f"  kat {ang}: Dzwignia x {n} {v:9.1f}")

print("\n=== listwa: skrajne polozenia ===")
bar = sh("Listwa")
for dx in (-55.0, 55.0):
    s = bar.copy()
    s.translate(App.Vector(dx, 0, 0))
    for n in names:
        if n in ("Listwa", "Korbowod_V"):
            continue
        v = vol(s, sh(n))
        if v > 1.0:
            print(f"  dx={dx:+.0f}: Listwa x {n} {v:9.1f}")
print("\nkoniec")
