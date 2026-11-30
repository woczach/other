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
        "h": 35.0,           # wysokosc (Z)
        "rc": 9.0,           # promien naroznikow
        "hub_d": 35.0,       # tuleja lozysk = wysokosc belki
        "hub_y": (-76.0, 76.0),   # 4 mm prześwitu do ścian ramy
        "otwor": 12.4,
    },

    # --- baza ---
    "baza": {
        "A": (0.0, -45.3), "B": (135.0, -45.3),
        "kat_min": 26.0, "kat_max": 90.0, "kat_montaz": 58.0,
        "x": (-30.0, 150.0),
        "y": (-90.0, 90.0),
        "sciana": 10.0,          # grubosc scian ramy
        "z": (-65.1, -22.0),     # sciany pod wielka plyta
        "stopka": (-47.5, -37.5), # mostek laczacy sciany (10 mm)
        "sruba_stol": 4.5,
    },

    # --- platforma (wspornik pod deske uzytkownika) ---
    "platforma": {
        "dx": 135.0,
        "x": (-8.0, 167.0),        # dwie sciany + plyta (dolna brama)
        "z": (-20.0, 35.5),        # sciany; gora = wierzch plyty
        "plyta_z": (24.2, 35.5),   # plyta 11,3 mm (9,8 mm nizej niz blat dotad)
        "sciana_y": (76.3, 79.4),  # 3,1 mm - miesci sie miedzy scianami ramy
        "listwa_y": 62.0,          # plyta = listwy 62..79,4 + otwor na ramie
        "otwor_x": (-8.0, 155.0),  # otwor na ramie (przelot)
        "sruby": 140.0,            # kwadrat 140 x 140 do blatu
        "sruba_deska": 5.5,        # M5 od spodu
        "podfrez": 11.0,
        "podfrez_h": 2.75,
    },

    # --- mocowanie na prowadnicach PK-L-H45-300-B (plasko, u gory) ---
    "slizgi": {
        "y": (61.5, 106.5),       # 45,3 mm szerokosci (plasko)
        "z": (-11.3, 0.0),        # 11,3 mm, bezposrednio pod blatem
        "x": (-103.8, 195.0),     # 300 mm
        "sruba_x": (10.0, 55.0, 100.0, 140.0),  # M4 w listwie
        "sruba_y": 85.0,                        # M4 (5 mm od krawedzi)
        "pin_y": 84.0,
    },

    # --- blokada: sektor z otworami zintegrowany z tylnym ramieniem A ---
    "blokada": {
        "r_out": 65.0,           # promien zewnetrzny sektora
        "y": (58.0, 76.0),       # sektor rowno z koncem tulei
        "otwor": 6.0,            # otwory indeksujace
        "r_holes": 60.0,
        "liczba": 9,
        "kat_start": -32.0,      # 9 otworow co 8 st., srodkowy na osi ramienia
        "kat_step": 8.0,
        "sektor": (-35.0, 35.0), # plyta symetryczna wzgledem osi ramienia
        "pin_kat": -58.0,        # kierunek bolca od czopa A
        "pin_baza": "A",
    },
}
