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
        "kat_min": 26.0, "kat_max": 74.0, "kat_montaz": 46.57,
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

    # --- blokada: sektor z otworami zintegrowany z tylnym ramieniem A ---
    "blokada": {
        "r_out": 68.0,           # promien zewnetrzny sektora
        "y": (62.0, 76.0),       # grubosc sektora
        "otwor": 6.0,            # otwory indeksujace
        "r_holes": 60.0,
        "liczba": 8,
        "kat_start": 24.0,       # lokalny kat 1. otworu (dla 26 st.)
        "kat_step": 6.857,
        "sektor": (21.0, 75.0),  # zakres kata plyty
        "pin_kat": -2.0,         # kierunek bolca od czopa A
        "pin_baza": "A",
    },
}
