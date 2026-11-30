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
        "A": (0.0, -70.0), "B": (135.0, -70.0),
        "kat_min": 26.0, "kat_max": 90.0, "kat_montaz": 58.0,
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

    # --- mocowanie na prowadnicach PK-L-H45-300-B (na sztorc) ---
    "slizgi": {
        "y": (88.0, 99.3),        # prowadnica 11,3 mm (na sztorc)
        "z": (-50.3, -5.0),       # wysokosc 45,3 mm, 5 mm pod blatem
        "x": (-103.8, 195.0),     # dlugosc 300 mm
        "wsp_x": (-20.0, 145.0),  # katownik do blatu (165 mm)
        "wsp_y": (99.3, 107.3),   # plyta katownika (8 mm)
        "flans_y": (95.0, 115.0), # stopka katownika
        "flans_z": (-5.0, 0.0),
        "sruba_x": (5.0, 67.5, 130.0),
        "m4": 4.5, "m4_w": 3.6, "drewno": 4.5,
    },

    # --- blokada: sektor z otworami zintegrowany z tylnym ramieniem A ---
    "blokada": {
        "r_out": 68.0,           # promien zewnetrzny sektora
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
