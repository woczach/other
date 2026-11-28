#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kolory i przezroczystosc w GUI FreeCAD.
Uruchom jako makro, gdy otwarty jest podnosnik_klawiatury.FCStd.
(W trybie headless FreeCAD nie zapisuje kolorow, stad ten skrypt.)
"""

import FreeCAD

COL = {
    "Rama": (0.55, 0.60, 0.66),
    "Ramie": (0.75, 0.62, 0.38),
    "Blat": (0.86, 0.80, 0.66),
    "Wspornik": (0.62, 0.70, 0.78),
    "Lacznik": (0.70, 0.70, 0.72),
    "Dzwignia": (0.85, 0.45, 0.30),
    "Korbowod": (0.85, 0.45, 0.30),
    "Listwa": (0.72, 0.72, 0.72),
    "Prowadnica": (0.62, 0.70, 0.78),
    "Bolec": (0.80, 0.20, 0.20),
    "Sprezyna": (0.75, 0.75, 0.80),
    "Lozysko": (0.85, 0.85, 0.88),
    "Os": (0.55, 0.55, 0.58),
}

doc = FreeCAD.ActiveDocument
if doc is None:
    raise SystemExit("Otworz najpierw podnosnik_klawiatury.FCStd")

for obj in doc.Objects:
    if obj.ViewObject is None or not hasattr(obj.ViewObject, "ShapeColor"):
        continue
    for prefix, rgb in COL.items():
        if obj.Name.startswith(prefix):
            obj.ViewObject.ShapeColor = rgb + (1.0,)
            obj.ViewObject.LineColor = (0.15, 0.15, 0.15, 1.0)
            break

FreeCADGui = None
try:
    import FreeCADGui
except ImportError:
    pass
if FreeCADGui is not None:
    FreeCADGui.activeDocument().activeView().viewIsometric()
    FreeCADGui.SendMsgToActiveView("ViewFit")
print("kolory ustawione")
