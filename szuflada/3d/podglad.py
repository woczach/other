#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Podglad zlozenia z plikow STL -> PNG (wlasny rasteryzer, PIL)."""
import glob
import os
import re

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(HERE, "eksport")

COLORS = {
    "Rama": (124, 143, 163),
    "Ramie": (201, 162, 39),
    "Blat": (217, 201, 163),
    "Wspornik": (111, 159, 192),
    "Lacznik": (154, 154, 154),
    "Dzwignia": (209, 98, 47),
    "Korbowod": (209, 98, 47),
    "Listwa": (184, 184, 184),
    "Prowadnica": (111, 159, 192),
    "Plyta": (179, 199, 217),
    "Tarcza": (209, 98, 47),
    "Bolec": (192, 57, 43),
    "Sprezyna": (142, 142, 150),
}


def color_for(name):
    for k, v in COLORS.items():
        if name.startswith(k):
            return np.array(v, float) / 255.0
    return np.array([0.7, 0.7, 0.7])


def read_stl(path):
    txt = open(path, "r", errors="ignore").read()
    n = re.findall(r"vertex\s+([-0-9.eE+]+)\s+([-0-9.eE+]+)\s+([-0-9.eE+]+)", txt)
    return np.array(n, float).reshape(-1, 3, 3)


def load(stride=1, skip=("Sprezyna",)):
    tris, cols = [], []
    for f in sorted(glob.glob(os.path.join(EX, "*.stl"))):
        name = os.path.basename(f)[:-4]
        if name.startswith(skip):
            continue
        t = read_stl(f)[::stride]
        if not len(t):
            continue
        tris.append(t)
        cols.append(np.repeat(color_for(name)[None, :], len(t), axis=0))
    return np.concatenate(tris), np.concatenate(cols)


def basis(elev, azim):
    a, e = np.radians(azim), np.radians(elev)
    view = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    right = np.array([-np.sin(a), np.cos(a), 0.0])
    up = np.cross(view, right)
    return right, up, view


def render(tris, cols, elev, azim, size=900, margin=30):
    right, up, view = basis(elev, azim)
    P = tris.reshape(-1, 3)
    X = P @ right
    Y = P @ up
    Z = P @ view
    X = X.reshape(-1, 3)
    Y = Y.reshape(-1, 3)
    Z = Z.reshape(-1, 3)

    x0, x1 = X.min(), X.max()
    y0, y1 = Y.min(), Y.max()
    scale = (size - 2 * margin) / max(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    sx = (X - cx) * scale + size / 2
    sy = size / 2 - (Y - cy) * scale

    # cieniowanie
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    ln = np.linalg.norm(n, axis=1)
    ln[ln == 0] = 1
    n = n / ln[:, None]
    light = np.array([0.35, -0.55, 0.76])
    light /= np.linalg.norm(light)
    inten = 0.38 + 0.62 * np.clip(np.abs(n @ light), 0, 1)

    order = np.argsort(Z.mean(axis=1))
    img = Image.new("RGB", (size, size), (255, 255, 255))
    d = ImageDraw.Draw(img)

    for i in order:
        col = tuple((cols[i] * inten[i] * 255).astype(int).clip(0, 255))
        pts = list(zip(sx[i], sy[i]))
        d.polygon(pts, fill=col)
    return img


def main():
    tris, cols = load(stride=2)
    lo = tris.reshape(-1, 3).min(0)
    hi = tris.reshape(-1, 3).max(0)
    print("trojkaty:", len(tris), "bbox:", np.round(hi - lo, 1))

    views = [(24, -58), (0, -90), (0, 0), (88, -90)]
    tiles = [render(tris, cols, e, a, 820) for e, a in views]
    W = 820 * 2
    H = 820 * 2
    out = Image.new("RGB", (W, H), (255, 255, 255))
    for i, t in enumerate(tiles):
        out.paste(t, ((i % 2) * 820, (i // 2) * 820))
    p = os.path.join(HERE, "podglad.png")
    out.save(p)
    print("zapisano", p)


if __name__ == "__main__":
    main()
