# -*- coding: utf-8 -*-
"""Parte I — Semiología de la columna vertebral."""
from docxgen import B, I, T


def build(d):
    d.page_break()
    d.h1("Parte I. Semiología de la columna vertebral")
    d.p(segments=[T("La columna es el eje del esqueleto axial. Su exploración integra la "
                    "inspección de las curvaturas en los tres planos, la palpación y percusión "
                    "de los reparos óseos, las maniobras de medición y la valoración de las "
                    "raíces nerviosas lumbosacras y de la articulación sacroilíaca.")])

    # 1. Curvaturas y desviaciones
    d.h2("1. Curvaturas fisiológicas y planos de observación")
    d.p(segments=[
        T("La columna presenta cuatro curvaturas sagitales fisiológicas que se alternan para "
          "amortiguar cargas y mantener el equilibrio: "),
        B("lordosis cervical"), T(" (cóncava hacia atrás), "),
        B("cifosis dorsal"), T(" (convexa hacia atrás), "),
        B("lordosis lumbar"), T(" (cóncava hacia atrás) y "),
        B("cifosis sacrococcígea"), T(" (convexa hacia atrás). En el plano frontal, la columna "
          "normal es rectilínea.")
    ])
    d.box("teoria", [
        [B("Definiciones clave (según la orientación de la concavidad/convexidad):")],
        [B("Lordosis: "), T("curvatura de concavidad posterior. Fisiológica en los segmentos "
          "cervical y lumbar. Su acentuación es la hiperlordosis.")],
        [B("Cifosis: "), T("curvatura de convexidad posterior. Fisiológica en los segmentos "
          "torácico y sacro. Su acentuación es la hipercifosis o «dorso curvo».")],
        [B("Escoliosis: "), T("desviación lateral del eje en el plano frontal, casi siempre "
          "acompañada de rotación vertebral (deformidad tridimensional).")],
    ])

    d.h3("Planos correctos de exploración")
    d.box("semiotecnia", [
        [B("Vista posterior (de espaldas): "), T("plano para evaluar la ESCOLIOSIS. Se observa "
          "si la línea de apófisis espinosas se desvía a la derecha o a la izquierda del plano "
          "medio. Error frecuente: pretender valorar la escoliosis de perfil.")],
        [B("Vista lateral (de perfil): "), T("plano para evaluar CIFOSIS y LORDOSIS, que son "
          "desviaciones anteroposteriores (sagitales). Aquí se aprecia el «encorvamiento» de "
          "una giba dorsal.")],
        [B("Vista anterior: "), T("complementa la búsqueda de asimetrías de hombros, tórax y pelvis.")],
    ])
    d.table(
        ["Desviación", "Plano", "Vista para explorarla", "Definición"],
        [
            ["Escoliosis", "Frontal", "Posterior", "Desviación lateral (con rotación) del eje"],
            ["Cifosis / hipercifosis", "Sagital", "Lateral", "Acentuación de la convexidad posterior"],
            ["Lordosis / hiperlordosis", "Sagital", "Lateral", "Acentuación de la concavidad posterior"],
        ],
        widths=[2200, 1300, 2200, 3300],
        caption="Cuadro 1. Desviaciones del eje vertebral y plano de exploración",
        first_col_bold=True,
    )

    # 2. Semiografía del dolor
    d.h2("2. Semiografía del dolor vertebral")
    d.p(segments=[T("El dolor es el principal motivo de consulta raquídeo. Caracterizarlo "
                    "(semiografía) orienta su origen y gravedad. Conviene precisar localización, "
                    "irradiación, tipo, intensidad, factores agravantes/atenuantes, horario "
                    "(mecánico vs. inflamatorio) y síntomas acompañantes.")])
    d.box("teoria", [
        [B("Según la localización topográfica:")],
        [B("Dolor vertebral (axial): "), T("se proyecta sobre la propia apófisis espinosa / "
          "cuerpo vertebral. Sugiere compromiso óseo (fractura, infección, tumor) o discal.")],
        [B("Dolor paravertebral: "), T("asienta sobre la musculatura de sostén. Típico de "
          "contracturas y sobrecarga mecánica.")],
        [B("Dolor referido / irradiado: "), T("se propaga a distancia siguiendo un dermatoma "
          "(dolor radicular). La irradiación metamérica orienta a compromiso de una raíz nerviosa.")],
    ])
    d.box("recuerda", [
        [B("Patrón mecánico vs. inflamatorio: "), T("el dolor MECÁNICO mejora con el reposo y "
          "empeora con la actividad; el dolor INFLAMATORIO (p. ej., espondiloartritis) empeora "
          "con el reposo, predomina en la madrugada, cursa con rigidez matutina prolongada "
          "(> 30 min) y mejora con el movimiento.")],
    ])

    # 3. Inspección estática
    d.h2("3. Inspección estática: asimetrías y signos indirectos")
    d.p(segments=[T("Con el paciente en posición anatómica y desde las vistas anterior, "
                    "posterior y lateral, se buscan signos indirectos de patología raquídea o "
                    "de los miembros.")])

    d.h3("Asimetría de hombros")
    d.p(segments=[
        T("Un desnivel en la altura de los hombros es un signo cardinal que puede sugerir "
          "escoliosis. Sin embargo, "), B("no todo hombro descendido es escoliosis"),
        T("; debe hacerse diagnóstico diferencial.")
    ])
    d.box("ejemplo", [
        [B("Diagnóstico diferencial del «hombro caído»:")],
        [B("Actitud antálgica: "), T("el paciente desciende el hombro de forma voluntaria o "
          "refleja para descomprimir una estructura dolorosa.")],
        [B("Parálisis del nervio espinal accesorio (XI par): "), T("denerva el trapecio, que se "
          "aplana; el muñón del hombro se ve descendido respecto al lado sano.")],
        [B("Patología local del hombro: "), T("luxación acromioclavicular, fracturas o pérdida "
          "del contorno deltoideo por lesiones traumáticas.")],
        [B("Escoliosis: "), T("solo tras descartar las causas anteriores y confirmarla con la "
          "maniobra de Adams.")],
    ])

    d.h3("Giba torácica")
    d.p(segments=[T("La giba es una hipercifosis dorsal muy pronunciada. Se evalúa mejor en la "
                    "vista lateral, donde se evidencia la prominencia o «encorvamiento» de la "
                    "espalda. En el adulto mayor obliga a descartar fracturas vertebrales "
                    "osteoporóticas por acuñamiento.")])

    d.h3("Simetría de la pelvis y las caderas")
    d.p(segments=[
        T("Se observa el nivel de las "), B("crestas ilíacas"), T(" y de los "),
        B("pliegues glúteos"), T(". Una asimetría puede deberse a: (1) un problema intrínseco de "
        "la pelvis o de la columna; o (2), muy frecuentemente, a una "),
        B("dismetría de miembros inferiores"), T(" (acortamiento de una pierna), que inclina la "
        "pelvis y desvía secundariamente la columna.")
    ])

    # 4. Marcha
    d.h2("4. Exploración dinámica: la marcha y la valoración radicular")
    d.box("semiotecnia", [
        [B("Parámetros de la marcha a observar: "), T("longitud y altura del paso, simetría, "
          "anchura de la base de sustentación, postura de cabeza y tronco, y braceo (balanceo "
          "rítmico de los brazos). Se valora si existe cojera y si es dolorosa.")],
    ])
    d.h3("Marcha en puntas y en talones")
    d.box("semiotecnia", [
        [B("Procedimiento: "), T("se pide al paciente que camine apoyándose solo en las puntas "
          "de los pies y, después, solo sobre los talones.")],
        [B("Fundamento: "), T("prueba de cribado de la fuerza de grupos musculares con valor "
          "localizador radicular en el paciente con lumbalgia/lumbociática.")],
    ])
    d.box("teoria", [
        [B("Correlación radicular (regla de alto rendimiento):")],
        [B("Marcha en TALONES (dorsiflexión): "), T("explora L4-L5. Su imposibilidad sugiere "
          "compromiso de L5 (debilidad del tibial anterior → «pie caído»).")],
        [B("Marcha en PUNTAS (flexión plantar): "), T("explora S1. Su imposibilidad sugiere "
          "compromiso de S1 (debilidad del tríceps sural).")],
    ])
    d.box("patologico", [
        [T("Un paciente con lumbalgia INCAPAZ de caminar en puntas o talones tiene confirmación "
           "clínica de compromiso radicular serio (pérdida de fuerza). Es típico de hernias "
           "discales o compresiones nerviosas con afectación motora; constituye un signo de "
           "alarma que exige estudio dirigido.")],
    ])

    # 5. Palpación y percusión
    d.h2("5. Palpación y percusión de la columna")
    d.box("semiotecnia", [
        [B("Posición: "), T("paciente en bipedestación o sentado, con el tronco levemente "
          "flexionado para hacer prominentes las apófisis espinosas.")],
        [B("Palpación de apófisis espinosas: "), T("se recorre cada espinosa de forma "
          "descendente con el pulpejo del pulgar o el índice, con presión firme.")],
        [B("Palpación interespinosa: "), T("entre apófisis, buscando sensibilidad que sugiera "
          "sufrimiento discal o ligamentario.")],
        [B("Palpación paravertebral: "), T("valora contractura y dolor de la musculatura erectora.")],
        [B("Percusión: "), T("golpe suave (con el dedo o el borde cubital del puño) sobre las "
          "espinosas para provocar dolor profundo.")],
    ])
    d.box("normal", [
        [T("La palpación y la percusión de una columna sana son INDOLORAS. La musculatura "
           "paravertebral es simétrica y sin contractura.")],
    ])
    d.box("patologico", [
        [T("El dolor «exquisito» (intenso, localizado y reproducible) a la palpopercusión de "
           "una espinosa orienta a procesos graves: fractura vertebral, espondilodiscitis "
           "(infección), tumor/metástasis o compresión radicular (hernia discal). El dolor "
           "difuso paravertebral con contractura sugiere origen muscular.")],
    ])

    # 6. Reparos anatómicos
    d.h2("6. Reparos anatómicos y triángulo ortopédico lumbar")
    d.p(segments=[T("Los reparos óseos permiten ubicar los niveles vertebrales sin imágenes:")])
    d.table(
        ["Reparo de superficie", "Nivel vertebral aproximado"],
        [
            ["Vértebra prominente (espinosa más saliente del cuello)", "C7"],
            ["Espina (raíz) de la escápula", "T3"],
            ["Ángulo inferior de la escápula", "T7"],
            ["Línea entre los puntos más altos de las crestas ilíacas (línea de Tuffier/Jacoby)", "L4 (espacio L4-L5)"],
            ["Espinas ilíacas posterosuperiores («hoyuelos de Venus»)", "S2"],
        ],
        widths=[5800, 3000],
        caption="Cuadro 2. Reparos de superficie y su nivel vertebral",
        first_col_bold=True,
    )
    d.h3("Triángulo ortopédico lumbar")
    d.box("teoria", [
        [B("Límites: "), T("lateralmente el borde del dorsal ancho (latísimo del dorso) y los "
          "oblicuos; medialmente, la masa de músculos paravertebrales.")],
        [B("Referencias: "), T("vértice superior hacia T12 (inserción de las últimas costillas) "
          "y base hacia las espinas ilíacas posterosuperiores, visibles como dos «hoyuelos» en "
          "personas delgadas.")],
    ])
    d.box("recuerda", [
        [B("Dolor MEDIAL (cerca de la línea media): "), T("orienta a origen en la propia columna "
          "o raíces nerviosas (p. ej., compresión radicular).")],
        [B("Dolor LATERAL (por fuera del triángulo): "), T("habitualmente muscular — contractura "
          "por mala postura o sobreesfuerzo.")],
    ])

    # 7. Maniobras de medición
    d.h2("7. Maniobras de medición de la columna")

    d.h3("A. Signo de la plomada")
    d.box("semiotecnia", [
        [B("Objetivo: "), T("evaluar la alineación global del eje axial en el plano frontal.")],
        [B("Técnica: "), T("se fija el extremo de una plomada (o cinta con un peso) sobre la "
          "apófisis espinosa de C7 y se deja caer libremente a lo largo de la espalda.")],
    ])
    d.box("normal", [[T("La línea de la plomada cae exactamente sobre el pliegue interglúteo: "
                        "el tronco está «balanceado».")]])
    d.box("patologico", [[T("Si la columna está descompensada (p. ej., escoliosis no equilibrada), "
                            "la plomada cae lateral al pliegue interglúteo; la distancia en cm "
                            "cuantifica el desequilibrio.")]])

    d.h3("B. Maniobra/Test de Adams (flexión anterior del tronco)")
    d.box("semiotecnia", [
        [B("Objetivo: "), T("diferenciar una escoliosis ESTRUCTURAL (verdadera) de una actitud "
          "escoliótica postural. Es la prueba de elección.")],
        [B("Técnica: "), T("el paciente, de pie, realiza una flexión anterior del tronco con las "
          "rodillas extendidas y los brazos colgando, juntando las palmas. El examinador observa "
          "la espalda desde atrás (y tangencialmente) a la altura del dorso.")],
    ])
    d.box("patologico", [
        [T("En la escoliosis estructural aparece una GIBA o prominencia costal (rotación "
           "vertebral): el hemitórax del lado de la convexidad se eleva. La giba persiste con la "
           "flexión. Puede objetivarse con un escoliómetro (inclinómetro).")],
    ])
    d.box("normal", [
        [T("En la actitud escoliótica postural, la curva se corrige y NO aparece giba al "
           "flexionar el tronco: ambos hemitórax quedan a la misma altura.")],
    ])

    d.h3("C. Test de Schober (flexibilidad lumbar)")
    d.box("semiotecnia", [
        [B("Objetivo: "), T("medir la expansión/flexibilidad de la columna lumbar en flexión "
          "anterior. Muy útil en el seguimiento de la espondilitis anquilosante.")],
        [B("Técnica (versión clásica): "), T("con el paciente de pie, se marca la unión "
          "lumbosacra (a la altura de las espinas ilíacas posterosuperiores / «hoyuelos») y un "
          "segundo punto 10 cm por encima. Se pide flexión anterior máxima (intentar tocar los "
          "pies) y se vuelve a medir la distancia entre las dos marcas.")],
        [B("Nota: "), T("en la versión modificada se añade un punto 5 cm por debajo del inferior "
          "(distancia inicial de 15 cm). En clase se utilizó la cresta ilíaca/L4 como referencia "
          "del punto inicial; lo esencial es la GANANCIA de longitud entre marcas.")],
    ])
    d.box("normal", [[T("La distancia entre marcas AUMENTA al menos 5 cm (de 10 cm pasa a ≥ 15 cm). "
                        "Refleja una movilidad lumbar conservada.")]])
    d.box("patologico", [[T("Un incremento MENOR de 5 cm indica rigidez/limitación lumbar por "
                            "dolor, contractura intensa o enfermedad inflamatoria (p. ej., "
                            "espondilitis anquilosante).")]])

    d.h3("Diagnóstico diferencial de la escoliosis")
    d.box("ejemplo", [
        [B("No se diagnostica escoliosis solo por ver una columna inclinada. Diferenciar:")],
        [B("Escoliosis estructural (verdadera): "), T("curvas segmentarias y compensadoras "
          "(p. ej., torácica derecha + lumbar izquierda) para mantener el equilibrio; con "
          "rotación vertebral y giba en Adams. PERSISTE al sentarse.")],
        [B("Actitud antálgica/postural: "), T("inclinación global del tronco hacia un lado, por "
          "dolor u otra causa; sin rotación fija.")],
        [B("Prueba en sedestación: "), T("si la desviación que se ve de pie DESAPARECE al sentar "
          "al paciente (se anula el efecto del acortamiento de la pierna), no es escoliosis "
          "estructural, sino una DISMETRÍA de miembros inferiores → se corrige con plantilla o "
          "alza, no con tratamiento de columna.")],
    ])

    # 8. Signos radiculares
    d.h2("8. Signos radiculares: maniobra de Lasègue")
    d.p(segments=[
        T("Aunque el signo de Lasègue se estudia en neurología, es central en la valoración "
          "osteoarticular lumbar porque su causa más frecuente es la "),
        B("compresión radicular mecánica"), T(" (p. ej., hernia discal lumbar).")
    ])
    d.box("teoria", [
        [B("Fisiopatología del dolor radicular: "), T("al elevar el miembro con la rodilla "
          "extendida se tensa y «desliza» el nervio ciático (raíces L4, L5, S1). Si una raíz "
          "está comprimida o inflamada, ese deslizamiento roza con la estructura compresora y "
          "reproduce el dolor irradiado por el trayecto del nervio.")],
    ])
    d.box("semiotecnia", [
        [B("Posición: "), T("paciente en decúbito dorsal (supino); examinador al costado.")],
        [B("Técnica: "), T("se eleva pasivamente el miembro inferior MANTENIENDO LA RODILLA EN "
          "EXTENSIÓN, registrando el ángulo en que aparece el dolor.")],
    ])
    d.box("patologico", [
        [B("Positivo: "), T("aparición del dolor radicular típico (lumbar irradiado al miembro, "
          "con parestesias o «corrientazos») a baja amplitud — clásicamente entre 30° y 70° de "
          "flexión de la cadera (en clase se usó el umbral de 45°). Sugiere irritación radicular "
          "(L5-S1).")],
        [B("Cautela (dudoso/negativo): "), T("si el dolor aparece solo a amplitudes altas "
          "(> 70°) o es un tirón posterior del muslo, suele deberse a retracción de "
          "isquiotibiales o a patología coxofemoral, no a compromiso ciático.")],
    ])
    d.h3("Lasègue sensibilizado (maniobra de Bragard)")
    d.box("semiotecnia", [
        [B("Técnica: "), T("se eleva la pierna hasta JUSTO ANTES del punto de dolor y, en esa "
          "posición, se realiza una dorsiflexión pasiva forzada del pie (llevar la punta hacia "
          "la rodilla).")],
        [B("Interpretación: "), T("la dorsiflexión añade tensión sobre el ciático en toda la "
          "región lumbosacra; si hay compresión, reaparece el dolor agudo irradiado. Confirma "
          "el origen neural del dolor.")],
    ])
    d.box("recuerda", [
        [B("Lasègue contralateral (cruzado): "), T("cuando elevar la pierna SANA reproduce el "
          "dolor en la pierna afectada, es un signo muy específico de hernia discal con "
          "compresión radicular.")],
    ])

    # 9. Articulación sacroilíaca
    d.h2("9. Semiología de la articulación sacroilíaca")
    d.box("teoria", [
        [B("Anatomía y movilidad: "), T("aunque suele considerarse «inmóvil», la sacroilíaca "
          "posee micromovimientos de nutación y contranutación (báscula del sacro) importantes "
          "en la marcha, la actividad sexual y, de manera crítica, en el parto.")],
    ])
    d.box("ejemplo", [
        [B("Contexto del embarazo: "), T("el dolor sacroilíaco es muy frecuente en gestantes por "
          "los cambios mecánicos (crecimiento uterino, hiperlordosis compensadora) y hormonales "
          "(relaxina → laxitud ligamentaria). Se confunde con lumbalgia, por lo que el examen "
          "debe localizar si el dolor es medial (lumbar), sacroilíaco o lateral (cadera).")],
    ])
    d.p(segments=[B("Más que memorizar epónimos, importa entender la mecánica: todas estas "
                    "maniobras buscan ESTRESAR la articulación sacroilíaca para reproducir el dolor.")])

    d.h3("Maniobras de provocación sacroilíaca")
    d.box("semiotecnia", [
        [B("A. Compresión lateral: "), T("paciente en decúbito lateral; el examinador presiona "
          "firmemente hacia abajo sobre la cresta ilíaca. Positivo: dolor sobre la sacroilíaca.")],
        [B("B. Abducción contra resistencia: "), T("en decúbito lateral con la rodilla extendida, "
          "el paciente abduce la pierna mientras el examinador se opone. Positivo: dolor en la "
          "articulación evaluada.")],
        [B("C. Maniobra de Gaenslen: "), T("el paciente abraza contra el pecho la pierna apoyada "
          "(flexión de cadera y rodilla) mientras el examinador lleva la otra pierna a "
          "hiperextensión, estresando la sacroilíaca de ese lado. Precaución: incómoda en "
          "pacientes con mucho dolor y riesgo de caída en camillas estrechas.")],
        [B("D. Maniobras «en libro» (Eriksen / Volkmann): "), T("preferidas por la estabilidad "
          "del paciente en decúbito dorsal.")],
    ])
    d.box("teoria", [
        [B("«Libro abierto» (distracción / presión hacia afuera): "), T("el examinador apoya el "
          "talón de las manos en ambas espinas ilíacas anterosuperiores y empuja hacia afuera; "
          "las articulaciones sacroilíacas se «cierran/aproximan» por detrás → despierta dolor "
          "si hay inflamación.")],
        [B("«Libro cerrado» (compresión / presión hacia adentro): "), T("se empujan las crestas "
          "hacia la línea media; esto separa las estructuras posteriores y, en inflamaciones "
          "intensas, puede incluso aliviar momentáneamente el dolor.")],
    ])

    d.h3("E. Maniobra de Patrick (signo FABERE)")
    d.box("semiotecnia", [
        [B("Significado del nombre: "), T("FABERE = Flexión + ABducción + Rotación Externa "
          "(Flexion, ABduction, External Rotation, Extension).")],
        [B("Técnica: "), T("en decúbito dorsal, se coloca el tobillo del lado a explorar sobre "
          "la rodilla opuesta, formando un «4». El examinador fija la pelvis contralateral "
          "(sobre la EIAS) y presiona suavemente la rodilla flexionada hacia la camilla.")],
        [B("Carácter polivalente: "), T("estresa simultáneamente cadera, sacroilíaca y, según "
          "la respuesta, orienta a compromiso radicular.")],
    ])
    d.table(
        ["Localización del dolor provocado", "Estructura sugerida"],
        [
            ["En la ingle / cara anterior de la cadera", "Patología coxofemoral (articular)"],
            ["En la propia rodilla flexionada", "Patología de la rodilla"],
            ["«Corrientazo» irradiado por la pierna", "Compromiso radicular"],
            ["En la región glútea / posterior (sacra)", "Compromiso de la articulación sacroilíaca"],
        ],
        widths=[5200, 3600],
        caption="Cuadro 3. Interpretación del dolor en la maniobra de Patrick-FABERE",
        first_col_bold=True,
    )
