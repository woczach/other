#!/usr/bin/env python3
"""
Obudowa "back-to-back" - JEDEN korpus, montaż płytek W KORPUSIE.

  KORPUS:
    - komora NodeMCU (przód),
    - komora czujników (tył),
    - podwójna ścianka 2,5 + 10 + 2,5 mm,
    - słupki montażowe w korpusie (przekrój diamentu - druk bez podpór),
    - przepust kablowy Ø12 przez podwójną ściankę + gniazda na przelotkę.

  POKRYWA_PRZOD: grill.
  POKRYWA_TYL:   siatka wentylacyjna.

Korpus drukuj na bocznej ścianie (np. lewej), 100 mm wysokości, z brimem.
Diamentowe słupki są zaprojektowane pod taką orientację - nie wymagają podpór.
Pokrywy drukuj zewnętrzną stroną do stołu.

Uruchomienie:
  freecadcmd build_sensor_enclosure.py
"""

import os
import FreeCAD as App
import Part
from FreeCAD import Vector

P = {
    "W": 100.0, "H": 66.0,
    "wall": 2.5,
    "front_y": 29.5, "back_y": -29.5,
    "plate_front_y0": 5.0, "plate_front_y1": 7.5,
    "plate_back_y0": -5.0, "plate_back_y1": -7.5,
    "cavity_y0": -5.0, "cavity_y1": 5.0,
    "cover_t": 3.0,
    "cover_front_y0": 29.5, "cover_front_y1": 32.5,
    "cover_back_y0": -32.5, "cover_back_y1": -29.5,

    # śruby pokryw -> inserty w płytach podwójnej ścianki
    "cover_screw_xz": [(-45.0, 5.0), (45.0, 5.0), (-45.0, 61.0), (45.0, 61.0)],
    "cover_screw_d": 3.4,
    "cover_cbore_d": 6.2,
    "cover_cbore_depth": 2.0,
    "body_insert_d": 4.2,
    "body_insert_depth": 5.0,

    # przepust kablowy przez podwójną ściankę
    "cable_x": -26.0,
    "cable_z": 16.0,
    "cable_w": 20.0,
    "cable_h": 20.0,
    "grommet_w": 26.0,
    "grommet_h": 26.0,
    "grommet_depth": 1.5,

    # otwory w bocznych ściankach
    "front_side_y": [10.0, 25.0], "back_side_y": [-10.0, -25.0],
    "side_z": [22.0, 44.0], "side_vent_d": 4.5,

    # USB w prawym boku
    "usb_y0": 19.5, "usb_y1": 25.5,
    "usb_z0": 29.5, "usb_z1": 36.5,

    # NodeMCU - słupki w korpusie, płytka na Y=17.5
    "nodemcu_L": 57.0, "nodemcu_W": 30.4, "nodemcu_t": 1.6,
    "nodemcu_cx": 15.5, "nodemcu_cz": 33.0,
    "nodemcu_y": 17.5,
    "nodemcu_hole_L": 52.2, "nodemcu_hole_W": 25.6,
    "nodemcu_post_d": 8.0,
    "nodemcu_insert_d": 4.2,
    "nodemcu_insert_depth": 5.0,

    # CCS811 - słupki w korpusie, płytka na Y=-17.5
    "ccs_L": 31.0, "ccs_W": 22.0, "ccs_t": 1.0,
    "ccs_cx": 10.5, "ccs_cz": 33.0,
    "ccs_y": -17.5,
    "ccs_hole_dx": 25.0, "ccs_hole_dy": 16.56,
    "ccs_post_d": 6.0,
    "ccs_pilot_d": 2.5,

    # AHT20/BMP280 - słupki w korpusie
    "aht_L": 15.0, "aht_W": 15.0, "aht_t": 1.6,
    "aht_cx": -20.5, "aht_cz": 33.0,
    "aht_y": -17.5,
    "aht_hole_pitch": 11.57,
    "aht_post_d": 4.0,
    "aht_pilot_d": 1.8,

    # grill / siatka
    "grille_x0": -15.0, "grille_x1": 38.0,
    "grille_z0": 20.0, "grille_z1": 46.0,
    "grille_bars_x": [-5.0, 5.0, 15.0, 25.0],
    "grille_bar_w": 3.0,
    "back_vent_x": [-35, -25, -15, -5, 5, 15, 25, 35],
    "back_vent_z": [22.0, 30.0, 37.0, 44.0],
    "back_vent_d": 5.0,
}


def box(x, y, z, dx, dy, dz):
    return Part.makeBox(dx, dy, dz, Vector(x, y, z))


def cyl_x(x0, x1, y, z, d):
    return Part.makeCylinder(d / 2.0, x1 - x0, Vector(x0, y, z), Vector(1, 0, 0))


def cyl_y(y0, y1, x, z, d):
    return Part.makeCylinder(d / 2.0, y1 - y0, Vector(x, y0, z), Vector(0, 1, 0))


def diamond_post(y0, y1, x, z, d):
    """Słupek o przekroju kwadratu obróconego o 45° (diament).

    Dolny wierzchołek jest skierowany w -Z. Przy druku korpusu na bocznej
    ścianie (kierunek druku X) ścianki pod 45° nie wymagają podpór.
    """
    r = d / 2.0
    pts = [
        Vector(x, y0, z - r),
        Vector(x + r, y0, z),
        Vector(x, y0, z + r),
        Vector(x - r, y0, z),
        Vector(x, y0, z - r),
    ]
    face = Part.Face(Part.makePolygon(pts))
    return face.extrude(Vector(0, y1 - y0, 0))


def make_body():
    body = box(-P["W"] / 2, P["back_y"], 0.0,
               P["W"], P["front_y"] - P["back_y"], P["H"])

    front_cavity = box(-P["W"] / 2 + P["wall"], P["plate_front_y1"], P["wall"],
                       P["W"] - 2 * P["wall"],
                       P["front_y"] + 1.0 - P["plate_front_y1"],
                       P["H"] - 2 * P["wall"])
    back_cavity = box(-P["W"] / 2 + P["wall"], P["back_y"] - 1.0, P["wall"],
                      P["W"] - 2 * P["wall"],
                      P["plate_back_y1"] - (P["back_y"] - 1.0),
                      P["H"] - 2 * P["wall"])
    cavity = box(-P["W"] / 2 + P["wall"], P["cavity_y0"], P["wall"],
                 P["W"] - 2 * P["wall"],
                 P["cavity_y1"] - P["cavity_y0"],
                 P["H"] - 2 * P["wall"])
    body = body.cut(Part.makeCompound([front_cavity, back_cavity, cavity]))

    # --- słupki w korpusie ---
    posts = []
    # NodeMCU (przód, w stronę +Y)
    for sx in (-1, 1):
        for sz in (-1, 1):
            x = P["nodemcu_cx"] + sx * P["nodemcu_hole_L"] / 2.0
            z = P["nodemcu_cz"] + sz * P["nodemcu_hole_W"] / 2.0
            posts.append(diamond_post(P["plate_front_y1"], P["nodemcu_y"],
                                      x, z, P["nodemcu_post_d"]))
    # CCS811 (tył, w stronę -Y)
    ccs_hx0 = P["ccs_cx"] - P["ccs_hole_dx"] / 2.0
    ccs_hx1 = P["ccs_cx"] + P["ccs_hole_dx"] / 2.0
    ccs_hz = P["ccs_hole_dy"] / 2.0
    for x in (ccs_hx0, ccs_hx1):
        for z in (P["ccs_cz"] - ccs_hz, P["ccs_cz"] + ccs_hz):
            posts.append(diamond_post(P["ccs_y"], P["plate_back_y1"],
                                      x, z, P["ccs_post_d"]))
    # AHT20 (tył)
    for sx in (-1, 1):
        x = P["aht_cx"] + sx * P["aht_hole_pitch"] / 2.0
        posts.append(diamond_post(P["aht_y"], P["plate_back_y1"],
                                  x, P["aht_cz"], P["aht_post_d"]))
    # inserty pokryw w narożnikach korpusu
    for x, z in P["cover_screw_xz"]:
        posts.append(diamond_post(P["plate_front_y1"], P["front_y"],
                                  x, z, 8.0))
        posts.append(diamond_post(P["back_y"], P["plate_back_y1"],
                                  x, z, 8.0))
    body = body.fuse(posts)

    tools = []
    # inserty pokryw w narożnych słupkach
    for x, z in P["cover_screw_xz"]:
        tools.append(cyl_y(P["front_y"] - 5.0, P["front_y"] + 0.1,
                           x, z, P["body_insert_d"]))
        tools.append(cyl_y(P["back_y"] - 0.1, P["back_y"] + 5.0,
                           x, z, P["body_insert_d"]))
    # inserty / piloty w słupkach
    for sx in (-1, 1):
        for sz in (-1, 1):
            x = P["nodemcu_cx"] + sx * P["nodemcu_hole_L"] / 2.0
            z = P["nodemcu_cz"] + sz * P["nodemcu_hole_W"] / 2.0
            tools.append(cyl_y(P["nodemcu_y"] - P["nodemcu_insert_depth"],
                               P["nodemcu_y"] + 0.1,
                               x, z, P["nodemcu_insert_d"]))
    for x in (ccs_hx0, ccs_hx1):
        for z in (P["ccs_cz"] - ccs_hz, P["ccs_cz"] + ccs_hz):
            tools.append(cyl_y(P["ccs_y"] - 0.1,
                               P["ccs_y"] + 5.0, x, z, P["ccs_pilot_d"]))
    for sx in (-1, 1):
        x = P["aht_cx"] + sx * P["aht_hole_pitch"] / 2.0
        tools.append(cyl_y(P["aht_y"] - 0.1,
                           P["aht_y"] + 5.0, x, P["aht_cz"],
                           P["aht_pilot_d"]))

    # --- przepust kablowy: kwadratowy tunel 20 x 20 + gniazda 26 x 26 ---
    tools.append(box(P["cable_x"] - P["cable_w"] / 2.0,
                     P["plate_back_y1"] - 1.0,
                     P["cable_z"] - P["cable_h"] / 2.0,
                     P["cable_w"],
                     (P["plate_front_y1"] - P["plate_back_y1"]) + 2.0,
                     P["cable_h"]))
    # gniazdo od strony komory przedniej
    tools.append(box(P["cable_x"] - P["grommet_w"] / 2.0,
                     P["plate_front_y1"] - P["grommet_depth"],
                     P["cable_z"] - P["grommet_h"] / 2.0,
                     P["grommet_w"], P["grommet_depth"] + 0.1,
                     P["grommet_h"]))
    # gniazdo od strony komory tylnej
    tools.append(box(P["cable_x"] - P["grommet_w"] / 2.0,
                     P["plate_back_y1"] - 0.1,
                     P["cable_z"] - P["grommet_h"] / 2.0,
                     P["grommet_w"], P["grommet_depth"] + 0.1,
                     P["grommet_h"]))

    # otwory w bocznych ściankach
    for y in P["front_side_y"] + P["back_side_y"]:
        for z in P["side_z"]:
            tools.append(cyl_x(-P["W"] / 2 - 1.0, -P["W"] / 2 + P["wall"] + 1.0,
                               y, z, P["side_vent_d"]))
            tools.append(cyl_x(P["W"] / 2 - P["wall"] - 1.0, P["W"] / 2 + 1.0,
                               y, z, P["side_vent_d"]))
    # USB
    tools.append(box(P["W"] / 2 - P["wall"] - 1.0, P["usb_y0"], P["usb_z0"],
                     P["wall"] + 2.0, P["usb_y1"] - P["usb_y0"],
                     P["usb_z1"] - P["usb_z0"]))
    body = body.cut(Part.makeCompound(tools))
    return body


def make_front_cover():
    cover = box(-P["W"] / 2, P["cover_front_y0"], 0.0,
                P["W"], P["cover_t"], P["H"])
    cover = cover.cut(box(P["grille_x0"], P["cover_front_y0"] - 1.0,
                          P["grille_z0"],
                          P["grille_x1"] - P["grille_x0"],
                          P["cover_t"] + 2.0,
                          P["grille_z1"] - P["grille_z0"]))
    for x in P["grille_bars_x"]:
        cover = cover.fuse(box(x, P["cover_front_y0"], P["grille_z0"],
                               P["grille_bar_w"], P["cover_t"],
                               P["grille_z1"] - P["grille_z0"]))
    tools = []
    for x, z in P["cover_screw_xz"]:
        tools.append(cyl_y(P["cover_front_y0"] - 1.0,
                           P["cover_front_y1"] + 1.0, x, z,
                           P["cover_screw_d"]))
        tools.append(cyl_y(P["cover_front_y1"] - P["cover_cbore_depth"],
                           P["cover_front_y1"] + 0.1, x, z,
                           P["cover_cbore_d"]))
    cover = cover.cut(Part.makeCompound(tools))
    return cover


def make_back_cover():
    cover = box(-P["W"] / 2, P["cover_back_y0"], 0.0,
                P["W"], P["cover_t"], P["H"])
    tools = []
    for x in P["back_vent_x"]:
        for z in P["back_vent_z"]:
            tools.append(cyl_y(P["cover_back_y0"] - 1.0,
                               P["cover_back_y1"] + 1.0, x, z,
                               P["back_vent_d"]))
    for x, z in P["cover_screw_xz"]:
        tools.append(cyl_y(P["cover_back_y0"] - 1.0,
                           P["cover_back_y1"] + 1.0, x, z,
                           P["cover_screw_d"]))
        tools.append(cyl_y(P["cover_back_y0"] - 0.1,
                           P["cover_back_y0"] + P["cover_cbore_depth"],
                           x, z, P["cover_cbore_d"]))
    cover = cover.cut(Part.makeCompound(tools))
    return cover


def add_feature(doc, name, shape, color=None, label=None):
    obj = doc.addObject("Part::Feature", name)
    obj.Shape = shape
    if label:
        obj.Label = label
    if color is not None and getattr(obj, "ViewObject", None) is not None:
        obj.ViewObject.ShapeColor = color
    return obj


def make_references(doc):
    refs = []
    bx = P["nodemcu_cx"] - P["nodemcu_L"] / 2.0
    bz = P["nodemcu_cz"] - P["nodemcu_W"] / 2.0
    by = P["nodemcu_y"]
    refs.append(add_feature(doc, "REF_NodeMCU_PCB",
                            box(bx, by, bz, P["nodemcu_L"], P["nodemcu_t"],
                                P["nodemcu_W"]),
                            (0.10, 0.55, 0.20), "NodeMCU v3 PCB"))
    refs.append(add_feature(doc, "REF_NodeMCU_ESP",
                            box(bx + 0.5, by + P["nodemcu_t"], 25.0,
                                24.0, 3.0, 16.0),
                            (0.75, 0.75, 0.78), "ESP-12"))
    refs.append(add_feature(doc, "REF_NodeMCU_USB",
                            box(bx + P["nodemcu_L"] - 3.0,
                                by + 1.0, 29.0, 5.0, 4.0, 8.0),
                            (0.9, 0.9, 0.9), "micro-USB"))

    ccs_x = P["ccs_cx"] - P["ccs_L"] / 2.0
    ccs_z = P["ccs_cz"] - P["ccs_W"] / 2.0
    ccs_y = P["ccs_y"]
    refs.append(add_feature(doc, "REF_CCS811_PCB",
                            box(ccs_x, ccs_y - P["ccs_t"], ccs_z,
                                P["ccs_L"], P["ccs_t"], P["ccs_W"]),
                            (0.08, 0.08, 0.08), "CCS811 PCB"))
    refs.append(add_feature(doc, "REF_CCS811_Chip",
                            box(P["ccs_cx"] + 3.0, ccs_y - 2.1, ccs_z + 9.0,
                                4.0, 1.1, 3.0),
                            (0.55, 0.55, 0.60), "CCS811 sensor"))
    refs.append(add_feature(doc, "REF_CCS811_Connector",
                            box(ccs_x + P["ccs_L"], ccs_y - 7.0,
                                P["ccs_cz"] - 5.0, 7.0, 7.0, 10.0),
                            (0.9, 0.85, 0.6), "Gravity I2C"))

    aht_x = P["aht_cx"] - P["aht_L"] / 2.0
    aht_z = P["aht_cz"] - P["aht_W"] / 2.0
    aht_y = P["aht_y"]
    refs.append(add_feature(doc, "REF_AHT20_PCB",
                            box(aht_x, aht_y - P["aht_t"], aht_z,
                                P["aht_L"], P["aht_t"], P["aht_W"]),
                            (0.45, 0.15, 0.60), "AHT20+BMP280 PCB"))
    refs.append(add_feature(doc, "REF_AHT20_Header",
                            box(aht_x + 2.0, aht_y - 4.5, aht_z - 2.5,
                                8.0, 2.5, 2.5),
                            (0.2, 0.2, 0.2), "4-pin header"))
    return refs


def main():
    outdir = os.path.dirname(os.path.abspath(__file__))
    name = "Obudowa_NodeMCU_AHT_CCS811"

    doc = App.newDocument(name)
    body = add_feature(doc, "KORPUS", make_body(),
                       (0.55, 0.62, 0.70),
                       "Korpus: przód + dystans + tył + mocowanie płytek")
    cf = add_feature(doc, "POKRYWA_PRZOD", make_front_cover(),
                     (0.65, 0.72, 0.80), "Pokrywa przednia (grill)")
    cb = add_feature(doc, "POKRYWA_TYL", make_back_cover(),
                     (0.65, 0.72, 0.80), "Pokrywa tylna (siatka)")
    refs = make_references(doc)

    asm = doc.addObject("App::Part", "Obudowa")
    asm.Label = "Obudowa: korpus z mocowaniem + 2 pokrywy"
    for o in (body, cf, cb):
        asm.addObject(o)

    refgroup = doc.addObject("App::DocumentObjectGroup", "Referencje")
    refgroup.Label = "Plansze referencyjne (nie drukować)"
    for r in refs:
        refgroup.addObject(r)

    doc.recompute()

    for o in (body, cf, cb):
        bb = o.Shape.BoundBox
        print(o.Name, "valid", o.Shape.isValid(),
              "solids", len(o.Shape.Solids),
              "vol cm3", round(o.Shape.Volume / 1000.0, 1),
              "bbox", [round(v, 2) for v in
                       (bb.XMin, bb.XMax, bb.YMin, bb.YMax, bb.ZMin, bb.ZMax)],
              flush=True)

    fcstd = os.path.join(outdir, name + ".FCStd")
    doc.saveAs(fcstd)
    print("saved:", fcstd, flush=True)

    import Import
    import Mesh
    parts = {"korpus": body, "pokrywa_przod": cf, "pokrywa_tyl": cb}
    for suffix, obj in parts.items():
        Import.export([obj], os.path.join(outdir, f"{name}_{suffix}.step"))
        Mesh.export([obj], os.path.join(outdir, f"{name}_{suffix}.stl"))
    print("exported STEP/STL", flush=True)


main()
