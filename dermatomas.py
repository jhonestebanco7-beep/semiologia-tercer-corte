# -*- coding: utf-8 -*-
"""
Genera un mapa de dermatomas esquematico (vista anterior y posterior),
codificado por color y con los niveles etiquetados. Python puro.
"""
import os
from png_canvas import Canvas

OUT = "diagramas"
os.makedirs(OUT, exist_ok=True)

INK = (45, 50, 60)
SKIN = (252, 232, 210)
EDGE = (120, 90, 70)
CERV = (33, 85, 150)    # cervical = azul
THOR = (40, 120, 70)    # toracico = verde
LUMB = (210, 130, 25)   # lumbar = naranja
SACR = (180, 45, 45)    # sacro = rojo


def bone(c, x0, y0, x1, y1, w):
    c.line(x0, y0, x1, y1, EDGE, w + 3)
    c.line(x0, y0, x1, y1, SKIN, w)


def body(c, cx, T):
    # cabeza
    c.circle(cx, T + 34, 34, EDGE, 3, fill=SKIN)
    # cuello
    c.line(cx - 14, T + 66, cx - 14, T + 84, EDGE, 2)
    c.line(cx + 14, T + 66, cx + 14, T + 84, EDGE, 2)
    # torso (polígono)
    pts = [(cx - 60, T + 82), (cx + 60, T + 82), (cx + 50, T + 250),
           (cx + 60, T + 345), (cx - 60, T + 345), (cx - 50, T + 250)]
    c.filled_poly(pts, SKIN)
    prev = pts[-1]
    for p in pts:
        c.line(prev[0], prev[1], p[0], p[1], EDGE, 2)
        prev = p
    # brazos (abducidos)
    bone(c, cx - 58, T + 92, cx - 150, T + 312, 24)
    bone(c, cx + 58, T + 92, cx + 150, T + 312, 24)
    c.circle(cx - 158, T + 326, 16, EDGE, 2, fill=SKIN)
    c.circle(cx + 158, T + 326, 16, EDGE, 2, fill=SKIN)
    # piernas
    bone(c, cx - 28, T + 345, cx - 42, T + 688, 28)
    bone(c, cx + 28, T + 345, cx + 42, T + 688, 28)
    c.ellipse(cx - 50, T + 700, 28, 13, EDGE, 2, fill=SKIN)
    c.ellipse(cx + 50, T + 700, 28, 13, EDGE, 2, fill=SKIN)


def dot(c, x, y, text, color, side='r', scale=2):
    c.disk(x, y, 4, color)
    if side == 'l':
        c.text(x - 9 - c.text_w(text, scale), y - 7, text, color, scale)
    else:
        c.text(x + 9, y - 7, text, color, scale)


def labels(c, cx, T, items):
    for (dx, dy, text, color, side) in items:
        dot(c, cx + dx, T + dy, text, color, side)


FRONT = [
    (0, 92, "C4", CERV, 'r'),
    (-100, 150, "C5", CERV, 'l'),
    (-150, 300, "C6", CERV, 'l'),
    (-168, 326, "C7", CERV, 'l'),
    (-150, 350, "C8", CERV, 'l'),
    (-74, 200, "T1", THOR, 'l'),
    (30, 150, "T4", THOR, 'r'),
    (40, 205, "T6", THOR, 'r'),
    (0, 250, "T10", THOR, 'r'),
    (0, 320, "L1", LUMB, 'r'),
    (-34, 440, "L2", LUMB, 'l'),
    (36, 470, "L3", LUMB, 'r'),
    (-30, 640, "L4", LUMB, 'l'),
    (44, 660, "L5", LUMB, 'r'),
    (-54, 698, "S1", SACR, 'l'),
]

BACK = [
    (0, 18, "C2", CERV, 'r'),
    (-40, 70, "C3", CERV, 'l'),
    (40, 92, "C4", CERV, 'r'),
    (-150, 300, "C8", CERV, 'l'),
    (0, 150, "T2", THOR, 'r'),
    (0, 210, "T6", THOR, 'r'),
    (0, 300, "T12", THOR, 'r'),
    (-44, 360, "L1", LUMB, 'l'),
    (44, 380, "L5", LUMB, 'r'),
    (0, 365, "S3-S5", SACR, 'r'),
    (-40, 540, "S2", SACR, 'l'),
    (-56, 698, "S1", SACR, 'l'),
]


def color_key(c, x, y):
    items = [("CERVICAL", CERV), ("TORACICO", THOR), ("LUMBAR", LUMB), ("SACRO", SACR)]
    cx = x
    for name, col in items:
        c.disk(cx, y, 6, col)
        c.text(cx + 12, y - 7, name, INK, scale=2)
        cx += 24 + c.text_w(name, 2) + 24


def mapa_dermatomas():
    W, H = 840, 860
    c = Canvas(W, H)
    c.text_center(W / 2, 14, "MAPA DE DERMATOMAS", CERV, scale=3)
    c.line(20, 42, W - 20, 42, CERV, 1)
    T = 70
    cxF, cxB = 215, 625
    c.text_center(cxF, 52, "VISTA ANTERIOR", INK, scale=2)
    c.text_center(cxB, 52, "VISTA POSTERIOR", INK, scale=2)
    body(c, cxF, T)
    body(c, cxB, T)
    labels(c, cxF, T, FRONT)
    labels(c, cxB, T, BACK)
    c.line(W / 2, 60, W / 2, H - 60, (210, 214, 222), 1)
    color_key(c, 70, H - 34)
    path = os.path.join(OUT, "dermatomas.png")
    c.save(path)
    return path, W, H


if __name__ == "__main__":
    p, w, h = mapa_dermatomas()
    print(f"OK  {p}  ({w}x{h})")
