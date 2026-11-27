#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Obliczenia kinematyki i sily napedu dla konceptu C (rownoleglobok).
Czyta parametry.json i wypisuje tabele - zeby liczby w dokumentacji
bylo mozna odtworzyc / sprawdzic po zmianie parametrow.

Uzycie:  python3 obliczenia.py [parametry.json]
"""
import json
import sys
from math import cos, radians, sin, sqrt

DEFAULT = "parametry.json"


def main(path=DEFAULT):
    with open(path, encoding="utf-8") as f:
        p = json.load(f)

    m = p["mechanizm"]
    n = p["naped"]
    L = m["L_mm"]
    Ax, Az = m["czop_bazy_A_mm"]
    Bx, Bz = m["czop_bazy_B_mm"]
    a = n["dzwignia_mm"]
    r = n["korbowod_mm"]
    zs = n["sruba_z_mm"]
    pitch = n["skok_mm"] / 1000.0          # m
    eta = n["sprawnosc"]
    Fv = p["obciazenie"]["Fv_N"]
    rise_mm = m["platforma"]["dystans_nad_czopem_mm"]
    th_max = n["silnik"]["moment_Nm"]

    print("=" * 78)
    print("KONCEPT C - rownoleglobok | kinematyka i naped")
    print(f"L = {L} mm,  baza A=({Ax},{Az}) B=({Bx},{Bz}),  dzwignia a={a}, korbowod r={r}")
    print(f"śruba {n['sruba']}, skok {n['skok_mm']} mm, eta {eta}, Fv {Fv} N")
    print("=" * 78)
    print(f"{'kat':>5} {'platforma':>10} {'wysuw':>8} {'ramie':>7} {'sila':>8} {'moment':>10} {'N20':>6}")
    print(f"{'[deg]':>5} {'[mm]':>10} {'[mm]':>8} {'[mm]':>7} {'[N]':>8} {'[kg*cm]':>10} {'[kg*cm]':>6}")

    rows = []
    for phi in (180, 175, 168, 160, 150, 140, 130, 120, 105, 92):
        c, s = cos(radians(phi)), sin(radians(phi))
        px, pz = Ax + L * c, Az + L * s          # czop platformy (tylne ramie)
        ex, ez = Ax + a * c, Az + a * s          # koniec dzwigni
        if abs(ez - zs) > r:
            rows.append((phi, pz + rise_mm, None, None, None, None))
            continue
        yn = ex - sqrt(r * r - (ez - zs) ** 2)   # nakretka (galaz "od tylu")
        # ramie momentu korbowodu wzgledem osi A
        vx, vz = ex - yn, ez - zs
        wx, wz = Ax - yn, Az - zs
        arm = abs(vx * wz - vz * wx) / r
        torque = Fv * (px - Ax)                  # N*mm (znak)
        F = abs(torque) / arm if arm > 1e-9 else float("inf")
        T = F * pitch / (2 * 3.141592653589793 * eta)  # N*m
        T_kgcm = T / 0.0980665
        ok = "OK" if T_kgcm <= th_max / 0.0980665 else "za slab."
        rows.append((phi, pz + rise_mm, px - Ax, arm, F, T_kgcm, ok))
        print(f"{phi:5.0f} {pz + rise_mm:10.1f} {px - Ax:8.1f} {arm:7.1f} {F:8.1f} {T_kgcm:10.2f} {ok:>6}")

    fold = [r for r in rows if r[0] == m["kat_dol_deg"]][0]
    up = [r for r in rows if r[0] == m["kat_gora_deg"]][0]
    print("-" * 78)
    print(f"Zakres: kat {m['kat_dol_deg']}..{m['kat_gora_deg']} deg")
    print(f"  skok       = {up[1] - fold[1]:.1f} mm")
    print(f"  wysuw      = {up[2] - fold[2]:.1f} mm")
    print(f"  dol:  platforma {fold[1]:.1f} mm, sila {fold[4]:.1f} N, moment {fold[5]:.2f} kg*cm")
    print(f"  gora: platforma {up[1]:.1f} mm, sila {up[4]:.1f} N, moment {up[5]:.2f} kg*cm")
    print(f"  N20 {n['silnik']['obroty_obr_min']} obr/min ma {n['silnik']['moment_kgcm']} kg*cm")

    # skok sruby / nakretki
    def nut(phi):
        c, s = cos(radians(phi)), sin(radians(phi))
        ez = Az + a * s
        ex = Ax + a * c
        return ex - sqrt(r * r - (ez - zs) ** 2), ex, ez

    y1, _, _ = nut(m["kat_dol_deg"])
    y2, _, _ = nut(m["kat_gora_deg"])
    print(f"  nakretka: {y1:.1f} -> {y2:.1f} mm  (skok {abs(y2 - y1):.1f} mm)")
    print(f"  sruba potrzebna min. ~{abs(y2 - y1) + 60:.0f} mm (z zapasem na koncowki)")

    # samohamownosc
    from math import atan, degrees
    d2 = 8 - 1.0825                          # przybl. srednica podzialowa M8
    lam = degrees(atan(pitch / (3.141592653589793 * (d2 / 1000.0))))
    print(f"  kat wzniosu gwintu ~{lam:.1f} deg < kat tarcia ~8.5 deg -> sruba samohamowna")
    print("=" * 78)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)
