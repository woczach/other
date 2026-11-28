#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parametry modelu 3D - edytuj tutaj, potem uruchom buduj.py."""

P = {
    "lozysko": {
        "d": 12.0, "D": 21.0, "B": 5.0,
        "luz": 0.15, "zapas": 0.4, "liczba": 10,
    },
    "ramie": {
        "L": 140.0, "W": 34.0, "H": 34.0,
        "tf": 6.0, "tw": 6.0,
        "boss_r": 17.0, "otwor": 12.4,
    },
    "baza": {
        "A": (0.0, -45.0), "B": (90.0, -45.0),
        "rozstaw_ramion": 440.0,          # odstep miedzy osiami ramion (Y)
        "kat_min": 18.0, "kat_max": 74.0, "kat_montaz": 46.0,
        "sciana": (192.0, 202.0),
        "boss": (182.0, 192.0),
        "x": (-15.0, 105.0),
        "dol": -62.0, "gora": -8.0,
        "stopka": (158.0, 202.0, -8.0, 0.0),
        "sruba_stol": 4.5,
    },
    "platforma": {
        "dx": 90.0,
        "sciana": (243.0, 249.0),
        "boss": (249.0, 259.0),
        "x": (-5.0, 160.0),
        "dol": -30.0, "gora": 6.0,
        "reling": -22.0,
        "pion": (183.0, 200.0),
        "blat_y": 400.0, "blat_x": 170.0, "blat_t": 4.0,
        "segmenty": [133.0, 134.0, 133.0],
        "zebro": (3.0, 12.0),
    },
    "blokada": {
        "dzwignia": (50.0, 95.0),     # x', y' punktu E na ramieniu
        "korbowod": 110.0,
        "z": (-100.0, -90.0),         # listwa
        "y": (258.0, 284.0),          # listwa
        "dlugosc": 160.0,
        "otwor": 6.0, "podzialka": 10.0, "otworow": 11,
        "otwor_bolca": 90.0,          # lokalne x otworu pod bolec
        "z_zaczep": -95.0,            # os korbowodu przy listwie
        "prowadnica_x0": -195.0,
        "prowadnica_dl": 245.0,
    },
}
