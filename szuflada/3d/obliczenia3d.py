#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Obliczenia kinematyki i sil dla modelu 3D (bez FreeCAD GUI)."""
import math
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parametry3d import P

LOZ = P["lozysko"]
RAM = P["ramie"]
BAZ = P["baza"]
BLO = P["blokada"]

A = (BAZ["A"][0], BAZ["A"][1])
B = (BAZ["B"][0], BAZ["B"][1])
L = RAM["L"]
a, ay = BLO["dzwignia"]
Lr = BLO["korbowod"]
zbar = BLO["z_zaczep"]
ybar = sum(BLO["y"]) / 2
WTO = 40.0          # ciezar platformy + klawiatury [N]
RECE = 150.0        # chwilowe obciazenie rekami [N]


def up(phi):
    return (math.cos(phi), -math.sin(phi))


def C(phi):
    u = up(phi)
    return (A[0] + L * u[0], A[1] + L * u[1])


def E(phi):
    # punkt (a, -ay) w ukladzie ramienia, obrocony o phi wzgledem A
    c, s = math.cos(phi), math.sin(phi)
    # lokalnie: x'=a, y'=-ay ; globalnie: x = a*c + ay*s, z = -a*s - ay*c
    return (A[0] + a * c - ay * s, A[1] - a * s - ay * c)


def R(phi):
    e = E(phi)
    rem = Lr ** 2 - (zbar - e[1]) ** 2 - (ybar - 250.0) ** 2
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


print("=" * 72)
print("PODNOSNIK KLAWIATURY — kinematyka, sily, krok")
print("=" * 72)
print(f"L = {L} mm, A = {A}, B = {B}")
print(f"kat {BAZ['kat_min']} .. {BAZ['kat_max']} st.")
print(f"dzwignia ({a}, {ay}), korbowod {Lr} mm, listwa zaczep z = {zbar}")
print()
print(f"{'kat':>5} {'platforma':>10} {'przod':>8} {'listwa':>9} "
      f"{'sila':>8} {'krok':>7}")
print(f"{'[st]':>5} {'[mm]':>10} {'[mm]':>8} {'[mm]':>9} {'[N]':>8} {'[mm]':>7}")

n = 10
for i in range(n + 1):
    ang = BAZ["kat_min"] + (BAZ["kat_max"] - BAZ["kat_min"]) * i / n
    ph = math.radians(ang)
    c = C(ph)
    F, arm = pin_force(ph, WTO)
    Fh, _ = pin_force(ph, RECE)
    print(f"{ang:5.1f} {c[1] + 4:10.1f} {c[0]:8.1f} {R(ph)[0]:9.1f} "
          f"{F:8.1f} {'':>7}")

lo = math.radians(BAZ["kat_min"])
hi = math.radians(BAZ["kat_max"])
c_lo, c_hi = C(lo), C(hi)
r_lo, r_hi = R(lo), R(hi)
print("-" * 72)
print(f"skok platformy: {abs(c_hi[1] - c_lo[1]):.1f} mm")
print(f"wysuw:          {abs(c_hi[0] - c_lo[0]):.1f} mm")
print(f"skok listwy:    {abs(r_hi[0] - r_lo[0]):.1f} mm")
print(f"otwory: {BLO['otworow']} x Ø{BLO['otwor']} co {BLO['podzialka']} mm "
      f"= {BLO['podzialka'] * (BLO['otworow'] - 1):.0f} mm")
print(f"krok platformy: ~{abs(c_hi[1] - c_lo[1]) / (BLO['otworow'] - 1):.1f} mm")

fmax = max(pin_force(math.radians(ang), WTO)[0]
           for ang in [BAZ["kat_min"] + i for i in range(0, 57)])
fmax2 = max(pin_force(math.radians(ang), RECE)[0]
            for ang in [BAZ["kat_min"] + i for i in range(0, 57)])
print(f"sila na bolcu: max {fmax:.0f} N (samo) / {fmax2:.0f} N (rece 150 N)")
tau = fmax2 / (2 * math.pi * (BLO["otwor"] / 2) ** 2)
print(f"bolec Ø{BLO['otwor']} stal: scinanie {tau:.1f} MPa")
print("=" * 72)
