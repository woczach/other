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
        "hub_y": (-80.0, 80.0),
        "otwor": 12.4,
    },

    # --- baza ---
    "baza": {
        "A": (0.0, -30.0), "B": (135.0, -30.0),
        "kat_min": 26.0, "kat_max": 90.0, "kat_montaz": 58.0,
        "x": (-15.0, 150.0),
        "y": (-90.0, 90.0),
        "sciana": 10.0,          # grubosc scian ramy
        "z": (-47.5, -12.5),     # niska rama: tylko obejma czopow
        "stopka": (-47.5, -37.5), # mostek laczacy sciany (10 mm)
        "sruba_stol": 4.5,
    },

    # --- platforma (wspornik pod deske uzytkownika) ---
    "platforma": {
        "dx": 135.0,
        "x": (-8.0, 167.0),
        "z": (-40.0, 30.0),
        "plyta_x": (167.0, 235.0),       # osobna plyta pod deske
        "plyta_z": (24.0, 30.0),
        "sruby_x": (185.0, 220.0),       # 4 sruby do deski
        "sruby_y": (-50.0, 50.0),
        "sruba_deska": 5.5,
    },

    # --- mocowanie na prowadnicach PK-L-H45-300-B (plasko, u gory) ---
    "slizgi": {
        "y": (61.5, 106.5),       # 45,3 mm szerokosci (plasko)
        "z": (-11.3, 0.0),        # 11,3 mm, bezposrednio pod blatem
        "x": (-103.8, 195.0),     # 300 mm
        "sruba_x": (10.0, 55.0, 100.0, 140.0),  # M4 w listwie
        "listwa_z": (-12.5, -5.7),              # listwa montazowa
        "listwa_y": (63.0, 82.0),
        "pin_y": 84.0,
    },

    # --- blokada: sektor z otworami zintegrowany z tylnym ramieniem A ---
    "blokada": {
        "r_out": 65.0,           # promien zewnetrzny sektora
        "y": (58.0, 76.0),       # sektor zrosniety z bokiem belki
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
