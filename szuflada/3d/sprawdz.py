#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kontrola kolizji (wersja z tarcza indeksujaca)."""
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


SKIP = ("Lozysko", "Os", "Sworzen", "Bolec", "Sprezyna")


def pose(ang):
    ph = math.radians(ang)
    u = App.Vector(math.cos(ph), 0, -math.sin(ph))
    return App.Vector(B.P["baza"]["A"][0], 0, B.P["baza"]["A"][1]) + u * B.P["ramie"]["L"]


C0 = pose(B.P["baza"]["kat_montaz"])
A0 = App.Vector(B.P["baza"]["A"][0], 0, B.P["baza"]["A"][1])
B0 = App.Vector(B.P["baza"]["B"][0], 0, B.P["baza"]["B"][1])

names = [o.Name for o in doc.Objects if o.TypeId == "Part::Feature"
         and not o.Name.startswith(SKIP)]

pairs_ok = {("Tarcza", "Ramie_B")}

print("=== kolizje, pozycja montazowa ===")
bad = 0
for i, n in enumerate(names):
    for m in names[i + 1:]:
        if (n, m) in pairs_ok or (m, n) in pairs_ok:
            continue
        v = vol(sh(n), sh(m))
        if v > 1.0:
            print(f"  {n:14s} x {m:14s} {v:9.1f} mm3")
            bad += 1
print("kolizji:", bad)

print("\n=== ramiona + tarcza, skrajne polozenia ===")
arm = B.make_arm()
dial = B.make_dial()
for ang in (B.P["baza"]["kat_min"], B.P["baza"]["kat_max"]):
    rot = App.Rotation(App.Vector(0, 1, 0), ang)
    dC = pose(ang) - C0
    stat = {}
    for n in names:
        if n in ("Wspornik", "Plyta_deski"):
            s = sh(n).copy()
            s.translate(dC)
            stat[n] = s
        elif n.startswith("Rama"):
            stat[n] = sh(n)
    for tag, base in (("A", A0), ("B", B0)):
        s = B.place(arm, (base.x, 0, base.z), rot)
        for n, st in stat.items():
            v = vol(s, st)
            if v > 1.0:
                print(f"  kat {ang}: Ramie_{tag} x {n} {v:9.1f}")
    s = B.place(dial, (B0.x, 0, B0.z), rot)
    for n, st in stat.items():
        v = vol(s, st)
        if v > 1.0:
            print(f"  kat {ang}: Tarcza x {n} {v:9.1f}")
print("\nkoniec")
