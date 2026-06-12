# -*- coding: utf-8 -*-
"""
Genera los diagramas esquematicos para la guia de reflejos.
Cada funcion crea un PNG y devuelve (ruta, ancho, alto).
"""
import os
import math
from png_canvas import Canvas

OUT = "diagramas"
os.makedirs(OUT, exist_ok=True)

# Paleta
INK = (45, 50, 60)
BLUE = (33, 85, 150)
RED = (190, 50, 50)
GREEN = (40, 120, 70)
ORANGE = (220, 140, 30)
SKIN = (250, 222, 192)
SKIN_EDGE = (150, 110, 85)
MUSCLE = (215, 130, 130)
GREY = (180, 182, 192)
LBLUE = (228, 239, 250)
LGREEN = (224, 242, 230)
WOOD = (150, 100, 55)


# ----------------------- helpers de dibujo -----------------------
def bone(c, x0, y0, x1, y1, w=18, fill=SKIN, edge=SKIN_EDGE):
    c.line(x0, y0, x1, y1, edge, w + 3)
    c.line(x0, y0, x1, y1, fill, w)


def joint(c, x, y, r=11, fill=SKIN, edge=SKIN_EDGE):
    c.circle(x, y, r, edge, 2, fill=fill)


def strike(c, x, y, color=ORANGE, r=12):
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        c.line(x + r * 0.35 * math.cos(a), y + r * 0.35 * math.sin(a),
               x + r * math.cos(a), y + r * math.sin(a), color, 2)


def hammer(c, px, py, handle_ang=-50, size=58):
    """Martillo de reflejos con la punta (zona de golpe) en (px,py)."""
    a = math.radians(handle_ang)
    hx = px + 14 * math.cos(a); hy = py + 14 * math.sin(a)
    ex = px + size * math.cos(a); ey = py + size * math.sin(a)
    # mango
    c.line(hx, hy, ex, ey, WOOD, 5)
    c.disk(ex, ey, 5, WOOD)
    # cabeza triangular de goma
    perp = a + math.pi / 2
    w = 13
    t1 = (px + w * math.cos(perp), py + w * math.sin(perp))
    t2 = (px - w * math.cos(perp), py - w * math.sin(perp))
    apex = (hx, hy)
    c.filled_poly([t1, t2, apex], (70, 70, 80))
    c.line(t1[0], t1[1], t2[0], t2[1], (40, 40, 50), 2)


def num_badge(c, x, y, n, color=BLUE):
    c.circle(x, y, 13, color, 2, fill=(255, 255, 255))
    c.text_center(x, y - 7, str(n), color, scale=2)


def title(c, s):
    c.text_center(c.w / 2, 12, s, BLUE, scale=3)
    c.line(20, 40, c.w - 20, 40, BLUE, 1)


# =================================================================
# 1. ARCO REFLEJO
# =================================================================
def arco_reflejo():
    c = Canvas(720, 420)
    title(c, "ARCO REFLEJO MIOTATICO")

    # --- Medula espinal (corte) ---
    mx, my, mr = 565, 230, 78
    c.circle(mx, my, mr, INK, 3, fill=LBLUE)
    # sustancia gris en H (mariposa)
    c.rect(mx - 30, my - 45, mx - 14, my + 45, (120, 120, 135), 1, fill=GREY)
    c.rect(mx + 14, my - 45, mx + 30, my + 45, (120, 120, 135), 1, fill=GREY)
    c.rect(mx - 30, my - 10, mx + 30, my + 10, (120, 120, 135), 1, fill=GREY)
    c.text_center(mx, my + mr + 12, "MEDULA ESPINAL", INK, scale=2)
    c.text_center(mx, my + mr + 34, "(CENTRO INTEGRADOR)", INK, scale=2)
    num_badge(c, mx, my - mr - 4, 3)

    # --- Musculo + tendon (izquierda) ---
    c.ellipse(150, 175, 60, 34, (150, 70, 70), 2, fill=MUSCLE)
    c.text_center(150, 132, "MUSCULO", (140, 60, 60), scale=2)
    # tendon hacia el punto de golpe
    c.line(196, 198, 250, 250, SKIN_EDGE, 9)
    c.line(196, 198, 250, 250, SKIN, 6)
    # receptor (huso) en el musculo
    c.disk(150, 178, 6, BLUE)
    c.text_center(150, 196, "RECEPTOR", BLUE, scale=2)
    c.text_center(150, 216, "(HUSO)", BLUE, scale=2)

    # --- Martillo golpeando el tendon ---
    hammer(c, 250, 250, handle_ang=55, size=66)
    strike(c, 250, 250)
    num_badge(c, 250, 296, 1)
    c.text_center(250, 318, "ESTIMULO", ORANGE, scale=2)
    c.text_center(250, 338, "(PERCUSION)", ORANGE, scale=2)

    # --- Via aferente (sensitiva) receptor -> medula (arco superior) ---
    c.arrow(180, 165, 488, 188, BLUE, 3, head=11)
    c.text_center(330, 132, "VIA AFERENTE (SENSITIVA)", BLUE, scale=2)
    # ganglio raquideo
    c.circle(450, 178, 9, BLUE, 2, fill=(210, 225, 245))
    num_badge(c, 330, 158, 2)

    # --- Via eferente (motora) medula -> musculo (arco inferior) ---
    c.arrow(488, 272, 196, 250, RED, 3, head=11)
    c.text_center(335, 292, "VIA EFERENTE (MOTORA)", RED, scale=2)
    num_badge(c, 410, 268, 4)

    # --- Efector: contraccion ---
    c.arrow(150, 150, 150, 110, GREEN, 3, head=10)
    c.text_center(150, 90, "EFECTOR:", GREEN, scale=2)
    c.text_center(150, 70, "CONTRACCION", GREEN, scale=2)
    num_badge(c, 92, 150, 5)

    path = os.path.join(OUT, "arco_reflejo.png")
    c.save(path)
    return path, c.w, c.h


# =================================================================
# 2. GRADUACION DE REFLEJOS 0 a ++++
# =================================================================
def graduacion():
    c = Canvas(720, 320)
    title(c, "GRADUACION DE LOS REFLEJOS (0 A ++++)")
    labels = ["0", "+", "++", "+++", "++++"]
    means = ["AUSENTE", "DISMINUIDO", "NORMAL", "EXALTADO", "CLONUS"]
    colors = [RED, ORANGE, GREEN, ORANGE, RED]
    heights = [6, 40, 80, 120, 150]
    x0 = 50
    cell = (c.w - 100) / 5.0
    base = 250
    for i in range(5):
        cx = x0 + cell * i + cell / 2
        # barra
        c.rect(cx - 26, base - heights[i], cx + 26, base, colors[i], 2, fill=(245, 245, 245))
        c.rect(cx - 26, base - heights[i], cx + 26, base, colors[i], 2,
               fill=tuple(min(255, v + 60) for v in colors[i]))
        c.text_center(cx, base - heights[i] - 22, labels[i], colors[i], scale=3)
        c.text_center(cx, base + 12, means[i], INK, scale=2)
        # ondas de clonus en el ultimo
        if i == 4:
            yy = base - heights[i] - 44
            prev = None
            for k in range(0, 56, 4):
                xx = cx - 26 + k
                ph = yy + (8 if (k // 4) % 2 == 0 else -8)
                if prev:
                    c.line(prev[0], prev[1], xx, ph, RED, 2)
                prev = (xx, ph)
    c.line(40, base, c.w - 40, base, INK, 2)
    c.text_center(c.w / 2, base + 42,
                  "COMPARA SIEMPRE AMBOS LADOS: LA ASIMETRIA VALE MAS QUE EL VALOR ABSOLUTO",
                  BLUE, scale=2)
    path = os.path.join(OUT, "graduacion.png")
    c.save(path)
    return path, c.w, c.h


# =================================================================
# Reflejos de miembro superior / inferior (posiciones)
# =================================================================
def bicipital():
    c = Canvas(620, 340)
    title(c, "REFLEJO BICIPITAL  (C5 - C6)")
    # brazo flexionado 90 grados
    sh = (160, 110)   # hombro
    el = (160, 230)   # codo
    wr = (320, 180)   # muneca
    bone(c, sh[0], sh[1], el[0], el[1], 22)      # brazo
    bone(c, el[0], el[1], wr[0], wr[1], 18)      # antebrazo
    joint(c, sh[0], sh[1], 14)
    joint(c, el[0], el[1], 13)
    joint(c, wr[0], wr[1], 11)
    c.text_center(160, 92, "HOMBRO", INK, scale=2)
    # pulgar del explorador sobre el tendon (pliegue del codo)
    tend = (196, 214)
    c.disk(tend[0], tend[1], 7, BLUE)
    c.text(tend[0] + 12, tend[1] - 6, "PULGAR SOBRE", BLUE, scale=2)
    c.text(tend[0] + 12, tend[1] + 12, "EL TENDON", BLUE, scale=2)
    # martillo percute sobre el pulgar
    hammer(c, tend[0], tend[1], handle_ang=-55, size=64)
    strike(c, tend[0], tend[1])
    # respuesta: flexion del antebrazo
    c.arrow(330, 196, 300, 130, GREEN, 3, head=10)
    c.text(300, 104, "FLEXION DEL", GREEN, scale=2)
    c.text(300, 122, "ANTEBRAZO", GREEN, scale=2)
    c.text_center(c.w / 2, 312, "CODO A 90, MANO RELAJADA EN LIGERA PRONACION", INK, scale=2)
    path = os.path.join(OUT, "bicipital.png")
    c.save(path)
    return path, c.w, c.h


def tricipital():
    c = Canvas(620, 340)
    title(c, "REFLEJO TRICIPITAL  (C7)")
    sh = (170, 110)
    el = (300, 150)
    wr = (300, 270)   # antebrazo colgando
    bone(c, sh[0], sh[1], el[0], el[1], 22)
    bone(c, el[0], el[1], wr[0], wr[1], 18)
    joint(c, sh[0], sh[1], 14)
    joint(c, el[0], el[1], 13)
    joint(c, wr[0], wr[1], 11)
    c.text(120, 92, "BRAZO SOSTENIDO", INK, scale=2)
    # tendon del triceps justo encima del olecranon
    tend = (320, 138)
    c.disk(tend[0], tend[1], 7, BLUE)
    c.text(tend[0] + 12, tend[1] - 18, "TENDON DEL TRICEPS", BLUE, scale=2)
    c.text(tend[0] + 12, tend[1] + 2, "(SOBRE OLECRANON)", BLUE, scale=2)
    hammer(c, tend[0], tend[1], handle_ang=-45, size=64)
    strike(c, tend[0], tend[1])
    # respuesta: extension del antebrazo
    c.arrow(308, 260, 380, 300, GREEN, 3, head=10)
    c.text(330, 306, "EXTENSION", GREEN, scale=2)
    c.text_center(c.w / 2, 322, "ANTEBRAZO COLGANDO EN ANGULO RECTO Y RELAJADO", INK, scale=2)
    path = os.path.join(OUT, "tricipital.png")
    c.save(path)
    return path, c.w, c.h


def estilorradial():
    c = Canvas(620, 320)
    title(c, "REFLEJO ESTILORRADIAL / SUPINADOR  (C5 - C6)")
    el = (150, 150)
    wr = (380, 210)
    bone(c, el[0], el[1], wr[0], wr[1], 18)   # antebrazo en semipronacion
    joint(c, el[0], el[1], 12)
    joint(c, wr[0], wr[1], 11)
    c.text(96, 120, "CODO", INK, scale=2)
    # apofisis estiloides del radio
    tend = (350, 202)
    c.disk(tend[0], tend[1], 7, BLUE)
    c.text(tend[0] - 30, tend[1] + 16, "APOFISIS ESTILOIDES DEL RADIO", BLUE, scale=2)
    hammer(c, tend[0], tend[1], handle_ang=-60, size=62)
    strike(c, tend[0], tend[1])
    c.arrow(372, 196, 372, 130, GREEN, 3, head=10)
    c.text(300, 104, "FLEXION Y SUPINACION", GREEN, scale=2)
    c.text_center(c.w / 2, 300, "ANTEBRAZO EN SEMIPRONACION, APOYADO Y RELAJADO", INK, scale=2)
    path = os.path.join(OUT, "estilorradial.png")
    c.save(path)
    return path, c.w, c.h


def rotuliano():
    c = Canvas(620, 360)
    title(c, "REFLEJO ROTULIANO / PATELAR  (L2 - L4)")
    # muslo horizontal (sentado), pierna colgando
    hip = (130, 150)
    knee = (320, 150)
    ankle = (340, 320)
    bone(c, hip[0], hip[1], knee[0], knee[1], 26)   # muslo
    bone(c, knee[0], knee[1], ankle[0], ankle[1], 20)  # pierna colgando
    joint(c, knee[0], knee[1], 16)                  # rodilla / rotula
    c.text(120, 116, "MUSLO (SENTADO)", INK, scale=2)
    c.circle(knee[0], knee[1] + 2, 9, (120, 120, 130), 2, fill=(235, 235, 240))
    # tendon rotuliano (debajo de la rotula)
    tend = (330, 186)
    c.disk(tend[0], tend[1], 7, BLUE)
    c.text(tend[0] + 14, tend[1] - 4, "TENDON ROTULIANO", BLUE, scale=2)
    hammer(c, tend[0], tend[1], handle_ang=-50, size=64)
    strike(c, tend[0], tend[1])
    # respuesta: extension de la pierna
    c.arrow(346, 300, 430, 250, GREEN, 3, head=11)
    c.text(380, 224, "EXTENSION", GREEN, scale=2)
    c.text(380, 242, "DE LA PIERNA", GREEN, scale=2)
    c.text_center(c.w / 2, 336, "PIERNAS COLGANDO Y RELAJADAS (O USAR JENDRASSIK)", INK, scale=2)
    path = os.path.join(OUT, "rotuliano.png")
    c.save(path)
    return path, c.w, c.h


def aquiliano():
    c = Canvas(620, 320)
    title(c, "REFLEJO AQUILIANO  (S1)")
    # pierna y pie en dorsiflexion
    knee = (150, 120)
    ankle = (300, 220)
    toe = (410, 200)
    bone(c, knee[0], knee[1], ankle[0], ankle[1], 20)   # pierna
    bone(c, ankle[0], ankle[1], toe[0], toe[1], 16)     # pie
    joint(c, knee[0], knee[1], 12)
    joint(c, ankle[0], ankle[1], 12)
    c.text(110, 92, "PIERNA", INK, scale=2)
    # mano lleva el pie a dorsiflexion
    c.arrow(410, 215, 410, 168, INK, 2, head=8)
    c.text(360, 150, "DORSIFLEXION (MANO)", INK, scale=2)
    # tendon de Aquiles
    tend = (300, 250)
    c.disk(tend[0], tend[1], 7, BLUE)
    c.text(tend[0] - 10, tend[1] + 16, "TENDON DE AQUILES", BLUE, scale=2)
    hammer(c, tend[0], tend[1], handle_ang=-120, size=62)
    strike(c, tend[0], tend[1])
    # respuesta: flexion plantar
    c.arrow(405, 210, 440, 248, GREEN, 3, head=10)
    c.text(360, 256, "FLEXION PLANTAR", GREEN, scale=2)
    c.text_center(c.w / 2, 300, "CRUZAR EL TOBILLO SOBRE LA PIERNA CONTRARIA", INK, scale=2)
    path = os.path.join(OUT, "aquiliano.png")
    c.save(path)
    return path, c.w, c.h


def babinski():
    c = Canvas(720, 340)
    title(c, "REFLEJO PLANTAR  Y  SIGNO DE BABINSKI")
    # --- pie normal (izquierda) ---
    # planta
    c.ellipse(170, 210, 95, 40, SKIN_EDGE, 2, fill=SKIN)
    # dedos normales (flexion)
    for i, dx in enumerate(range(-70, 80, 30)):
        c.disk(170 + dx, 178, 9, SKIN)
        c.circle(170 + dx, 178, 9, SKIN_EDGE, 1)
    # trazo del estimulo (borde lateral -> dedos)
    c.arrow(110, 235, 230, 200, RED, 3, head=9)
    c.text_center(170, 268, "NORMAL: FLEXION", GREEN, scale=2)
    c.text_center(170, 288, "DE LOS DEDOS", GREEN, scale=2)
    c.text_center(170, 60, "RESPUESTA NORMAL", INK, scale=2)

    # --- Babinski (derecha) ---
    ox = 380
    c.ellipse(ox + 170, 210, 95, 40, SKIN_EDGE, 2, fill=SKIN)
    # hallux en EXTENSION (hacia arriba)
    c.line(ox + 100, 178, ox + 92, 130, SKIN_EDGE, 16)
    c.line(ox + 100, 178, ox + 92, 130, SKIN, 12)
    c.disk(ox + 92, 128, 10, SKIN); c.circle(ox + 92, 128, 10, SKIN_EDGE, 1)
    c.arrow(ox + 100, 168, ox + 90, 118, RED, 3, head=9)
    # demas dedos en abanico
    for dx in range(-30, 80, 26):
        c.disk(ox + 170 + dx, 176, 8, SKIN)
        c.circle(ox + 170 + dx, 176, 8, SKIN_EDGE, 1)
    c.arrow(ox + 110, 235, ox + 230, 200, RED, 3, head=9)
    c.text_center(ox + 170, 268, "BABINSKI: EXTENSION DEL", RED, scale=2)
    c.text_center(ox + 170, 288, "HALLUX + ABANICO", RED, scale=2)
    c.text_center(ox + 170, 60, "RESPUESTA PATOLOGICA", RED, scale=2)

    c.line(c.w / 2, 70, c.w / 2, 300, GREY, 1)
    path = os.path.join(OUT, "babinski.png")
    c.save(path)
    return path, c.w, c.h


def lasegue():
    c = Canvas(720, 360)
    title(c, "MANIOBRA DE LASEGUE  (L4 - L5 - S1)")
    # camilla
    c.line(40, 280, 680, 280, INK, 3)
    # tronco recostado
    bone(c, 80, 250, 320, 250, 30)     # tronco
    c.disk(70, 250, 20, SKIN); c.circle(70, 250, 20, SKIN_EDGE, 2)  # cabeza
    # pierna que se eleva (extendida) ~45 grados
    hip = (320, 250)
    ang = math.radians(-40)
    L = 200
    knee = (hip[0] + L * 0.5 * math.cos(ang), hip[1] + L * 0.5 * math.sin(ang))
    foot = (hip[0] + L * math.cos(ang), hip[1] + L * math.sin(ang))
    bone(c, hip[0], hip[1], foot[0], foot[1], 20)
    joint(c, hip[0], hip[1], 13)
    joint(c, int(knee[0]), int(knee[1]), 10)
    # pierna contraria apoyada
    bone(c, 320, 250, 470, 250, 18)
    # arco del angulo
    c._arc(hip[0], hip[1], 70, -40, 0, BLUE, 2)
    c.text(hip[0] + 78, hip[1] - 30, "30-70", BLUE, scale=2)
    c.arrow(hip[0] + 40, hip[1] + 6, int(knee[0]) - 6, int(knee[1]) + 30, INK, 2, head=8)
    c.text(120, 120, "SE ELEVA LA PIERNA EXTENDIDA (RODILLA RECTA)", INK, scale=2)
    # dolor irradiado
    c.arrow(foot[0] - 10, foot[1] + 6, foot[0] + 30, foot[1] + 60, RED, 3, head=10)
    c.text(int(foot[0]) - 40, int(foot[1]) + 70, "DOLOR CIATICO", RED, scale=2)
    c.text_center(c.w / 2, 332, "POSITIVO: DOLOR/PARESTESIAS ENTRE 30 Y 70 GRADOS", BLUE, scale=2)
    path = os.path.join(OUT, "lasegue.png")
    c.save(path)
    return path, c.w, c.h


ALL = [arco_reflejo, graduacion, bicipital, tricipital, estilorradial,
       rotuliano, aquiliano, babinski, lasegue]

if __name__ == "__main__":
    for fn in ALL:
        p, w, h = fn()
        print(f"OK  {p}  ({w}x{h})")
