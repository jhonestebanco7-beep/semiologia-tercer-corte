# -*- coding: utf-8 -*-
"""Parte V — Anexos: cuadros de síntesis, reglas de estudio y bibliografía."""
from docxgen import B, I, T


def build(d):
    d.page_break()
    d.h1("Anexos. Síntesis de alto rendimiento")

    d.h2("Anexo 1. Maniobras por región (cuadro maestro)")
    d.table(
        ["Región", "Maniobra", "¿Qué evalúa?", "Positivo / hallazgo clave"],
        [
            ["Columna", "Adams (flexión del tronco)", "Escoliosis estructural", "Giba costal por rotación vertebral"],
            ["Columna", "Schober", "Flexibilidad lumbar", "Aumento < 5 cm = rigidez"],
            ["Columna", "Plomada desde C7", "Equilibrio del eje frontal", "Cae lateral al pliegue interglúteo"],
            ["Columna", "Lasègue (+ Bragard)", "Irritación radicular L5-S1", "Dolor irradiado a 30-70° (Bragard lo sensibiliza)"],
            ["Sacroilíaca", "Patrick-FABERE", "Cadera / sacroilíaca / raíz", "Dolor según localización (ver Cuadro 3)"],
            ["Sacroilíaca", "Gaenslen / «libro»", "Articulación sacroilíaca", "Dolor sacro a la provocación"],
            ["Cadera", "Galeazzi (Allis)", "Dismetría / luxación congénita", "Rodillas a distinta altura"],
            ["Cadera", "Trendelenburg", "Glúteo medio (estabilidad pélvica)", "La pelvis cae al lado que se eleva"],
            ["Rodilla", "Témpano / peloteo", "Derrame articular", "La rótula «flota» y rebota"],
            ["Rodilla", "Lachman / cajón anterior", "LCA", "Desplazamiento anterior con tope blando"],
            ["Rodilla", "Cajón posterior / sag", "LCP", "Desplazamiento posterior de la tibia"],
            ["Rodilla", "McMurray / Apley", "Meniscos", "Chasquido/dolor en interlínea"],
            ["Rodilla", "Bostezos (valgo/varo)", "Colaterales (LCM/LCL)", "Apertura anormal de la interlínea"],
            ["Rodilla", "Fairbank", "Inestabilidad rotuliana", "Signo del temor"],
            ["Tobillo", "Bostezos / cajón anterior", "Ligamentos del tobillo", "Apertura/desplazamiento del astrágalo"],
        ],
        widths=[1300, 2300, 2700, 2500],
        caption="Cuadro 17. Maniobras semiológicas del aparato locomotor (resumen)",
        first_col_bold=True,
    )

    d.h2("Anexo 2. Correlación raíz nerviosa – función – reflejo")
    d.table(
        ["Raíz", "Movimiento / músculo clave", "Sensibilidad", "Reflejo", "Marcha de cribado"],
        [
            ["L4", "Extensión de rodilla (cuádriceps); dorsiflexión", "Cara medial del pie", "Rotuliano", "Talones"],
            ["L5", "Dorsiflexión del hallux/pie (tibial anterior)", "Dorso del pie", "—", "Talones"],
            ["S1", "Flexión plantar (tríceps sural)", "Cara lateral y planta", "Aquíleo", "Puntas"],
        ],
        widths=[900, 3100, 2000, 1400, 1400],
        caption="Cuadro 18. Mapa radicular lumbosacro del miembro inferior",
        first_col_bold=True,
    )

    d.h2("Anexo 3. Diagnóstico diferencial postural del trauma de cadera")
    d.table(
        ["", "Fractura de cuello femoral", "Luxación posterior", "Luxación anterior"],
        [
            ["Rotación", "Externa", "Interna", "Externa"],
            ["Add/Abd", "Neutra", "Aducción", "Abducción"],
            ["Longitud", "Acortado", "Acortado", "Leve acortamiento/normal"],
            ["Mnemotecnia", "Anciano osteoporótico; fractura precede a la caída", "«Bañista sorprendida»", "«Bañista impúdica»"],
        ],
        widths=[1500, 2700, 2300, 2300],
        caption="Cuadro 19. Postura de la extremidad según la lesión traumática",
        first_col_bold=True,
    )

    d.h2("Anexo 4. Reglas mnemotécnicas")
    d.box("recuerda", [
        [B("Curvaturas: "), T("Lordosis = cóncava atrás (cervical, lumbar); Cifosis = convexa "
           "atrás (dorsal, sacra).")],
        [B("Planos: "), T("Escoliosis → vista POSTERIOR; cifosis/lordosis → vista LATERAL.")],
        [B("Marcha radicular: "), T("TALONES = L4-L5; PUNTAS = S1.")],
        [B("Dermatomas del pie: "), T("L4 medial · L5 dorso/central · S1 lateral.")],
        [B("FABERE: "), T("Flexión + ABducción + Rotación Externa.")],
        [B("Bañistas: "), T("impúdica = anterior (abd + RE); sorprendida = posterior (add + RI).")],
        [B("Apley: "), T("dolor en COMPRESIÓN que cede con TRACCIÓN = menisco.")],
        [B("Esguince: "), T("INVERSIÓN → ligamentos laterales (lo más frecuente).")],
    ])

    d.h2("Anexo 5. Recomendaciones de estudio y cierre")
    d.box("perla", [
        [B("Razonar antes que memorizar: "), T("no priorices los epónimos. Comprende la "
           "BIOMECÁNICA de cada maniobra: «¿para qué sirve colocar esta estructura en esta "
           "posición?». Si entiendes que traccionar la tibia hacia adelante evalúa la "
           "estabilidad anterior (LCA), el nombre es secundario.")],
        [B("Compara siempre: "), T("el lado sano es tu mejor patrón de normalidad.")],
        [B("Visión integral: "), T("una articulación repercute en las demás; explora el miembro "
           "inferior y la columna como una unidad funcional.")],
        [B("Práctica: "), T("estas maniobras (hombro, codo, mano, columna, cadera, rodilla y "
           "pie) se consolidan practicándolas entre compañeros, con ropa adecuada para permitir "
           "la inspección completa de ejes y superficies articulares.")],
    ])

    d.h2("Bibliografía recomendada")
    d.p(segments=[T("Textos guía de referencia, coherentes con el enfoque de la cátedra:")])
    d.bullet(segments=[B("Argente HA, Álvarez ME. "), T("Semiología Médica: fisiopatología, "
              "semiotecnia y propedéutica. 2.ª ed. Buenos Aires: Editorial Médica Panamericana.")])
    d.bullet(segments=[B("Cediel Ángel R. "), T("Semiología Médica. Bogotá: Celsus / Distribuna.")])
    d.bullet(segments=[B("Gerstner Bruns J. "), T("Manual de Semiología del Aparato Locomotor. "
              "Cali: Aspromédica / Celsus.")])
    d.p(segments=[T("Fuentes de apoyo complementarias:")])
    d.bullet(segments=[B("Hoppenfeld S. "), T("Exploración física de la columna vertebral y las "
              "extremidades. México: El Manual Moderno.")])
    d.bullet(segments=[B("Buckup K. "), T("Pruebas clínicas para patología ósea, articular y "
              "muscular. Barcelona: Elsevier-Masson.")])
    d.bullet(segments=[B("Magee DJ. "), T("Orthopedic Physical Assessment. St. Louis: Elsevier.")])

    d.box("teoria", [
        [B("Nota metodológica: "), T("este documento amplía y reorganiza una transcripción de "
           "clase. Los rangos de movilidad, umbrales (p. ej., Lasègue 30-70°, Schober ≥ 5 cm), "
           "denominaciones anatómicas y maniobras adicionales (Ortolani/Barlow, Bragard, reglas "
           "de Ottawa) se han completado con la bibliografía citada para reforzar el estudio "
           "teórico-práctico. Ante diferencias de umbral, prevalece el criterio enseñado en tu "
           "cátedra.")],
    ])
