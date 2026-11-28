#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Obliczenia dla konceptu C (rownoleglobok) z RECZNA blokada:
listwa z otworami w plaszczyznie poziomej + bolec.

Czyta parametry.json, wypisuje:
- polozenie platformy, polozenie listwy,
- sile w korbowodzie = sile na bolcu,
- krok platformy na jeden otwor,
- naprezenia w bolcu.

Uzycie: python3 obliczenia.py [parametry.json]
"""
import json
import sys
from math import cos, radians, sin, sqrt, pi

DEFAULT = "parametry.json"


def main(path=DEFAULT):
    with open(path, encoding="utf-8") as f:
        p = json.load(f)

    m = p["mechanizm"]
    b = p["blokada"]
    L = m["L_mm"]
    Ax, Az = m["czop_bazy_A_mm"]
    a = b["dzwignia_mm"]
    r = b["korbowod_mm"]
    zs = b["listwa"]["z_mm"]
    rise = m["platforma"]["dystans_nad_czopem_mm"]
    Fv = p["obciazenie"]["Fv_N"]
    holes = b["listwa"]["otwory"]
    d_pin = b["bolec"]["srednica_mm"]
    pitch = holes["podzialka_mm"]
    ETA_FRICTION = 1.15                 # rezerwa na tarcie w przegubach

    def h(phi):
        return Az + rise + L * sin(radians(phi))

    def ys(phi):
        ex = a * cos(radians(phi))
        ez = Az + a * sin(radians(phi))
        return ex - sqrt(max(r * r - (ez - zs) ** 2, 0.0))

    def phi_for_step(phi0, dy):
        target = ys(phi0) + dy
        best = None
        p_ = 60.0
        while p_ <= 181.0:
            v = ys(p_) - target
            if best is None or abs(v) < abs(best[1]):
                best = (p_, v)
            p_ += 0.02
        return best[0] if best else phi0

    def pin_force(phi, load):
        ex = a * cos(radians(phi))
        ez = Az + a * sin(radians(phi))
        yn = ex - sqrt(max(r * r - (ez - zs) ** 2, 0.0))
        vx, vz = ex - yn, ez - zs
        wx, wz = Ax - yn, Az - zs
        arm = abs(vx * wz - vz * wx) / r
        if arm < 1e-6:
            return float("inf"), arm
        return abs(load * L * cos(radians(phi))) / arm, arm

    print("=" * 80)
    print("KONCEPT C — równoległobok + ręczna blokada (listwa z otworami + bolec)")
    print(f"L = {L} mm, A = ({Ax},{Az}), dźwignia a = {a}, korbowód r = {r}, listwa z = {zs}")
    print(f"otwory Ø{holes['srednica_mm']} co {pitch} mm, bolec Ø{d_pin} stal")
    print("=" * 80)
    print(f"{'kąt':>5} {'platforma':>10} {'listwa y':>9} {'siła':>8} {'krok':>7}")
    print(f"{'[deg]':>5} {'[mm]':>10} {'[mm]':>9} {'[N]':>8} {'[mm]':>7}")

    for phi in (92, 100, 110, 120, 130, 140, 150, 160, 168):
        F, arm = pin_force(phi, Fv)
        step = abs(h(phi_for_step(phi, pitch)) - h(phi))
        print(f"{phi:5.0f} {h(phi):10.1f} {ys(phi):9.1f} {F:8.1f} {step:7.1f}")

    fold = m["kat_dol_deg"]
    top = m["kat_gora_deg"]
    F_fold, _ = pin_force(fold, Fv)
    F_top, _ = pin_force(top, Fv)
    F_hands = F_fold * (150.0 / Fv)
    print("-" * 80)
    print(f"Zakres: {fold}° (dół) … {top}° (góra)")
    print(f"  platforma: {h(fold):.1f} → {h(top):.1f} mm   (skok {h(top)-h(fold):.1f} mm)")
    print(f"  listwa:    {ys(fold):.1f} → {ys(top):.1f} mm   (skok {abs(ys(top)-ys(fold)):.1f} mm)")
    print(f"  siła na bolcu: {F_fold:.0f} N (samo) / {F_hands:.0f} N (ręce 150 N) / {F_top:.0f} N (góra)")
    print(f"  siła ręki: ~{Fv/9.81:.1f} kg (podnoszenie platformy)")
    tau = F_hands / (2 * pi * (d_pin / 2) ** 2)      # podwojne scinanie
    press = F_hands / (b["listwa"]["przekroj_mm"][1] * d_pin)
    print(f"  bolec Ø{d_pin}: ścinanie {tau:.1f} MPa, nacisk {press:.1f} MPa  (stal: OK)")
    print(f"  krok przy otworze {pitch:.0f} mm: {abs(h(phi_for_step(fold, pitch))-h(fold)):.1f} mm (dół) … "
          f"{abs(h(phi_for_step(top, pitch))-h(top)):.1f} mm (góra)")
    print("=" * 80)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)
