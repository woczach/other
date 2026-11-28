#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kinematyka, sily, krok — wersja centralna (bez FreeCAD)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parametry3d import P

BAZ = P["baza"]
RAM = P["ramie"]
BLO = P["blokada"]

A = (BAZ["A"][0], BAZ["A"][1])
L = RAM["L"]
a = BLO["dzwignia"]
Lr = BLO["korbowod"]
zbar = BLO["z_zaczep"]
ybar = (BLO["y"][0] + BLO["y"][1]) / 2
yE = 82.0
WTO = 40.0
RECE = 150.0


def C(phi):
    return (A[0] + L * math.cos(phi), A[1] - L * math.sin(phi))


def E(phi):
    return (A[0] - a * math.sin(phi), A[1] - a * math.cos(phi))


def R(phi):
    e = E(phi)
    rem = Lr ** 2 - (zbar - e[1]) ** 2 - (ybar - yE) ** 2
    return (e[0] - math.sqrt(max(rem, 1.0)), zbar)


def pin_force(phi, load):
    c = C(phi)
    e = E(phi)
    r = R(phi)
    M = load * c[0]
    dx, dz = r[0] - e[0], r[1] - e[1]
    ln = math.hypot(dx, dz)
    ux, uz = dx / ln, dz / ln
    ex, ez = e[0] - A[0], e[1] - A[1]
    d = abs(ex * uz - ez * ux)
    return M / d if d > 1e-6 else float("inf"), d


print("=" * 74)
print("PODNOSNIK — wersja centralna (profil 120 x 56)")
print("=" * 74)
print(f"L = {L} mm, A = {A}, kat {BAZ['kat_min']}..{BAZ['kat_max']} st.")
print(f"dzwignia {a} mm, korbowod {Lr} mm, listwa na z = {zbar}, y = {ybar}")
print()
print(f"{'kat':>5} {'blat':>9} {'przod':>8} {'listwa':>9} {'sila':>7} {'wys.':>7}")
print(f"{'[st]':>5} {'[mm]':>9} {'[mm]':>8} {'[mm]':>9} {'[N]':>7}")

n = 10
for i in range(n + 1):
    ang = BAZ["kat_min"] + (BAZ["kat_max"] - BAZ["kat_min"]) * i / n
    ph = math.radians(ang)
    c = C(ph)
    F, _ = pin_force(ph, WTO)
    # blat: wspornik + plyta (z=70) + deska 18 mm
    print(f"{ang:5.1f} {c[1] + 70 + 18:9.1f} {c[0]:8.1f} {R(ph)[0]:9.1f} {F:7.1f}")

lo = math.radians(BAZ["kat_min"])
hi = math.radians(BAZ["kat_max"])
c_lo, c_hi = C(lo), C(hi)
print("-" * 74)
print(f"skok pionowy:  {abs(c_hi[1] - c_lo[1]):.1f} mm")
print(f"wysuw:         {abs(c_hi[0] - c_lo[0]):.1f} mm")
print(f"skok listwy:   {abs(R(hi)[0] - R(lo)[0]):.1f} mm")
print(f"otwory:        {BLO['otworow']} x Ø{BLO['otwor']} co {BLO['podzialka']} mm")
print(f"krok:          ~{abs(c_hi[1] - c_lo[1]) / (BLO['otworow'] - 1):.1f} mm")
fmax = max(pin_force(math.radians(a_), WTO)[0]
           for a_ in [BAZ["kat_min"] + 0.5 * i
                      for i in range(int((BAZ["kat_max"] - BAZ["kat_min"]) * 2) + 1)])
fmax2 = max(pin_force(math.radians(a_), RECE)[0]
            for a_ in [BAZ["kat_min"] + 0.5 * i
                       for i in range(int((BAZ["kat_max"] - BAZ["kat_min"]) * 2) + 1)])
print(f"sila na bolcu: {fmax:.0f} N  /  {fmax2:.0f} N (rece 150 N)")
print(f"bolec Ø{BLO['otwor']}: scinanie {fmax2 / (2 * math.pi * (BLO['otwor'] / 2) ** 2):.1f} MPa")
print("=" * 74)
