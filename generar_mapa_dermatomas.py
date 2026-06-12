# -*- coding: utf-8 -*-
from docx_builder import Doc, C_PRIMARY, C_ACCENT, C_GREEN, C_RED, C_GREY
import dermatomas as dm

path, w, h = dm.mapa_dermatomas()

d = Doc()
B = lambda t: (t, {"bold": True})
I = lambda t: (t, {"italic": True})

d.title("MAPA DE DERMATOMAS",
        "Referencia para el examen sensitivo y los signos radiculares")
d.para([(("Esquema didactico de los niveles sensitivos. Codigo de color: "
          "CERVICAL (azul), TORACICO (verde), LUMBAR (naranja), SACRO (rojo). "
          "Usalo junto con la tabla de landmarks de abajo, que es la referencia exacta."),
         {"italic": True, "color": C_GREY, "size": 10})], after=60)

d.image(path, w, h, caption="Figura. Mapa esquematico de dermatomas, vista anterior y posterior.")

d.callout("Puntos clave para memorizar (los mas usados en la ronda)",
          [B("C6"), " pulgar  |  ", B("C7"), " dedo medio  |  ", B("C8"), " menique  |  ",
           B("T4"), " pezones  |  ", B("T10"), " ombligo  |  ",
           B("L4"), " maleolo interno  |  ", B("L5"), " dorso del pie y dedo gordo  |  ",
           B("S1"), " talon y borde lateral del pie."],
          color=C_ACCENT)

d.h1("Landmarks por nivel (referencia exacta)")
d.h2("Cervicales (azul)")
d.table(
    ["Nivel", "Zona de piel (dermatoma)"],
    [
        ["C2", "Occipucio (parte posterior de la cabeza)"],
        ["C3", "Cuello"],
        ["C4", "Hombros y region de la clavicula"],
        ["C5", "Cara lateral del brazo (sobre el deltoides)"],
        ["C6", "Antebrazo lateral, PULGAR e indice"],
        ["C7", "DEDO MEDIO y cara posterior del antebrazo"],
        ["C8", "MENIQUE y borde cubital de la mano"],
    ],
    widths=[800, 4200],
)
d.h2("Toracicos (verde)")
d.table(
    ["Nivel", "Zona de piel (dermatoma)"],
    [
        ["T1", "Cara medial del antebrazo"],
        ["T2", "Axila / cara medial del brazo"],
        ["T4", "Linea de los PEZONES"],
        ["T6", "Apendice xifoides"],
        ["T10", "OMBLIGO"],
        ["T12", "Por encima de la ingle (region suprapubica)"],
    ],
    widths=[800, 4200],
)
d.h2("Lumbares (naranja)")
d.table(
    ["Nivel", "Zona de piel (dermatoma)"],
    [
        ["L1", "Region inguinal (ingle)"],
        ["L2", "Cara anterior del muslo (tercio superior)"],
        ["L3", "Cara anterior del muslo y rodilla (lado medial)"],
        ["L4", "Cara medial de la pierna, MALEOLO INTERNO y dedo gordo"],
        ["L5", "Cara lateral de la pierna y DORSO del pie (hasta el hallux)"],
    ],
    widths=[800, 4200],
)
d.h2("Sacros (rojo)")
d.table(
    ["Nivel", "Zona de piel (dermatoma)"],
    [
        ["S1", "Borde lateral y planta del pie, TALON"],
        ["S2", "Cara posterior del muslo y de la pierna"],
        ["S3 - S5", "Region perianal (distribucion 'en silla de montar')"],
    ],
    widths=[800, 4200],
)

d.h1("Correlacion rapida con el examen radicular")
d.para([I("Cruza el dermatoma (sensibilidad) con el miotoma (fuerza) y el reflejo del mismo nivel.")])
d.table(
    ["Raiz", "Dermatoma (clave)", "Movimiento / miotoma", "Reflejo"],
    [
        ["C5", "Hombro lateral", "Abduccion del hombro", "Bicipital"],
        ["C6", "Pulgar", "Flexion del codo / extension de muneca", "Bicipital y estilorradial"],
        ["C7", "Dedo medio", "Extension del codo", "Tricipital"],
        ["C8", "Menique", "Flexion de los dedos", "Flexor de los dedos"],
        ["L4", "Maleolo interno", "Dorsiflexion del pie", "Rotuliano (patelar)"],
        ["L5", "Dorso del pie", "Extension del dedo gordo (caminar en talones)", "Ninguno constante"],
        ["S1", "Talon / borde lateral", "Flexion plantar (caminar en puntas)", "Aquiliano"],
    ],
    widths=[600, 1500, 1900, 1000],
)
d.callout("Recuerda",
          [B("Caminar en TALONES"), " explora L5;  ", B("caminar en PUNTAS"), " explora S1.  ",
           "Una perdida en 'guante o calcetin' orienta a polineuropatia; un limite horizontal neto en el "
           "tronco orienta a lesion medular o radicular."],
          color=C_ACCENT)

d.spacer(120)
d.para([(("Esquema de estudio (no a escala). Los limites reales de los dermatomas se solapan entre niveles "
          "vecinos. Valida siempre con tu docente y con un atlas. Generado para esta guia."),
         {"italic": True, "color": C_GREY, "size": 9})], after=40)

d.save("Mapa_Dermatomas.docx")
print("OK: documento de dermatomas generado")
