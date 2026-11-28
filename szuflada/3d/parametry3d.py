#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parametry modelu 3D - edytuj tutaj, potem uruchom buduj.py."""

P = {
    "lozysko": {
        "d": 12.0, "D": 21.0, "B": 5.0,
        "luz": 0.15, "zapas": 0.4, "liczba": 10,
    },

    # --- ramie: pelny, zaokraglony profil (bez X) ---
    "ramie": {
        "L": 122.0,          # czop-czop (174+56 musi byc <=180)
        "w": 120.0,          # szerokosc (Y)
        "h": 56.0,           # wysokosc (Z)
        "rc": 14.0,          # promien naroznikow
        "hub_d": 56.0,       # tuleja lozysk = wysokosc belki
        "hub_y": (-80.0, 80.0),
        "otwor": 12.4,
    },

    # --- baza ---
    "baza": {
        "A": (0.0, -70.0), "B": (135.0, -70.0),
        "kat_min": 26.0, "kat_max": 74.0, "kat_montaz": 50.0,
        "x": (-15.0, 150.0),
        "y": (-88.0, 88.0),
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
