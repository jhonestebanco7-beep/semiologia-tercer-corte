# -*- coding: utf-8 -*-
"""Parte III — Semiología de la rodilla."""
from docxgen import B, I, T


def build(d):
    d.page_break()
    d.h1("Parte III. Semiología de la rodilla")
    d.p(segments=[T("La rodilla es la articulación más grande del cuerpo. Funcionalmente es una "
                    "tróclea (bisagra) con un componente de rotación, integrada por las "
                    "articulaciones femorotibial y femoropatelar. Su estabilidad depende de un "
                    "complejo cápsulo-ligamentario (ligamentos cruzados y colaterales), los "
                    "meniscos y el aparato extensor. Es la articulación que con más frecuencia se "
                    "lesiona en traumatología deportiva.")])

    # 1. Motivos de consulta / fenomenología
    d.h2("1. Motivos de consulta y fenomenología propia de la rodilla")
    d.p(segments=[T("Además del trauma (causa principal), el dolor, las deformidades, los tumores, "
                    "el edema y las alteraciones de la marcha, la rodilla tiene síntomas "
                    "característicos que el examinador debe interrogar con precisión:")])
    d.box("teoria", [
        [B("Bloqueos: "), T("limitación mecánica SÚBITA («algo frena el movimiento») que impide "
          "completar la flexión o la extensión. Sugiere cuerpos libres intraarticulares o "
          "lesiones meniscales en «asa de cubo» que se interponen en la articulación.")],
        [B("Fallos o «falseos» (giving way): "), T("sensación subjetiva de inestabilidad: la "
          "rodilla «se va» o «se desacomoda» al apoyar, sin luxación completa. Signo cardinal de "
          "insuficiencia ligamentaria (p. ej., lesión del LCA).")],
        [B("Ruidos anormales (crepitación/«traqueteo»): "), T("chasquidos o crujidos al flexionar "
          "o subir escaleras. Orientan a patología degenerativa (artrosis, condropatía "
          "femoropatelar) o lesión del cartílago.")],
    ])

    # 2. Mecanismos de trauma
    d.h2("2. Mecanismos de trauma y correlación anatómica")
    d.p(segments=[T("La física del trauma predice la estructura lesionada; por eso es "
                    "imprescindible reconstruir el mecanismo exacto de la lesión.")])
    d.table(
        ["Mecanismo de la lesión", "Estructura típicamente lesionada"],
        [
            ["Valgo forzado (impacto en cara lateral, pie alejado de la línea media)", "Ligamento colateral MEDIAL (LCM)"],
            ["Varo forzado (impacto en cara medial, pierna «arqueada»)", "Ligamento colateral LATERAL (LCL)"],
            ["Rotación/pivote con el pie fijo en el suelo", "Meniscos (y a menudo LCA)"],
            ["Hiperextensión forzada", "Ligamento cruzado POSTERIOR (LCP)"],
            ["Trauma directo anterior (golpe frontal)", "Fractura de rótula y/o lesión del LCA"],
        ],
        widths=[5200, 3600],
        caption="Cuadro 7. Mecanismo de trauma y estructura lesionada en la rodilla",
        first_col_bold=True,
    )
    d.box("ejemplo", [
        [B("Tríada infausta (de O'Donoghue): "), T("un valgo-rotación (típico del fútbol) puede "
          "lesionar simultáneamente LCA + LCM + menisco medial. Ante todo trauma, completar la "
          "semiografía: localización, inicio (súbito vs. gradual), factores agravantes/atenuantes "
          "y respuesta a analgésicos.")],
    ])

    # 3. Inspección: ejes
    d.h2("3. Inspección estática: ejes y alineación")
    d.box("semiotecnia", [
        [B("Sistemática: "), T("inspeccionar en tres planos —vistas anterior, lateral y "
          "posterior— valorando la alineación del fémur respecto a la rótula y la tibia.")],
    ])
    d.table(
        ["Deformidad", "Plano", "Descripción"],
        [
            ["Genu valgo", "Frontal", "Las rodillas se aproximan a la línea media y los tobillos se separan: piernas «en X»"],
            ["Genu varo", "Frontal", "Las rodillas se separan de la línea media: piernas «en paréntesis» o arqueadas"],
            ["Genu recurvatum", "Sagital", "Hiperextensión: la rodilla se proyecta hacia atrás"],
            ["Genu flexum (antecurvatum)", "Sagital", "Flexión fija: la rodilla no completa la extensión"],
        ],
        widths=[2300, 1300, 5200],
        caption="Cuadro 8. Desviaciones de los ejes de la rodilla",
        first_col_bold=True,
    )
    d.box("teoria", [
        [B("El ángulo Q y las diferencias por sexo: "), T("el ángulo Q se forma entre el eje del "
          "cuádriceps (EIAS → centro de la rótula) y el eje del tendón rotuliano (rótula → "
          "tuberosidad anterior de la tibia). La pelvis femenina, más ancha, aumenta la "
          "inclinación del fémur hacia la línea media y eleva el ángulo Q (≈ 18° en mujeres "
          "frente a ≈ 13° en hombres). Un ángulo Q aumentado lateraliza la tracción sobre la "
          "rótula y predispone a inestabilidad y síndrome de dolor femoropatelar.")],
    ])

    # 4. Tejidos blandos
    d.h2("4. Inspección de tejidos blandos y derrame articular")
    d.box("semiotecnia", [
        [B("Búsqueda de asimetría de volumen: "), T("comparar ambas rodillas. En el derrame "
          "articular, la rodilla se ve «insuflada» o globalmente hinchada y se BORRAN los "
          "pliegues anatómicos normales que rodean la rótula (depresiones parapatelares) por la "
          "distensión capsular.")],
    ])
    d.box("teoria", [
        [B("Naturaleza del líquido (diagnóstico diferencial del derrame): "),
         T("líquido sinovial (sinovitis), sangre/hemartrosis (lesión del LCA, fractura "
           "osteocondral) o pus (artritis séptica). Plantear también bursitis o malposición "
           "rotuliana que altere el relieve.")],
    ])

    d.h3("Quiste de Baker (poplíteo)")
    d.box("teoria", [
        [B("Fisiopatología: "), T("distensión quística de la bursa gastrocnemio-semimembranosa, "
          "que comunica con la articulación y acumula líquido seroso por una patología "
          "intraarticular subyacente (p. ej., gonartrosis, lesión meniscal).")],
        [B("Clínica: "), T("dolor en el hueco poplíteo y masa palpable de aparición progresiva "
          "en la región posterior de la rodilla. El abordaje inicial puede incluir el drenaje "
          "por punción, además de tratar la causa intraarticular.")],
    ])

    d.h3("Bursitis de rodilla y correlación ocupacional")
    d.p(segments=[T("Existen zonas de fricción crítica en la cara anterior que predisponen a la "
                    "inflamación de las bolsas serosas (bursitis), análogamente a la bursitis "
                    "olecraniana del codo.")])
    d.table(
        ["Tipo de bursitis", "Apodo histórico", "Localización / mecanismo"],
        [
            ["Prerrotuliana", "«Rodilla de la sirvienta» (housemaid's knee)",
             "Apoyo directo sobre la rótula (fregar el suelo de rodillas); inflamación superficial anterior a la patela"],
            ["Infrarrotuliana", "«Rodilla de la monja» (clergyman's knee)",
             "Postura de oración prolongada en flexión; la carga se desplaza al tendón rotuliano y la tuberosidad tibial"],
        ],
        widths=[1900, 2900, 4000],
        caption="Cuadro 9. Bursitis anteriores de la rodilla y su correlación ocupacional",
        first_col_bold=True,
    )

    # 5. Movilidad
    d.h2("5. Semiotecnia de la movilidad de la rodilla")
    d.box("semiotecnia", [
        [B("Flexión y extensión: "), T("se exploran habitualmente en decúbito dorsal. Rango "
          "normal ≈ 0° de extensión a 130°–140° de flexión. Valorar el rango y la presencia de "
          "crepitación o «traqueteo».")],
    ])
    d.box("perla", [
        [B("Error frecuente al evaluar la ROTACIÓN: "), T("si se intenta valorar la rotación con "
          "el paciente en decúbito dorsal girando la pierna, en realidad se moviliza la CADERA, "
          "no la rodilla.")],
    ])
    d.box("semiotecnia", [
        [B("Técnica correcta para aislar la rotación de la rodilla (decúbito ventral):")],
        [T("1. El paciente se coloca boca abajo (prono).")],
        [T("2. Se flexiona la rodilla a 90° (el pie apunta al techo).")],
        [T("3. El examinador FIJA el muslo contra la camilla para anular el movimiento de la cadera.")],
        [T("4. Se toma el pie y se desplaza hacia los lados (rotación interna y externa); el "
           "movimiento se transmite directamente a la articulación femorotibial.")],
    ])
    d.box("teoria", [
        [B("Mediciones complementarias: "), T("medir longitud y PERÍMETROS de los muslos "
          "(p. ej., a 10-15 cm del polo superior de la rótula) en ambos lados para detectar "
          "hipotrofia del cuádriceps secundaria a patología crónica o desuso por dolor.")],
    ])

    # 6. Maniobras: rótula
    d.h2("6. Maniobras de evaluación de la rótula")

    d.h3("A. Signo del témpano (choque/peloteo rotuliano)")
    d.box("teoria", [
        [B("Analogía: "), T("equivale al signo del témpano abdominal en la ascitis. Aquí la "
          "rótula «flota» sobre el derrame y, al presionarla, choca contra el fémur y rebota.")],
    ])
    d.box("semiotecnia", [
        [B("Posición: "), T("decúbito dorsal con la rodilla en extensión completa.")],
        [B("Técnica: "), T("con una mano se comprime el fondo de saco suprarrotuliano "
          "(desplazando el líquido hacia el centro); con un dedo de la otra mano se presiona "
          "bruscamente la rótula contra el fémur.")],
    ])
    d.box("patologico", [[T("Positivo (derrame moderado-importante): se percibe que la rótula "
                            "desciende, choca contra el fémur y rebota («peloteo»).")]])
    d.box("normal", [[T("Sin derrame no hay peloteo: la rótula está en contacto directo con el "
                        "fémur y no se desplaza.")]])

    d.h3("B. Prueba de aprensión de Fairbank (inestabilidad rotuliana)")
    d.box("semiotecnia", [
        [B("Objetivo: "), T("evaluar inestabilidad o luxación recidivante de rótula.")],
        [B("Técnica: "), T("con la rodilla relajada (ligera flexión), el examinador empuja la "
          "rótula hacia LATERAL con los pulgares mientras pide flexionar lentamente la rodilla.")],
    ])
    d.box("patologico", [[T("Signo del temor POSITIVO: ante el desplazamiento lateral, el "
                            "paciente con luxación previa muestra dolor/aprensión y, de forma "
                            "instintiva, contrae el cuádriceps o detiene la maniobra con su mano "
                            "para proteger la articulación.")]])

    # 7. Ligamentos cruzados
    d.h2("7. Estabilidad anteroposterior: ligamentos cruzados")
    d.p(segments=[T("Las pruebas de «cajón» reciben su nombre por la analogía con abrir o cerrar "
                    "el cajón de un mueble. Evalúan el desplazamiento anteroposterior de la tibia "
                    "respecto al fémur.")])

    d.h3("A. Cajón anterior (LCA)")
    d.box("semiotecnia", [
        [B("Posición: "), T("decúbito dorsal, cadera a 45° y rodilla flexionada a 90°, pie "
          "apoyado en la camilla. El examinador se sienta suavemente sobre el dorso del pie para "
          "fijarlo.")],
        [B("Técnica: "), T("se abraza la tibia proximal con ambas manos, pulgares en la "
          "interlínea, y se tracciona firmemente hacia adelante (hacia el examinador).")],
    ])
    d.box("patologico", [[T("Desplazamiento anterior excesivo de la tibia (aparece un «escalón» "
                            "o resalto), comparado con el lado sano → lesión del LCA.")]])

    d.h3("B. Cajón posterior (LCP)")
    d.box("semiotecnia", [
        [B("Posición: "), T("idéntica al cajón anterior (rodilla a 90°, pie fijo).")],
        [B("Técnica: "), T("se EMPUJA la tibia hacia atrás.")],
        [B("Variante simple (signo del escalón posterior / sag sign): "), T("con ambas rodillas "
          "flexionadas y los pies apoyados, se observa de perfil si la tibia del lado afecto "
          "«cae» hacia atrás por gravedad.")],
    ])
    d.box("patologico", [[T("Desplazamiento posterior anormal de la tibia bajo el fémur → lesión del LCP.")]])

    d.h3("C. Prueba de Lachman (la más sensible para el LCA)")
    d.box("semiotecnia", [
        [B("Posición: "), T("decúbito dorsal con la rodilla en ligera flexión de 20°–30° (clave "
          "que la diferencia de los cajones a 90°). Es especialmente útil en la fase aguda.")],
        [B("Técnica: "), T("una mano fija el fémur distal y la otra sujeta la tibia proximal; se "
          "realiza un desplazamiento anterior rápido y firme de la tibia.")],
    ])
    d.box("patologico", [[T("Desplazamiento anterior aumentado con tope final BLANDO (impreciso) "
                            "→ insuficiencia del LCA. Comparar SIEMPRE con la rodilla sana para "
                            "definir la laxitud basal del paciente.")]])

    # 8. Meniscos y colaterales
    d.h2("8. Evaluación de meniscos y ligamentos colaterales")

    d.h3("A. Palpación de la interlínea articular")
    d.box("semiotecnia", [
        [B("Técnica: "), T("con la rodilla en ligera flexión se localiza con los dedos la unión "
          "fémoro-tibial; al flexionar se hace más evidente la «hendidura» de la interlínea en "
          "las caras medial y lateral. Se presiona firmemente sobre la interlínea.")],
        [B("Hallazgo: "), T("dolor agudo a la presión sobre la interlínea medial o lateral → "
          "lesión/inflamación del menisco correspondiente.")],
    ])

    d.h3("B. Maniobra de Apley (compresión y distracción)")
    d.box("perla", [
        [T("No confundir con la maniobra de Apley del hombro (manguito rotador): son pruebas "
           "homónimas distintas.")],
    ])
    d.box("semiotecnia", [
        [B("Posición: "), T("decúbito ventral con la rodilla flexionada a 90°.")],
        [B("Fase de compresión: "), T("el examinador empuja el talón hacia abajo (axial), "
          "comprimiendo los meniscos entre tibia y cóndilos, mientras rota el pie interna y "
          "externamente.")],
        [B("Fase de distracción/tracción: "), T("se tracciona la pierna hacia arriba (liberando "
          "los meniscos) y se repiten las rotaciones.")],
    ])
    d.box("teoria", [
        [B("Interpretación: "), T("dolor en la COMPRESIÓN que MEJORA con la tracción → lesión "
          "MENISCAL. Dolor en ambas fases (compresión y tracción) → patología "
          "ligamentaria/capsular o condropatía.")],
        [B("Regla del talón: "), T("si al comprimir y rotar el talón apunta hacia AFUERA y duele "
          "→ menisco LATERAL; si el talón apunta hacia ADENTRO y duele → menisco MEDIAL.")],
    ])

    d.h3("C. Maniobra de McMurray")
    d.box("semiotecnia", [
        [B("Posición: "), T("decúbito dorsal; se flexionan al máximo la cadera y la rodilla. Una "
          "mano palpa la interlínea y la otra sujeta el talón.")],
        [B("Menisco MEDIAL (interno): "), T("rotación EXTERNA del pie + extensión progresiva.")],
        [B("Menisco LATERAL (externo): "), T("rotación INTERNA del pie + extensión progresiva.")],
        [B("Hallazgo: "), T("resalto, chasquido palpable/audible o dolor en la interlínea durante "
          "la extensión → desgarro del menisco evaluado.")],
    ])

    d.h3("D. Pruebas de estabilidad lateral: los «bostezos»")
    d.box("semiotecnia", [
        [B("Bostezo medial (valgo forzado → ligamento colateral MEDIAL): "), T("con la rodilla "
          "en extensión (y repitiendo a ~20-30° de flexión), una mano apoya en la cara LATERAL "
          "de la rodilla y la otra lleva el tobillo hacia afuera, forzando el valgo. Apertura "
          "anormal de la interlínea medial (con «hueco» palpable) → lesión del LCM.")],
        [B("Bostezo lateral (varo forzado → ligamento colateral LATERAL): "), T("fuerza inversa: "
          "apoyo en la cara MEDIAL y tracción del tobillo hacia adentro, forzando el varo. "
          "Apertura anormal de la interlínea lateral → lesión del LCL.")],
    ])
    d.box("recuerda", [
        [T("Comparar siempre con la rodilla contralateral sana: solo así se distingue una "
           "apertura patológica de la laxitud fisiológica propia del paciente. La exploración a "
           "0° y a 20-30° ayuda a separar lesión aislada del colateral (se abre a 30°) de lesión "
           "combinada con cruzados/cápsula (se abre también en extensión completa).")],
    ])
