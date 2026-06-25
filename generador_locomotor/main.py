# -*- coding: utf-8 -*-
"""Ensamblador del documento de estudio de Semiología del Aparato Locomotor."""
from docxgen import Doc, B, I, T, C_PRIMARY, C_ACCENT, C_MUTED
import p1_columna
import p2_cadera
import p3_rodilla
import p4_pie
import p5_anexos

d = Doc()

# ---------------------------------------------------------------------------
# PORTADA
# ---------------------------------------------------------------------------
d.centered("SEMIOLOGÍA MÉDICA", b=True, color=C_ACCENT, sz=26, before=1600, after=40)
d.centered("· Aparato Locomotor ·", i=True, color=C_MUTED, sz=22, after=40)
d.title("Semiología del Aparato Locomotor")
d.centered("Miembro inferior y columna vertebral:\ncolumna · cadera · rodilla · pie y tobillo",
           color=C_ACCENT, sz=28, after=320)
d.hr()
d.centered("Documento de estudio orientado a la teoría y la semiotecnia",
           b=True, color=C_PRIMARY, sz=24, before=200, after=60)
d.centered("Inspección · Palpación · Movilidad · Maniobras especiales · Correlación clínica",
           i=True, color=C_MUTED, sz=20, after=240)
d.hr()
d.centered("Elaborado a partir de una clase de Semiología y ampliado con bibliografía de referencia",
           i=True, color=C_MUTED, sz=18, before=200, after=40)
d.centered("Textos guía: Argente & Álvarez · Cediel · Gerstner (Semiología del Aparato Locomotor)",
           b=True, color=C_PRIMARY, sz=18, after=40)
d.page_break()

# ---------------------------------------------------------------------------
# ÍNDICE
# ---------------------------------------------------------------------------
d.toc()
d.page_break()

# ---------------------------------------------------------------------------
# CÓMO USAR ESTE DOCUMENTO
# ---------------------------------------------------------------------------
d.h1("Cómo usar este documento")
d.p(segments=[T("Este material reorganiza, corrige y amplía el contenido de una clase de "
                "semiología del aparato locomotor. Se ha estructurado de forma jerárquica "
                "(de lo general a lo particular) y combina tres niveles de información, "
                "señalizados con cuadros de color:")])
d.box("teoria", [[B("Fundamento teórico: "), T("conceptos, anatomía funcional, fisiopatología y "
                    "bases que sostienen cada exploración.")]])
d.box("semiotecnia", [[B("Semiotecnia: "), T("el «paso a paso» de cada procedimiento — posición "
                        "del paciente y del examinador, técnica, qué observar y cómo interpretar.")]])
d.box("ejemplo", [[B("Ejemplo / correlación clínica: "), T("situaciones reales que conectan el "
                     "hallazgo con el diagnóstico.")]])
d.box("perla", [[B("Perla clínica: "), T("consejos prácticos y errores frecuentes a memorizar.")]])
d.box("recuerda", [[B("Para recordar: "), T("síntesis y reglas mnemotécnicas de alto rendimiento.")]])
d.p(segments=[
    B("Convención normal / patológico. "),
    T("En cada maniobra se distinguen los "), B("hallazgos normales"),
    T(" (cuadro verde) y los "), B("hallazgos patológicos"), T(" (cuadro rojo). Recuerda el "
    "principio rector de la semiología osteoarticular: "),
    I("explorar siempre de forma comparativa, contrastando el lado afectado con el contralateral sano."),
])
d.box("perla", [[B("Sobre el índice automático: "),
                 T("si el índice de la página anterior aparece con texto provisional, haz clic "
                   "derecho sobre él → «Actualizar campos» (o selecciónalo y pulsa F9) para "
                   "rellenarlo con los títulos y números de página reales.")]])
d.page_break()

# ---------------------------------------------------------------------------
# PRINCIPIOS GENERALES
# ---------------------------------------------------------------------------
d.h1("Principios generales del examen del aparato locomotor")
d.p(segments=[
    T("El examen físico del aparato locomotor sigue la secuencia clásica de la semiología "
      "—"), B("inspección, palpación y evaluación de la movilidad"),
    T("— a la que se añaden las "), B("maniobras especiales"), T(" y la "),
    B("valoración neurovascular"), T(". La inspección no es un acto pasivo, sino una búsqueda "
    "activa y dirigida de hallazgos.")
])
d.h2("Pilares de la evaluación inicial")
d.numbered(segments=[B("Simetría. "), T("Principio básico. Se compara siempre un lado con el "
            "contralateral para detectar diferencias de volumen, forma, longitud o posición. La "
            "asimetría es, hasta que se demuestre lo contrario, un signo de patología.")])
d.numbered(segments=[B("Trofismo muscular. "), T("Valora el desarrollo muscular en busca de "
            "atrofia (desuso, denervación, lesión radicular) o hipertrofia; se objetiva midiendo "
            "perímetros a igual distancia de un reparo óseo fijo en ambos miembros.")])
d.numbered(segments=[B("Alineación y ejes. "), T("Verifica que las extremidades conserven su "
            "relación anatómica normal con los ejes corporales (frontal, sagital, axial).")])
d.numbered(segments=[B("Exploración dinámica y movilidad. "), T("Observa cómo se mueve el "
            "segmento: marcha, arcos articulares activos y pasivos, y maniobras funcionales.")])
d.box("recuerda", [
    [B("Regla de oro: "), T("inspección → palpación → movilidad (activa y pasiva) → maniobras "
     "especiales → examen neurovascular, SIEMPRE comparando ambos lados.")],
    [B("Exposición adecuada: "), T("se explora con el menor número de prendas posible. Lo que "
     "no se descubre, no se examina.")],
    [B("Visión integral: "), T("«lo que ocurre en una articulación repercute en las demás». Una "
     "patología del pie puede expresarse como dolor compensatorio en rodilla, cadera o columna.")],
])

# ---------------------------------------------------------------------------
# PARTES
# ---------------------------------------------------------------------------
p1_columna.build(d)
p2_cadera.build(d)
p3_rodilla.build(d)
p4_pie.build(d)
p5_anexos.build(d)

out = "/projects/sandbox/semiologia_locomotor/Semiologia_Aparato_Locomotor.docx"
d.save(out)
print("Documento generado:", out)
