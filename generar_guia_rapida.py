# -*- coding: utf-8 -*-
from docx_builder import Doc, C_PRIMARY, C_ACCENT, C_GREEN, C_RED, C_GREY

d = Doc()
B = lambda t: (t, {"bold": True})
I = lambda t: (t, {"italic": True})

# ===================== PORTADA =====================
d.title("GUIA RAPIDA DE SEMIOTECNIA",
        "Resumen practico: Pares craneales + Reflejos y signos radiculares")
d.para([(("Instrucciones cortas de COMO hacer cada maniobra, para repasar antes de la ronda. "
          "Resumen de las dos guias completas. Compara siempre ambos lados."),
         {"italic": True, "color": C_GREY, "size": 10})], after=80)

# =====================================================================
# PARTE A - PARES CRANEALES
# =====================================================================
d.h1("PARTE A - Pares craneales (como explorar)")
d.table(
    ["Par", "Que haces (semiotecnia breve)"],
    [
        [("I Olfatorio", {"bold": True}),
         "Verifica permeabilidad nasal; ojos cerrados, presenta un olor NO irritante (cafe/vainilla) en cada fosa por separado."],
        [("II Optico", {"bold": True}),
         "Agudeza (Snellen a 6 m, un ojo a la vez), campos por confrontacion en 4 cuadrantes, fondo de ojo y pupilas/DPAR."],
        [("III-IV-VI Oculomotores", {"bold": True}),
         "Parpado (ptosis), pupilas (tamano, isocoria, fotomotor directo/consensual, acomodacion) y movimientos en 'H'."],
        [("V Trigemino", {"bold": True}),
         "Sensibilidad (tacto/dolor/temp) en V1-V2-V3; fuerza de maseteros; reflejos maseterino y corneal."],
        [("VII Facial", {"bold": True}),
         "Simetria en reposo; arrugar frente, cerrar ojos, sonreir, inflar cachetes; gusto 2/3 ant. Central=cara inferior; periferica=toda la hemicara."],
        [("VIII Vestibulococlear", {"bold": True}),
         "Voz susurrada a 60 cm; Weber, Rinne y Schwabach con diapason; busca nistagmo."],
        [("IX-X Glosofaringeo-Vago", {"bold": True}),
         "Decir 'AAAH' (uvula central?, velo simetrico?); reflejo nauseoso; voz (disfonia) y trago de agua."],
        [("XI Espinal", {"bold": True}),
         "ECM: rotar la cabeza contra resistencia. Trapecio: elevar hombros contra resistencia."],
        [("XII Hipogloso", {"bold": True}),
         "Lengua en reposo (atrofia/fasciculaciones), protrusion (se desvia?), fuerza y articulacion (la-ta-ra)."],
    ],
    widths=[1200, 3800],
)
d.callout("Recuerda (pares craneales)",
          [B("Uvula"), " se desvia al lado SANO; ", B("lengua periferica"), " al lado AFECTADO. ",
           B("Weber"), " al oido sano = neurosensorial; al oido peor = conduccion. ",
           B("Midriasis dolorosa + III par"), " = aneurisma (emergencia)."],
          color=C_ACCENT)

# =====================================================================
# PARTE B - REFLEJOS
# =====================================================================
d.h1("PARTE B - Reflejos (como explorar)")
d.callout("Graduacion",
          [B("0"), " ausente | ", B("+"), " disminuido | ", B("++"), " normal | ",
           B("+++"), " exaltado | ", B("++++"), " con clonus. Registra D / I."],
          color=C_ACCENT)
d.h3("Osteotendinosos (profundos)")
d.table(
    ["Reflejo (nivel)", "Que haces", "Respuesta"],
    [
        [("Bicipital (C5-C6)", {"bold": True}),
         "Antebrazo semiflexion; tu pulgar sobre el tendon del codo; percute tu pulgar.", "Flexion del antebrazo"],
        [("Tricipital (C7)", {"bold": True}),
         "Antebrazo colgando 90 grados; percute el tendon sobre el olecranon.", "Extension del antebrazo"],
        [("Estilorradial (C5-C6)", {"bold": True}),
         "Antebrazo en semipronacion; percute la apofisis estiloides del radio.", "Flexion y supinacion"],
        [("Flexor dedos (C8-T1)", {"bold": True}),
         "Tus dedos sobre los pulpejos del paciente; percute sobre ellos.", "Flexion de los dedos"],
        [("Rotuliano (L2-L4)", {"bold": True}),
         "Piernas colgando relajadas; percute el tendon rotuliano.", "Extension de la pierna"],
        [("Aquiliano (S1)", {"bold": True}),
         "Pie en ligera dorsiflexion; percute el tendon de Aquiles.", "Flexion plantar"],
    ],
    widths=[1300, 2700, 1000],
)
d.h3("Superficiales y patologicos")
d.bullets([
    [B("Superficiales: "), "cutaneos abdominales (roza de periferia a linea media), cremasteriano y plantar (normal: flexion de dedos)."],
    [B("Babinski (patologico): "), "rozar borde lateral de la planta -> extension del hallux + abanico = lesion piramidal. Sucedaneos: Oppenheim, Chaddock, Gordon, Schaeffer."],
    [B("Clonus: "), "dorsiflexion brusca y sostenida del pie -> sacudidas ritmicas = lesion piramidal."],
])
d.callout("Localizar la lesion",
          [B("NMS (piramidal): "), "hiperreflexia + Babinski + clonus + espasticidad.   ",
           B("NMI (periferica): "), "hiporreflexia/arreflexia + atrofia + fasciculaciones."],
          color=C_ACCENT)

# =====================================================================
# PARTE C - SIGNOS RADICULARES
# =====================================================================
d.h1("PARTE C - Signos radiculares (como explorar)")
d.bullets([
    [B("Cervicales - Spurling: "), "extiende/inclina la cabeza al lado doloroso + compresion axial; positivo si reproduce el dolor al brazo."],
    [B("Cervicales - Traccion: "), "elonga el cuello hacia arriba; si ALIVIA, apoya compresion radicular."],
    [B("Lumbar - Lasegue: "), "en supino, eleva la pierna extendida; positivo si entre 30 y 70 grados hay dolor ciatico (L4-L5-S1)."],
    [B("Lumbar - Bragard: "), "baja un poco la pierna y dorsiflexiona el pie; si reaparece el dolor, confirma origen radicular."],
    [B("Lumbar - Patrick (FABERE): "), "figura de '4' y presiona la rodilla; dolor orienta a sacroiliaca/cadera."],
    [B("Marcha: "), "en talones = L5;  en puntas = S1."],
])

d.spacer(120)
d.para([(("Resumen para repaso rapido. Material de estudio; valida la tecnica con tu docente antes de aplicarla en "
          "el paciente. Basado en las guias de pares craneales y de reflejos."),
         {"italic": True, "color": C_GREY, "size": 9})], after=40)

d.save("Guia_Rapida_Semiotecnia.docx")
print("OK: guia rapida generada")
