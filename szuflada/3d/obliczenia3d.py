#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kinematyka, sily, krok — sektor na tylnym ramieniu A."""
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
rh = BLO["r_holes"]
WTO = 40.0
BLAT = P["platforma"]["plyta_z"][1] + 18.0   # wierzch deski nad czopem
RECE = 150.0
DEG = math.radians(BLO["kat_step"])


def C(phi):
    return (A[0] + L * math.cos(phi), A[1] - L * math.sin(phi))


def pin_force(phi, load):
    return load * C(phi)[0] / rh


print("=" * 74)
print("PODNOSNIK — sektor na ramieniu A (%.0f otworow Ø%.0f na R%.0f)"
      % (BLO["liczba"], BLO["otwor"], rh))
print("=" * 74)
print(f"L = {L} mm, A = {A}, kat {BAZ['kat_min']}..{BAZ['kat_max']} st.")
print(f"otwor co {BLO['kat_step']} st. = {rh * DEG:.1f} mm luku")
print()
print(f"{'kat':>6} {'blat':>9} {'przod':>8} {'sila':>7} {'krok':>7}")
print(f"{'[st]':>6} {'[mm]':>9} {'[mm]':>8} {'[N]':>7} {'[mm]':>7}")

n = BLO["liczba"]
for i in range(n):
    ang = BAZ["kat_min"] + i * BLO["kat_step"]
    ph = math.radians(ang)
    c = C(ph)
    step = abs(L * (math.sin(ph + DEG) - math.sin(ph)))
    print(f"{ang:6.1f} {c[1] + BLAT:9.1f} {c[0]:8.1f} {pin_force(ph, WTO):7.1f}"
          f" {step:7.1f}")

lo = math.radians(BAZ["kat_min"])
hi = math.radians(BAZ["kat_max"])
c_lo, c_hi = C(lo), C(hi)
print("-" * 74)
print(f"skok pionowy:  {abs(c_hi[1] - c_lo[1]):.1f} mm")
print(f"wysuw:         {abs(c_hi[0] - c_lo[0]):.1f} mm")
print(f"pozycji:       {n} (co {BLO['kat_step']:.1f} st.)")
print(f"krok:          {abs(c_hi[1] - c_lo[1]) / (n - 1):.1f} mm (srednio)")
fmax = max(pin_force(math.radians(BAZ["kat_min"] + 0.5 * i), WTO)
           for i in range(int((BAZ["kat_max"] - BAZ["kat_min"]) * 2) + 1))
fmax2 = fmax * RECE / WTO
print(f"sila na bolcu: {fmax:.0f} N  /  {fmax2:.0f} N (rece 150 N)")
print(f"bolec Ø{BLO['otwor']}: scinanie "
      f"{fmax2 / (2 * math.pi * (BLO['otwor'] / 2) ** 2):.1f} MPa")
print("=" * 74)
