#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parametry modelu 3D - edytuj tutaj, potem uruchom buduj.py."""

P = {
    "lozysko": {
        "d": 12.0, "D": 21.0, "B": 5.0,
        "luz": 0.15, "zapas": 0.4, "liczba": 10,
    },

    # --- ramie: jeden profil X na cale ogniwo ---
    "ramie": {
        "L": 140.0,          # czop-czop
        "X": 120.0,          # gabaryt X w Y
        "Xz": 56.0,          # gabaryt X w Z (musi byc < rozstaw*sin(kat_min))
        "bar": 16.0,         # grubosc preta X
        "bar_len": 120.0,    # dlugosc preta
        "bar_kat": 20.0,     # kat preta wzgledem Y
        "hub_d": 34.0,       # tuleja lozysk
        "hub_y": (-60.0, 80.0),   # tuleja: -60..+80 (z lewej 60, z prawej 80)
        "otwor": 12.4,
    },

    # --- baza ---
    "baza": {
        "A": (0.0, -70.0), "B": (135.0, -70.0),
        "kat_min": 26.0, "kat_max": 74.0, "kat_montaz": 50.0,
        "x": (-15.0, 150.0),
        "y": (-68.0, 88.0),
        "z": (-87.0, 0.0),
        "stopka": (-8.0, 0.0),
        "sruba_stol": 4.5,
    },

    # --- platforma (wspornik pod deske uzytkownika) ---
    "platforma": {
        "dx": 135.0,
        "x": (-8.0, 167.0),
        "z": (-40.0, 70.0),
        "plyta_x": (167.0, 235.0),       # osobna plyta pod deske
        "plyta_z": (64.0, 70.0),
        "sruby_x": (185.0, 220.0),       # 4 sruby do deski
        "sruby_y": (-50.0, 50.0),
        "sruba_deska": 5.5,
    },

    # --- blokada ---
    "blokada": {
        "dzwignia": 95.0,                # promien ramienia dzwigni
        "korbowod": 110.0,
        "z": (-100.0, -90.0),
        "y": (95.0, 121.0),
        "dlugosc": 140.0,
        "otwor": 6.0, "podzialka": 10.0, "otworow": 8,
        "otwor_bolca": 75.0,
        "z_zaczep": -95.0,
        "prowadnica_x0": -220.0,
        "prowadnica_dl": 230.0,
        "prowadnica_split": -115.0,
    },
}
