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
        # inserty M4 w gornej plycie (od gory), mierzone od PRZEDNIEJ krawedzi
        "insert_x": (19.0, 99.0, 115.0),    # 131 / 51 / 35 od przodu
        "insert_y": 65.0,                   # 25 mm od bocznej krawedzi
        "insert_d": 6.2,                    # otwor pod insert M4
        "insert_gleb": 7.5,
        # zabezpieczenie walka: plytka na zewnetrznej scianie, 2 x M3
        # wielka plytka na calej zewnetrznej scianie, 2 x M3 na kazdy czop
        # (16 mm od osi = 10 mm od powierzchni walka)
        "keeper": {"t": 4.0, "x": 16.0, "d3": 3.4, "d": 4.2, "gleb": 5.7},
        "sworzen": 180.0,        # pret Ø12, obciety na rowno ze scianami
    },

    # --- platforma (wspornik pod deske uzytkownika) ---
    "platforma": {
        "dx": 135.0,
        "x": (-30.0, 150.0),       # lustro ramy: 180 mm
        "y": (-90.0, 90.0),
        "sciana": 10.0,            # sciany jak w ramie
        "z": (-23.0, 19.8),        # sciany (gora 19,8 nad czopem)
        "plyta_z": (-33.8, -22.5), # plyta 11,3 mm na dole, 5 mm pod tulejami
        "sruby": 130.0,            # kwadrat zewnetrzny (25 mm od krawedzi)
        "sruby2": 100.0,           # kwadrat wewnetrzny - na przekatnych 130
        "insert_d": 6.2,           # gniazda pod inserty M4 (od spodu)
        "insert_gleb": 7.5,
        # zabezpieczenie walka: plytka na zewnetrznej scianie, 2 x M3
        # wielka plytka na calej zewnetrznej scianie, 2 x M3 na kazdy czop
        # (16 mm od osi = 10 mm od powierzchni walka)
        "keeper": {"t": 4.0, "x": 16.0, "d3": 3.4, "d": 4.2, "gleb": 5.7},
        "sworzen": 180.0,        # pret Ø12, obciety na rowno ze scianami
    },

    # --- mocowanie na prowadnicach PK-L-H45-300-B (plasko, u gory) ---
    "slizgi": {
        "y": (61.5, 106.5),       # 45,3 mm szerokosci (plasko)
        "z": (-11.3, 0.0),        # 11,3 mm, bezposrednio pod blatem
        "x": (-103.8, 195.0),     # 300 mm
        "pin_y": 84.0,
    },

    # --- blokada: sektor z otworami zintegrowany z tylnym ramieniem A ---
    "blokada": {
        "r_out": 68.0,           # promien zewnetrzny sektora (grubszy)
        "y": (58.0, 76.0),       # sektor rowno z koncem tulei
        "otwor": 10.0,           # otwory indeksujace - grube
        "r_holes": 60.0,
        "liczba": 5,
        "kat_start": -32.0,      # 5 otworow co 16 st., srodkowy na osi ramienia
        "kat_step": 16.0,
        "sektor": (-40.0, 40.0), # plyta symetryczna wzgledem osi ramienia
        "pin_kat": -58.0,        # kierunek bolca od czopa A
        "pin_baza": "A",
    },
}
