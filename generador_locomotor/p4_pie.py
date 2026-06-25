# -*- coding: utf-8 -*-
"""Parte IV — Semiología del pie y el tobillo."""
from docxgen import B, I, T


def build(d):
    d.page_break()
    d.h1("Parte IV. Semiología del pie y el tobillo")
    d.p(segments=[T("El pie es una estructura de soporte y propulsión que combina rigidez para "
                    "transmitir cargas y elasticidad para amortiguar. Su exploración integra "
                    "anatomía funcional, inspección estática y dinámica (marcha, huella, calzado), "
                    "palpación, maniobras de estabilidad y una valoración neurológica que "
                    "consolida el estudio de las raíces lumbosacras (L4 a S2).")])

    # 1. Anatomía clínica
    d.h2("1. Anatomía clínica y división funcional del pie")
    d.table(
        ["Segmento", "Huesos / articulaciones", "Función"],
        [
            ["Retropié", "Astrágalo (talo) y calcáneo; articulación tibioperoneoastragalina («mortaja» del tobillo) y subastragalina",
             "Recepción inicial de la carga durante la marcha"],
            ["Mediopié", "Escafoides (navicular), cuboides y las tres cuñas",
             "Puente elástico que distribuye las fuerzas hacia el antepié; sostiene la bóveda plantar"],
            ["Antepié", "Cinco metatarsianos y las falanges",
             "Impulso final de la marcha y estabilidad dinámica"],
        ],
        widths=[1500, 4300, 3000],
        caption="Cuadro 10. División funcional del pie",
        first_col_bold=True,
    )
    d.box("semiotecnia", [
        [B("En la inspección: "), T("verificar que estas estructuras estén bien posicionadas y "
          "descartar eritema o equimosis en cualquiera de las tres regiones.")],
    ])
    d.box("teoria", [
        [B("Mortaja tibioperoneoastragalina: "), T("la pinza formada por el maléolo tibial "
          "(medial) y el peroneo (lateral) que abraza al astrágalo. Su congruencia es esencial "
          "para la estabilidad del tobillo; una diástasis (separación) por lesión de la "
          "sindesmosis altera la marcha.")],
    ])

    # 2. Deformidades congénitas
    d.h2("2. Deformidades congénitas y su etiología intrauterina")
    d.box("teoria", [
        [B("Terminología: "), T("«equino» = pie en flexión plantar fija (apoyo en punta, como "
          "el casco del caballo); «varo» = planta orientada hacia la línea media. La combinación "
          "es el pie equinovaro (pie zambo o talipes equinovarus).")],
    ])
    d.box("ejemplo", [
        [B("Relación postural intrauterina: "), T("durante la gestación el feto adopta flexión "
          "total (caderas, rodillas y pies flexionados) para adaptarse al espacio uterino. Una "
          "postura prolongada puede impedir el desarrollo normal de tendones y ligamentos, de "
          "modo que al nacer el pie no recupera su alineación.")],
        [B("Conducta clínica: "), T("según la gravedad, algunas deformidades se corrigen con "
          "terapia/manipulación y yesos seriados (método de Ponseti) o calzado especializado; "
          "otras, más estructuradas, requieren corrección quirúrgica temprana.")],
    ])

    # 3. Esguinces
    d.h2("3. Semiografía del trauma: esguinces y mecanismos de lesión")
    d.p(segments=[T("Como en la rodilla, el diagnóstico depende de reconstruir el mecanismo. Ante "
                    "un trauma agudo de tobillo hay que interrogar la dirección del movimiento forzado.")])
    d.table(
        ["Mecanismo", "Dirección del pie", "Ligamentos en riesgo", "Frecuencia / gravedad"],
        [
            ["Inversión", "La planta mira hacia la línea media (supinación)",
             "Complejo LATERAL: peroneoastragalino anterior (LPAA), peroneocalcáneo (LPC), peroneoastragalino posterior",
             "El MÁS frecuente"],
            ["Eversión", "El pie se dobla hacia afuera (pronación)",
             "Complejo MEDIAL: ligamento deltoideo",
             "Menos frecuente, pero tiende a ser más grave"],
        ],
        widths=[1300, 2700, 3400, 1400],
        caption="Cuadro 11. Mecanismos del esguince de tobillo",
        first_col_bold=True,
    )
    d.box("perla", [
        [B("Pregunta clave: "), T("«¿hacia dónde se le dobló el pie, hacia adentro o hacia "
           "afuera?». La respuesta orienta qué estructuras pueden estar elongadas, parcialmente "
           "rotas o desgarradas. Un esguince mal rehabilitado genera INESTABILIDAD CRÓNICA, con "
           "episodios recidivantes ante cualquier irregularidad del terreno.")],
    ])
    d.box("recuerda", [
        [B("Reglas de Ottawa del tobillo: "), T("ayudan a decidir si se necesita radiografía. "
           "Indican imagen si hay dolor en la zona maleolar O en el mediopié Y, además, dolor "
           "óseo en puntos específicos (borde posterior/punta de un maléolo, base del 5.º "
           "metatarsiano o escafoides) o incapacidad para cargar peso (4 pasos).")],
    ])

    # 4. Fracturas por aplastamiento
    d.h2("4. Fracturas por aplastamiento")
    d.box("ejemplo", [
        [B("Contexto: "), T("traumatismos de alta energía —accidentes de tránsito o laborales "
           "(caída de un objeto pesado sobre el pie)—.")],
        [B("Riesgo clínico: "), T("a diferencia del esguince, el aplastamiento conlleva alto "
           "riesgo de fracturas MÚLTIPLES de metatarsianos o huesos del tarso, con compromiso de "
           "los arcos del pie y de las partes blandas (riesgo de síndrome compartimental). "
           "Requiere evaluación radiológica inmediata.")],
    ])

    # 5. Inspección dinámica
    d.h2("5. Inspección dinámica: marcha y torsiones óseas")
    d.box("teoria", [
        [B("Torsiones femorales y tibiales: "), T("alteraciones del eje rotacional del hueso que "
           "modifican la orientación del pie en la marcha.")],
        [B("Marcha cruzada o «en tijera»: "), T("una rotación del eje obliga a girar el pie de "
           "forma compensatoria, con tendencia a cruzar las piernas al caminar.")],
        [B("Rotaciones del pie: "), T("frecuentemente se observa que el pie apunta hacia adentro "
           "(marcha convergente, in-toeing) por torsión tibial interna o anteversión femoral "
           "aumentada.")],
    ])
    d.box("ejemplo", [
        [B("Desarrollo pediátrico: "), T("muchas torsiones y las desviaciones en varo/valgo "
           "forman parte de las fases NORMALES del desarrollo psicomotor; los niños atraviesan "
           "periodos de genu varo (lactante), genu valgo (preescolar) y torsiones fisiológicas "
           "antes de alcanzar la alineación adulta. La mayoría se resuelve espontáneamente.")],
    ])

    # 6. Calzado y callosidades
    d.h2("6. Análisis del calzado y de las callosidades")
    d.box("perla", [
        [B("«Perla clínica» del calzado: "), T("si el paciente acude con zapatos usados, "
           "inspeccionar el patrón de DESGASTE de la suela revela dónde se concentra la carga.")],
    ])
    d.table(
        ["Patrón de desgaste de la suela", "Interpretación"],
        [
            ["Punta y talón (parte posterior)", "Marcha estándar / fisiológica"],
            ["Cara medial (interna)", "Apoyo en pronación (tendencia al borde interno)"],
            ["Cara lateral (externa)", "Apoyo en supinación / lateralizado"],
        ],
        widths=[4200, 4600],
        caption="Cuadro 12. Lectura del desgaste del calzado",
        first_col_bold=True,
    )
    d.box("teoria", [
        [B("Hiperqueratosis plantar (callosidades): "), T("la piel «habla» sobre la distribución "
           "de la carga; las callosidades marcan apoyo crónico y fricción.")],
        [B("Distribución fisiológica: "), T("mayor queratosis en el TALÓN y sobre las "
           "articulaciones metatarsofalángicas del 1.er y 2.º dedos.")],
        [B("Hallazgo patológico: "), T("callosidades gruesas en el resto de los dedos o en el "
           "arco indican anatomía alterada o distribución anormal de cargas (p. ej., pie cavo, "
           "metatarsalgia).")],
    ])

    # 7. Morfología: pie plano/cavo
    d.h2("7. Morfología del pie: pie plano, pie cavo y huella plantar")
    d.box("semiotecnia", [
        [B("Condiciones: "), T("paciente descalzo (sin medias) y en bipedestación, con apoyo "
           "firme. El arco longitudinal medial se evalúa en VISTA LATERAL, observando el espacio "
           "entre la piel del mediopié y el suelo. La huella plantar (podoscopio o pedigrafía) "
           "objetiva el apoyo.")],
    ])
    d.table(
        ["Tipo", "Arco longitudinal medial", "Huella plantar", "Apoyo / clínica"],
        [
            ["Pie normal (cavo fisiológico)", "Presente y armónico",
             "Istmo medio estrecho (escotadura medial conservada)", "Distribución equilibrada de la carga"],
            ["Pie plano", "Disminuido o ausente (colapso del arco)",
             "Istmo ancho; en grados 2-3 el mediopié apoya por completo y desaparece la escotadura",
             "Grado 1: arco perceptible pero bajo. Grados 2-3: arco ausente"],
            ["Pie cavo", "Excesivamente pronunciado",
             "Istmo muy estrecho o interrumpido (huella «en dos islas»)",
             "Apoyo extremo en metatarsofalángicas y talón; metatarsalgia y dolor en bipedestación prolongada"],
        ],
        widths=[1900, 2400, 2600, 1900],
        caption="Cuadro 13. Morfología del arco plantar y huella",
        first_col_bold=True,
    )

    # 8. Evaluación neurológica
    d.h2("8. Evaluación neurológica del pie (raíces L4–S2)")
    d.p(segments=[T("El examen del pie consolida la valoración de las raíces lumbosacras, "
                    "integrando fuerza motora, sensibilidad por dermatomas y reflejos.")])

    d.h3("Evaluación motora")
    d.box("teoria", [
        [B("Dorsiflexión (extensión del tobillo y dedos): "), T("depende de L4-L5 (tibial "
           "anterior, extensores). Su fallo produce el «pie caído» (estepaje), típico de "
           "lesión de L5 o del nervio peroneo común.")],
        [B("Flexión plantar (ponerse de puntas): "), T("depende de S1-S2 (tríceps sural, vía "
           "nervio tibial posterior). Su debilidad impide caminar/elevarse en puntas.")],
    ])

    d.h3("Evaluación sensitiva: dermatomas del pie")
    d.table(
        ["Raíz", "Zona de sensibilidad «exclusiva» en el pie", "Reflejo asociado"],
        [
            ["L4", "Cara MEDIAL (interna) del pie y maléolo medial", "Rotuliano (patelar)"],
            ["L5", "Dorso del pie, zona central (hasta el 1.er espacio interdigital / hallux)", "(sin reflejo propio fiable)"],
            ["S1", "Cara LATERAL (externa) del pie y planta", "Aquíleo (aquiliano)"],
        ],
        widths=[1100, 5500, 2200],
        caption="Cuadro 14. Dermatomas y reflejos del pie",
        first_col_bold=True,
    )

    d.h3("Correlación clínica: pie vs. mano")
    d.p(segments=[T("En el pie nos guiamos por raíces (L4-S1); en la mano, por nervios "
                    "periféricos. Comparación de zonas autónomas (las más exclusivas):")])
    d.table(
        ["Nervio (mano)", "Zona autónoma / de evaluación más exclusiva"],
        [
            ["Radial", "Dorso de la mano, 1.er espacio interdigital (entre pulgar e índice)"],
            ["Cubital", "5.º dedo y mitad cubital del 4.º dedo"],
            ["Mediano", "Cara palmar de los tres primeros dedos; punto más exclusivo: pulpejo del 2.º dedo (índice)"],
        ],
        widths=[2000, 6800],
        caption="Cuadro 15. Zonas autónomas de los nervios de la mano (referencia comparativa)",
        first_col_bold=True,
    )

    # 9. Palpación y maniobras de tobillo
    d.h2("9. Palpación y maniobras de estabilidad del tobillo")

    d.h3("Palpación de puntos clave")
    d.box("semiotecnia", [
        [B("Túnel del tarso: "), T("se localiza el maléolo MEDIAL y se palpa por debajo y por "
           "detrás de él. En ese canal osteofibroso discurre el nervio tibial posterior. El dolor "
           "o las parestesias a la presión/percusión (signo de Tinel local) sugieren síndrome "
           "del túnel tarsiano (atrapamiento nervioso).")],
        [B("Articulaciones metatarsofalángicas: "), T("palpar cada cabeza metatarsiana buscando "
           "dolor, callosidades plantares o desalineación de los dedos.")],
    ])

    d.h3("Maniobras de estabilidad")
    d.box("semiotecnia", [
        [B("Bostezos del tobillo (varo y valgo forzado): "), T("se sujeta el pie y el tobillo y "
           "se fuerza la desviación en varo (estresa los ligamentos LATERALES) o en valgo "
           "(estresa el deltoideo MEDIAL). Una apertura excesiva o sensación de que el ligamento "
           "«cede» confirma inestabilidad.")],
        [B("Cajones del tobillo (cajón anterior del astrágalo): "), T("se fija la pierna "
           "(tibia/peroné) con una mano y con la otra se sujeta el retropié (calcáneo/astrágalo), "
           "desplazándolo hacia adelante y hacia atrás. Un desplazamiento anormal del astrágalo "
           "respecto a la mortaja indica insuficiencia del LPAA (cajón anterior) u otros "
           "ligamentos.")],
    ])
    d.box("recuerda", [
        [T("Las maniobras de tobillo son análogas a las de la rodilla (bostezos = colaterales; "
           "cajones = estabilidad anteroposterior). Comparar siempre con el lado sano.")],
    ])

    # 10. Patologías prevalentes
    d.h2("10. Patologías prevalentes del antepié y el retropié")
    d.box("teoria", [
        [B("Hallux valgus («juanete»): "), T("desviación LATERAL (en valgo) del primer dedo "
           "hacia los demás, con prominencia ósea medial muy marcada en la 1.ª articulación "
           "metatarsofalángica (exostosis + bursitis). La zona presenta eritema e inflamación "
           "por la fricción con el calzado; causa dolor e incapacidad funcional.")],
        [B("Neuroma de Morton: "), T("engrosamiento fibroso (perineural) del nervio digital "
           "plantar, clásicamente en el 3.er espacio interdigital (entre el 3.er y 4.º dedos). "
           "Cursa con dolor lancinante y urente al caminar; a veces se palpa un resalto o «masa» "
           "que reproduce el dolor (signo de Mulder).")],
        [B("Espolón calcáneo / fascitis plantar: "), T("dolor en el talón, típicamente en la "
           "inserción de la fascia plantar sobre el calcáneo; característico el dolor con los "
           "primeros pasos de la mañana.")],
    ])
    d.table(
        ["Entidad", "Localización", "Síntoma clave"],
        [
            ["Hallux valgus", "1.ª metatarsofalángica (medial)", "Prominencia dolorosa + eritema por roce"],
            ["Neuroma de Morton", "3.er espacio interdigital", "Dolor lancinante/urente al caminar; signo de Mulder"],
            ["Espolón calcáneo / fascitis plantar", "Inserción de la fascia en el calcáneo", "Talalgia, peor con los primeros pasos del día"],
        ],
        widths=[2600, 3000, 3200],
        caption="Cuadro 16. Patologías dolorosas frecuentes del pie",
        first_col_bold=True,
    )
