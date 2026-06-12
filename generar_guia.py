# -*- coding: utf-8 -*-
from docx_builder import Doc, C_PRIMARY, C_ACCENT, C_GREEN, C_RED, C_GREY

d = Doc()

B = lambda t: (t, {"bold": True})
I = lambda t: (t, {"italic": True})
BR = lambda t: (t, {"bold": True, "color": C_RED})
BG = lambda t: (t, {"bold": True, "color": C_GREEN})

# ===================== PORTADA =====================
d.title("GUIA PRACTICA DE SEMIOTECNIA",
        "Exploracion de los Pares Craneales (NC I - XII)")
d.para([B("Para uso en la ronda hospitalaria  -  paso a paso, junto al paciente")], after=40)
d.para([(("Documento de estudio y consulta rapida. Basado en los apuntes de clase del estudiante "
          "(Cediel; Argente & Alvarez) y complementado con semiologia clasica "
          "(Bates, DeJong, Snell) donde el material original estaba incompleto."),
         {"italic": True, "color": C_GREY, "size": 10})], after=60)

d.callout("Como usar esta guia",
          [("Cada par craneal sigue la misma estructura: "), B("Que evaluas"),
           (" -> "), B("Material"), (" -> "), B("Tecnica paso a paso"),
           (" -> "), B("Que es normal"), (" -> "), B("Hallazgos anormales / interpretacion"),
           (". Al final tienes un "), B("CHECKLIST para llevar en la mano"),
           (" y tablas de diferenciacion clave. Las cajas azules son perlas clinicas; "
            "las rojas son signos de alarma.")],
          color=C_ACCENT)

# ===================== MATERIALES =====================
d.h1("Materiales que debes preparar antes de empezar")
d.para([B("Regla de oro: "), "ten todo listo ANTES de tocar al paciente para no interrumpir la exploracion. "
        "Si no tienes algun material, abajo hay alternativas practicas de sala."])
d.table(
    ["Material", "Para que sirve", "Alternativa practica"],
    [
        ["Sustancias olorosas no irritantes (cafe, vainilla, canela)", "NC I (olfato)", "Cualquier olor familiar NO irritante. NUNCA alcohol/amoniaco"],
        ["Cartilla de Snellen (lejos) y Rosenbaum/Jaeger (cerca)", "NC II (agudeza visual)", "App de Snellen en el celular; contar dedos"],
        ["Laminas de Ishihara", "NC II (vision de color)", "App de Ishihara; lapices/hilos de colores"],
        ["Linterna pequena / luz del celular", "NC II-III (pupilas, reflejos), inspeccion oral", "Luz del telefono"],
        ["Oftalmoscopio", "NC II (fondo de ojo)", "-"],
        ["Algodon / torunda / mecha fina", "NC V (tacto), reflejo corneal", "Punta de panuelo de papel doblado"],
        ["Alfiler/palillo (punta y extremo romo)", "NC V (dolor punta-roma)", "Material desechable; nunca reutilizar agujas"],
        ["Tubos con agua fria y caliente", "NC V (temperatura)", "Objeto metalico frio vs. mano tibia"],
        ["Diapason 256/512 Hz", "NC VIII (Weber, Rinne, Schwabach)", "-"],
        ["Soluciones de sabor (dulce, salado, acido, amargo) + hisopos", "NC VII y IX (gusto)", "Azucar, sal, limon, cafe concentrado"],
        ["Tirillas de papel filtro (Schirmer)", "NC VII (lagrimeo)", "Tirilla cortada de filtro de cafe"],
        ["Bajalenguas / abatelenguas", "NC IX-X-XII (boca, velo, reflejo nauseoso)", "-"],
        ["Martillo de reflejos", "Reflejo maseterino y glabelar", "-"],
        ["Guantes", "Reflejo nauseoso, palpacion intraoral", "-"],
    ],
    widths=[1700, 1700, 1600],
)

# ===================== ORDEN Y RECOMENDACIONES =====================
d.h1("Orden sugerido y reglas generales")
d.steps([
    [B("Explica cada maniobra"), " antes de hacerla: mejora la colaboracion y baja la ansiedad."],
    [B("Compara SIEMPRE lado derecho con lado izquierdo."), " La simetria es la clave de todo el examen neurologico."],
    [B("En las pruebas sensitivas, el paciente cierra los ojos"), " y NO le avises cuando aplicas el estimulo (evita que anticipe)."],
    [B("Se delicado con los reflejos"), " (corneal, nauseoso, masetero): un estimulo brusco genera rechazo."],
    ["Registra los hallazgos en el momento o apenas terminas cada par."],
])
d.para([B("Secuencia practica recomendada: "),
        "I -> II -> III/IV/VI (juntos) -> V -> VII -> VIII -> IX/X (juntos) -> XI -> XII."])

d.pagebreak()

# ============================================================
# NC I - OLFATORIO
# ============================================================
d.h1("NC I - Nervio Olfatorio")
d.para([B("Que evaluas: "), "olfato (sensitivo puro). Se explora cada fosa nasal por separado."])
d.h3("Material")
d.bullets(["Frascos con olores no irritantes: cafe, vainilla, canela, clavo, menta."])
d.h3("Semiotecnia paso a paso")
d.steps([
    [B("Verifica primero la permeabilidad nasal: "), "pide al paciente que tape una fosa y respire por la otra. "
     "Si esta obstruida (rinitis, polipos, tabique desviado), NO se puede interpretar como dano neurologico."],
    ["El paciente cierra los ojos y ocluye una fosa nasal (no la misma del lado que estimulas)."],
    ["Acerca el frasco a la fosa abierta y pide que inspire."],
    [B("Pregunta dos cosas: "), "(1) si percibe algun olor, y (2) si puede identificarlo."],
    ["Repite en la fosa contralateral y compara ambos lados."],
])
d.callout("Por que NO usar alcohol ni amoniaco",
          ["Son irritantes del trigemino (V1) y producen sensacion de olor aunque el olfato este abolido. "
           "Una respuesta positiva a ellos NO demuestra olfato intacto: solo prueba que el trigemino funciona."],
          color=C_ACCENT)
d.h3("Hallazgos normales")
d.bullets([[BG("Normal: "), "percibe e identifica olores por ambas fosas de forma simetrica."]],
          color_marker=C_GREEN)
d.h3("Hallazgos anormales e interpretacion")
d.bullets([
    [B("Anosmia/hiposmia: "), "perdida total / disminucion del olfato. Causas: COVID-19, trauma craneal (lamina cribosa), "
     "polipos/rinitis (locales, descartar primero), meningioma del surco olfatorio, Parkinson y Alzheimer precoces."],
    [B("Hiperosmia: "), "migrana, embarazo (1er trimestre), Addison."],
    [B("Parosmia: "), "olor existente se percibe distorsionado (tipico post-COVID). ",
     B("Cacosmia: "), "olor desagradable permanente que otros no perciben."],
    [B("Crisis uncinadas: "), "alucinaciones olfatorias breves y estereotipadas (p. ej. olor a quemado/vainilla) por foco "
     "epileptogeno en el uncus temporal -> sospechar epilepsia temporal y pedir EEG."],
])
d.callout("Perla clinica",
          ["Anosmia unilateral en adulto sin causa local evidente -> pedir RM de base de craneo para descartar "
           "meningioma del surco olfatorio."], color=C_ACCENT)

# ============================================================
# NC II - OPTICO
# ============================================================
d.h1("NC II - Nervio Optico")
d.para([B("Que evaluas: "), "vision (sensitivo). Cuatro componentes: agudeza visual, vision de color, campo visual y fondo de ojo. "
        "Tambien participa como via aferente del reflejo pupilar."])

d.h2("1. Agudeza visual - Cartilla de Snellen (vision lejana)")
d.h3("Semiotecnia paso a paso")
d.steps([
    ["Coloca al paciente a 6 metros (20 pies) de la cartilla, a la altura de sus ojos, bien iluminada y sin contraluz."],
    ["Evalua un ojo a la vez; el otro se ocluye SIN presionar el globo ocular."],
    ["Evalua primero sin lentes y luego con la correccion del paciente."],
    ["Empieza en la linea 20/20 mostrando letras al azar (evita memorizacion y detecta simuladores)."],
    ["Busca la linea mas pequena que el paciente identifique completa."],
    [B("Si no ve la 'E' grande: "), "acerca a 3 m, luego a 1 m. Si no ve a 1 m -> cuenta dedos -> "
     "movimiento de manos -> percepcion de luz -> sin percepcion luminosa (ojo ciego)."],
])
d.callout("Como se lee la agudeza",
          ["Se expresa como fraccion. ", B("20/20 = normal"),
           ". 20/40 = ve a 20 pies lo que una persona normal veria a 40 pies (peor agudeza). 20/10 = mejor que el promedio. "
           "En sistema metrico, 6/6 = normal."], color=C_ACCENT)

d.h2("2. Agujero estenopeico")
d.para(["El paciente mira a traves de un orificio pequeno. ",
        B("Si la agudeza MEJORA -> es un defecto de refraccion"),
        " (miopia, hipermetropia, astigmatismo) corregible con lentes. ",
        B("Si NO mejora -> el problema es del nervio, la retina o los medios opticos"), " (p. ej. catarata)."])

d.h2("3. Vision lejana cuando no hay cartilla / vision cercana")
d.bullets([
    [B("Cerca: "), "tarjeta de Rosenbaum o Jaeger a 35-40 cm (detecta presbicia)."],
    [B("Sin cartilla: "), "contar dedos (anota a que distancia) -> movimiento de mano -> percepcion de luz. ",
     B("Amaurosis"), " = ceguera total."],
])

d.h2("4. Campimetria por confrontacion")
d.h3("Semiotecnia paso a paso")
d.steps([
    ["Sientate frente al paciente a 60-80 cm, con los ojos a la misma altura."],
    [B("Oclusion cruzada: "), "el paciente tapa su ojo derecho y tu tapas tu ojo izquierdo (opuestos), "
     "para usar tu campo visual como referencia."],
    ["Mueve un dedo u objeto desde la periferia hacia el centro en los 4 cuadrantes (superior, inferior, temporal, nasal)."],
    ["El paciente avisa cuando ve el estimulo. Si dudas de su atencion, pidele que diga cuantos dedos ve."],
    ["Explora cada ojo por separado y luego ambos a la vez."],
])
d.para([B("Campo normal aproximado: "), "90 grados temporal, 60 nasal, 50 superior, 70 inferior."])
d.callout("Extincion cortical (negligencia)",
          ["Con estimulos simultaneos en ambos hemicampos, el paciente solo percibe el del lado sano. "
           "El cerebro 'extingue' el lado afectado. Es signo de lesion parietal (negligencia espacial)."],
          color=C_ACCENT)

d.h2("5. Vision de color - Test de Ishihara")
d.steps([
    ["Tapa un ojo a la vez."],
    ["Presenta cada lamina a 75 cm con iluminacion natural."],
    ["El paciente debe identificar el numero/figura en menos de 3 segundos."],
    ["Si no hay Ishihara, usa hilos o lapices de colores y pide que los nombre o agrupe."],
])
d.para([B("Daltonismo mas frecuente: "), "deficiencia rojo-verde (deuteranopia/protanopia). Afecta ~8% de hombres y 0.5% "
        "de mujeres (herencia recesiva ligada al X). El examinador debe conocer su propia vision de color."])

d.h2("6. Fondo de ojo (oftalmoscopia)")
d.para(["Observacion directa de la papila optica y la retina. Busca: nitidez de los bordes de la papila, "
        "relacion arteria/vena, excavacion, hemorragias y exudados. ",
        B("Papiledema"), " (bordes borrosos, papila elevada) sugiere hipertension intracraneal."])

d.h2("Lesiones de la via optica (localizacion -> defecto)")
d.callout("Regla fundamental",
          ["Todo lo que ocurre en el campo visual DERECHO llega al hemisferio IZQUIERDO y viceversa "
           "(desde el quiasma en adelante)."], color=C_ACCENT)
d.table(
    ["Localizacion de la lesion", "Defecto visual"],
    [
        ["Nervio optico (prequiasmatico)", "Ceguera monocular ipsilateral; escotoma central; DPAR (signo de Marcus Gunn)"],
        ["Quiasma optico (central)", "Hemianopsia BItemporal (clasico del adenoma hipofisario)"],
        ["Tracto optico (retroquiasmal)", "Hemianopsia homonima contralateral"],
        ["Radiaciones temporales (asa de Meyer)", "Cuadrantanopsia SUPERIOR homonima contralateral"],
        ["Radiaciones parietales", "Cuadrantanopsia INFERIOR homonima contralateral"],
        ["Corteza occipital (calcarina)", "Hemianopsia homonima contralateral con respeto macular"],
    ],
    widths=[1900, 3100],
)
d.callout("DPAR - prueba del swing de la linterna",
          ["Ilumina un ojo, pasa la luz al otro y vuelve, ritmicamente. Si al iluminar el ojo enfermo la pupila se "
           "DILATA (en vez de contraerse), hay disfuncion del nervio optico de ese lado. Es la prueba mas sensible "
           "de lesion del nervio optico."], color=C_ACCENT)

d.pagebreak()

# ============================================================
# NC III, IV, VI
# ============================================================
d.h1("NC III, IV y VI - Nervios Oculomotores")
d.para([B("Que evaluas (juntos): "), "posicion y movimiento del globo ocular, parpado y pupila. "
        "Sus lesiones producen diplopia (vision doble) y estrabismo."])
d.bullets([
    [B("III (Oculomotor): "), "recto superior, inferior, medial, oblicuo inferior + elevador del parpado + fibras "
     "parasimpaticas que CONTRAEN la pupila."],
    [B("IV (Troclear): "), "oblicuo superior (mira hacia abajo y adentro)."],
    [B("VI (Abducens): "), "recto lateral (abduce el ojo)."],
])

d.h2("1. Hendidura palpebral (posicion del parpado)")
d.steps([
    ["Paciente mirando al frente (posicion primaria)."],
    ["El borde palpebral superior cubre ~1/3 superior de la cornea; el inferior coincide con el limbo inferior."],
])
d.bullets([
    [B("Ptosis: "), "caida del parpado (lesion del III par o sindrome de Horner)."],
    [B("Sindrome de Horner: "), "ptosis parcial + miosis + enoftalmos aparente + anhidrosis (lesion simpatica cervical: "
     "tumor de Pancoast, diseccion carotidea)."],
])

d.h2("2. Posicion del globo ocular - reflejo corneal de Hirschberg")
d.steps([
    ["Proyecta luz con la linterna a 30-40 cm de los ojos."],
    ["El reflejo luminoso debe caer simetrico en ambas corneas (centro o ligeramente nasal)."],
    [B("Desplazado temporal -> "), "ese ojo esta desviado hacia adentro (esotropia). ",
     B("Desplazado nasal -> "), "desviado hacia afuera (exotropia)."],
])

d.h2("3. Pupilas - tamano, simetria y reactividad")
d.steps([
    ["Observa en luz ambiental: tamano (mm), forma e isocoria (simetria)."],
    [B("Reflejo fotomotor directo: "), "ilumina un ojo desde el lado -> esa pupila se contrae."],
    [B("Reflejo fotomotor consensual: "), "al iluminar un ojo, la pupila CONTRALATERAL tambien se contrae."],
    [B("Acomodacion-convergencia: "), "el paciente mira un objeto lejano y luego lo acercas a su nariz -> "
     "miosis + convergencia."],
])
d.bullets([
    [B("Anisocoria: "), "pupilas de distinto tamano. ", B("Midriasis: "), "pupila dilatada. ", B("Miosis: "), "contraida."],
    [B("Pupila de Argyll Robertson: "), "responde a la acomodacion pero NO a la luz. Clasica de la neurosifilis."],
])
d.callout("Perla quirurgica (NO la olvides en la ronda)",
          [BR("Midriasis dolorosa + lesion del III par -> sospecha aneurisma de la comunicante posterior "
              "(emergencia neuroquirurgica). "),
           "Las fibras pupilares van por fuera del nervio, por eso las compresiones afectan la pupila primero. "
           "En cambio, una lesion ISQUEMICA (diabetes, HTA) suele RESPETAR la pupila."],
          color=C_RED, fill="FBEAEA")

d.h2("4. Movimientos oculares (las 8 direcciones - 'H' grande)")
d.steps([
    ["Pide al paciente que siga tu dedo SIN mover la cabeza, recorriendo una H grande y las diagonales."],
    [B("Ducciones"), " (cada ojo por separado), ", B("versiones"), " (ambos ojos juntos), ",
     B("vergencias"), " (convergencia)."],
    ["Busca limitaciones, diplopia en alguna direccion y nistagmo."],
])
d.table(
    ["Direccion de la mirada", "Musculo (par craneal)"],
    [
        ["Lateral derecha", "Recto lateral D (VI) + recto medial I (III)"],
        ["Lateral izquierda", "Recto lateral I (VI) + recto medial D (III)"],
        ["Abajo y afuera", "Recto inferior (III)"],
        ["Abajo y adentro", "Oblicuo superior (IV)"],
        ["Arriba y afuera", "Recto superior (III)"],
        ["Arriba y adentro", "Oblicuo inferior (III)"],
    ],
    widths=[2200, 2800],
)
d.para([B("Nistagmo: "), "movimiento ritmico involuntario de los ojos. Se nombra por la fase rapida. "
        "Puede ser fisiologico en los extremos de la mirada o patologico (vestibular, cerebeloso, congenito). "
        "No evalues nistagmo en posiciones extremas para no confundir."])

d.h2("5. Cover test (prueba de oclusion)")
d.bullets([
    [B("Cover-uncover: "), "tapas un ojo y observas el otro. Detecta tropia (estrabismo manifiesto)."],
    [B("Cover alterno: "), "tapas alternando; detecta foria (estrabismo latente)."],
    ["En el paciente con estrabismo, usa el ojo FIJADOR como referencia, no el desviado."],
])

d.h2("Lesion completa del III par")
d.bullets([
    ["Ojo desviado hacia ABAJO y AFUERA (abducido e infraducido)."],
    ["Ptosis completa."],
    ["Midriasis paralitica fija + perdida de la acomodacion."],
])

d.pagebreak()

# ============================================================
# NC V - TRIGEMINO
# ============================================================
d.h1("NC V - Nervio Trigemino")
d.para([B("Que evaluas: "), "sensibilidad de la cara (V1 oftalmica, V2 maxilar, V3 mandibular) + musculos de la masticacion. "
        "Media el reflejo corneal (aferente) y el maseterino."])

d.h2("A. Sensibilidad de la cara (V1, V2, V3)")
d.h3("Tacto superficial")
d.steps([
    ["El paciente cierra los ojos."],
    ["Con algodon, toca suavemente frente (V1), mejilla (V2) y menton (V3) de forma alterna y simetrica."],
    ["Pregunta: 'Siente? En que lado?' Compara ambos lados."],
])
d.h3("Dolor y temperatura (termoalgesia)")
d.steps([
    ["Alterna la punta y el extremo romo de un palillo en las tres ramas, sin que lo vea."],
    ["Pregunta: 'Le toco o le pincho?'"],
    ["Complementa con tubos de agua fria/caliente."],
])
d.callout("Dato neuroanatomico util",
          ["El nucleo descendente (espinal) del trigemino procesa DOLOR y TEMPERATURA; el nucleo sensitivo principal "
           "procesa el TACTO discriminativo. Por eso una lesion puede disociar ambas modalidades."], color=C_ACCENT)
d.h3("Discriminacion de dos puntos")
d.para(["Con una regla y dos puntas, aplica dos estimulos simultaneos a distancia variable y pregunta 'uno o dos?'. "
        "Umbrales normales (Cediel): nariz ~6 mm, labios 2-3 mm, frente >=22 mm."])
d.h3("Puntos de Valleix (puntos gatillo de la neuralgia)")
d.bullets([
    [B("V1: "), "supraorbitario (escotadura supraorbitaria)."],
    [B("V2: "), "infraorbitario (1 cm bajo el reborde orbitario)."],
    [B("V3: "), "mentoniano (agujero mentoniano, altura del 2do premolar inferior)."],
])

d.h2("B. Funcion motora (masticacion)")
d.steps([
    [B("Inspeccion: "), "simetria, atrofia o fasciculaciones de maseteros y temporales."],
    [B("Apertura: "), "pide abrir la boca lentamente. En lesion unilateral del V motor, la mandibula se DESVIA HACIA "
     "EL LADO AFECTADO."],
    [B("Cierre: "), "pide apretar; palpa maseteros y temporales bilateralmente (fuerza y simetria)."],
    [B("Protrusion, retrusion y lateralidad"), " de la mandibula."],
    [B("Contra resistencia: "), "mano en el menton; pide abrir contra resistencia (pterigoideos) y cerrar contra "
     "resistencia (masetero/temporal)."],
])

d.h2("C. Reflejo maseterino (mandibular)")
d.steps([
    ["Paciente con la boca entreabierta y la mandibula relajada."],
    ["Coloca tu dedo indice sobre el menton y percute tu dedo con el martillo."],
    [B("Normal: "), "contraccion suave y simetrica del masetero (leve cierre)."],
])
d.para([B("Interpretacion: "), "AUMENTADO -> lesion de neurona motora superior por encima del puente (p. ej. ELA, "
        "sindrome pseudobulbar). ABOLIDO -> lesion del V par o de su nucleo."])

d.h2("D. Reflejo corneal")
d.callout("Tecnica segura",
          ["Pide al paciente que mire arriba y hacia el lado contrario. Acerca una mecha fina de algodon DESDE "
           "EL LADO EXTERNO (fuera de su campo visual) y toca suavemente. No avises cuando lo haras."],
          color=C_ACCENT)
d.para([B("Respuesta normal: "), "cierre de AMBOS parpados (directo y consensual)."])
d.bullets([
    [B("Via aferente: "), "V1 (trigemino). ", B("Via eferente: "), "VII (facial -> orbicular)."],
    [BR("Si falla el V: "), "ausente en AMBOS ojos al estimular ese lado (no llega el estimulo)."],
    [BR("Si falla el VII: "), "ausente SOLO en ese ojo (no cierra el parpado), pero el otro si cierra."],
])
d.h3("Hallazgos normales - NC V")
d.bullets([
    [BG("Sensibilidad simetrica en V1, V2, V3; discrimina punta/roma y frio/calor.")],
    [BG("Apertura mandibular recta, fuerza masticatoria simetrica.")],
    [BG("Reflejo maseterino y corneal presentes y simetricos.")],
], color_marker=C_GREEN)

d.pagebreak()

# ============================================================
# NC VII - FACIAL
# ============================================================
d.h1("NC VII - Nervio Facial")
d.para([B("Que evaluas: "), "musculos de la mimica facial + gusto de los 2/3 anteriores de la lengua + lagrimeo y "
        "salivacion (parasimpatico). Es via eferente del reflejo corneal."])

d.h2("A. Mimica facial (motor)")
d.h3("Inspeccion en reposo")
d.para(["Observa SIN pedir movimientos: simetria de arrugas frontales, hendidura palpebral, surco nasogeniano "
        "(borramiento = lesion), comisuras labiales y parpadeo espontaneo."])
d.h3("Movimientos voluntarios (pide y compara ambos lados)")
d.table(
    ["Pide al paciente que...", "Musculo / hallazgo"],
    [
        ["Arrugue la frente / eleve las cejas", "Frontal -> afectado SOLO en paralisis periferica"],
        ["Cierre los ojos con fuerza", "Orbicular de parpados -> signo de Bell si hay lagoftalmos"],
        ["Infle los cachetes / sople", "Buccinador -> escape de aire = debilidad"],
        ["Muestre los dientes / sonria", "Risorio y cigomaticos -> asimetria de la comisura"],
        ["Frunza los labios / silbe", "Orbicular de labios"],
    ],
    widths=[2200, 2800],
)
d.h3("Contra resistencia")
d.bullets([
    ["Cierre palpebral: pide cerrar fuerte e intenta abrir suavemente."],
    ["Cachetes inflados: presiona y evalua si escapa aire."],
    ["Labios apretados: intenta separarlos."],
])
d.callout("CLAVE DE EXAMEN: Central vs. Periferica",
          [B("CENTRAL (NMS, p. ej. ACV): "),
           "se afecta SOLO la hemicara INFERIOR (boca/comisura). La frente y el cierre del ojo se CONSERVAN "
           "(la frente recibe inervacion bilateral). Suele acompanarse de hemiparesia contralateral.   ",
           B("PERIFERICA (NMI, p. ej. paralisis de Bell): "),
           "se afecta TODA la hemicara (frente + ojo + boca) del MISMO lado; no arruga la frente, no cierra el ojo "
           "(lagoftalmos, signo de Bell), puede haber alteracion del gusto, hiperacusia y ojo/boca secos."],
          color=C_ACCENT)

d.h2("B. Gusto (2/3 anteriores de la lengua)")
d.callout("Posicion durante toda la prueba",
          ["El paciente mantiene los OJOS CERRADOS y la LENGUA AFUERA. No debe meter la lengua hasta que tu lo "
           "indiques (si la mete, distribuye el sabor por toda la boca)."], color=C_ACCENT)
d.steps([
    ["Prepara soluciones: dulce (azucar), salado (sal), amargo (cafe/quinina) y acido (limon)."],
    ["Impregna un hisopo y aplicalo en los 2/3 anteriores de UN lado de la lengua (evita la linea media y el tercio posterior)."],
    ["Pide que abra los ojos y senale en un pictograma o diga el sabor, SIN meter la lengua."],
    ["Da agua para enjuagar entre cada sabor y repite en el lado contrario."],
])
d.para([B("Terminos: "), "normogeusia (normal), hipogeusia (disminuida), ageusia (ausente), disgeusia/parageusia (distorsionada)."])

d.h2("C. Produccion lagrimal - Test de Schirmer")
d.steps([
    ["Coloca el extremo doblado de una tirilla de papel filtro en el fondo de saco conjuntival inferior (sin anestesia)."],
    ["Espera 5 minutos con los ojos cerrados y mide cuanto se humedecio."],
    [B("Normal: "), ">= 10 mm en 5 min. ", B("Anormal: "), "< 5 mm (xeroftalmia, lesion proximal del VII)."],
])

d.h2("D. Reflejos del VII")
d.bullets([
    [B("Glabelar (orbicular de parpados): "), "percute la glabela -> cierre simetrico de ambos parpados "
     "(aferente V, eferente VII)."],
    [B("Orbicular de labios: "), "percute el labio superior -> leve 'hociqueo'. Muy exagerado = lesion de NMS bilateral."],
])
d.h3("Hallazgos normales - NC VII")
d.bullets([
    [BG("Simetria facial en reposo y en movimientos voluntarios.")],
    [BG("Cierre palpebral completo; gusto conservado; Schirmer >= 10 mm.")],
    [BG("Reflejos corneal, glabelar y orbicular de labios presentes.")],
], color_marker=C_GREEN)

d.pagebreak()

# ============================================================
# NC VIII - VESTIBULOCOCLEAR
# ============================================================
d.h1("NC VIII - Nervio Vestibulococlear")
d.para([B("Que evaluas: "), "rama coclear (audicion) y rama vestibular (equilibrio)."])

d.h2("A. Audicion - pruebas basicas")
d.steps([
    [B("Antes de todo: "), "descarta tapon de cerumen u obstruccion (da falsos positivos)."],
    [B("Voz hablada y susurrada: "), "ponte a 60 cm DETRAS del paciente (evita lectura labial); el tapa el oido "
     "que no evaluas; pronuncia palabras o numeros y pide que repita. Si oye bien, repite en susurro."],
    [B("Roce digital: "), "frota indice y pulgar cerca del oido y mira a que distancia lo percibe."],
])

d.h2("B. Pruebas con diapason")
d.callout("Como activar el diapason",
          ["Golpealo suavemente contra la palma de la mano o la rodilla. NUNCA contra una superficie dura "
           "(altera la frecuencia)."], color=C_ACCENT)
d.h3("Weber (diapason en el vertex o la frente)")
d.table(
    ["Resultado", "Interpretacion"],
    [
        ["Centralizado (igual en ambos)", "Normal o hipoacusia simetrica"],
        ["Lateraliza al oido PEOR", "Hipoacusia de CONDUCCION en ese oido (cerumen, otitis media)"],
        ["Lateraliza al oido MEJOR (sano)", "Hipoacusia NEUROSENSORIAL en el oido peor"],
    ],
    widths=[1900, 3100],
)
d.h3("Rinne (mastoides -> luego frente al conducto auditivo)")
d.table(
    ["Resultado", "Interpretacion"],
    [
        ["Rinne POSITIVO: aerea > osea", "Normal o hipoacusia neurosensorial"],
        ["Rinne NEGATIVO: osea >= aerea", "Hipoacusia de CONDUCCION"],
    ],
    widths=[2100, 2900],
)
d.h3("Schwabach (compara la conduccion osea del paciente con la tuya)")
d.bullets([
    ["Igual al examinador -> normal."],
    ["Acortado (deja de oir antes) -> hipoacusia neurosensorial."],
    ["Alargado (oye mas tiempo) -> hipoacusia de conduccion."],
])
d.callout("Resumen rapido de diapasones",
          [B("Conduccion: "), "Weber al oido peor | Rinne negativo | Schwabach alargado.   ",
           B("Neurosensorial: "), "Weber al oido sano | Rinne positivo (reducido) | Schwabach acortado."],
          color=C_ACCENT)

d.h2("C. Funcion vestibular - nistagmo")
d.steps([
    ["Observa los ojos en posicion primaria (nistagmo aqui SIEMPRE es patologico)."],
    ["Pide seguir el dedo en las 8 posiciones (sin llegar a los extremos)."],
    [B("Describe: "), "direccion de la fase rapida (horizontal/vertical/rotatorio), lateralidad, amplitud (fino/grosero) "
     "y si se modifica con la posicion de la cabeza."],
])
d.h3("Maniobra de Dix-Hallpike (vertigo posicional)")
d.steps([
    ["Sienta al paciente y gira su cabeza 45 grados hacia el lado a evaluar."],
    ["Recuestalo rapido con la cabeza extendida (~30 grados colgando fuera de la camilla), con soporte."],
    ["Observa los ojos 30-60 segundos esperando el nistagmo."],
])
d.callout("DIFERENCIACION CLAVE: periferico vs. central",
          [B("Periferico/laberintico (VPPB): "), "nistagmo con LATENCIA (2-10 s), dura < 60 s, se FATIGA, "
           "SE MODIFICA con la posicion; vertigo intenso con nauseas, se inhibe con fijacion visual.   ",
           B("Central (cerebeloso): "), "nistagmo SIN latencia, NO se fatiga, NO se modifica con la posicion, "
           "puede ser vertical puro y se acompana de otros signos (diplopia, disfagia, ataxia)."],
          color=C_ACCENT)
d.h3("Hallazgos normales - NC VIII")
d.bullets([
    [BG("Repite palabras en voz normal y susurrada a 60 cm.")],
    [BG("Weber centralizado; Rinne positivo bilateral; Schwabach igual al examinador.")],
    [BG("Sin nistagmo en posicion primaria; sin vertigo posicional.")],
], color_marker=C_GREEN)

d.pagebreak()

# ============================================================
# NC IX y X
# ============================================================
d.h1("NC IX y X - Glosofaringeo y Vago")
d.para([B("Que evaluas (juntos): "), "deglucion, fonacion y reflejos faringeos. IX: sensibilidad y gusto del tercio "
        "posterior de la lengua y faringe, motor del estilofaringeo. X: motor de velo del paladar, faringe y laringe; "
        "principal nervio parasimpatico (corazon, pulmon, visceras)."])

d.h2("A. Inspeccion del velo del paladar y la uvula")
d.steps([
    ["Con linterna y bajalenguas, pide abrir la boca y decir 'AAAH' prolongado."],
    ["Observa: uvula (central o desviada), elevacion simetrica del velo, pilares, amigdalas y pared posterior."],
])
d.callout("Direccion de la desviacion de la uvula",
          ["La uvula se DESVIA HACIA EL LADO SANO ('huye de la lesion'), porque el velo del lado afectado no asciende. "
           "En lesion bilateral no hay elevacion del velo."], color=C_ACCENT)

d.h2("B. Reflejo nauseoso (faringeo)")
d.steps([
    ["Avisa al paciente y usa guantes."],
    ["Toca suavemente la pared posterior de la faringe o la base de la lengua con el bajalenguas."],
    [B("Normal: "), "nausea + elevacion del velo + contraccion faringea bilateral (aferente IX, eferente IX-X)."],
])
d.callout("Signo de alarma",
          [BR("Reflejo nauseoso disminuido/ausente en ACV, TCE o coma = riesgo de broncoaspiracion. "),
           "No administres via oral hasta evaluarlo."], color=C_RED, fill="FBEAEA")

d.h2("C. Reflejo tusigeno")
d.para(["Util en coma/ACV/TCE. Estimula traquea-faringe (sonda de aspiracion o bajalenguas en la raiz de la lengua). "
        "Respuesta normal: tos efectiva (aferente y eferente por X). Su abolicion = incapacidad de proteger la via aerea."])

d.h2("D. Deglucion y fonacion")
d.steps([
    [B("Voz: "), "pide decir 'AAAH'. Voz ronca/bitonal/apagada = disfonia (lesion del laringeo recurrente, rama del X)."],
    [B("Trago de agua: "), "observa si hay regurgitacion nasal (IX) o tos al tragar (X)."],
    ["Si no tose, el reflejo tusigeno esta presente y el nauseoso conservado -> relativamente seguro dar via oral."],
])
d.callout("Reflejo del seno carotideo - PRECAUCION",
          [BR("Evitar en adultos mayores, soplos carotideos, ateromatosis o antecedente de ACV: "),
           "puede causar bradicardia extrema o sincope. Solo en contexto monitorizado."],
          color=C_RED, fill="FBEAEA")
d.h3("Hallazgos normales - NC IX y X")
d.bullets([
    [BG("Uvula en linea media; velo se eleva simetrico al decir 'AAAH'.")],
    [BG("Reflejo nauseoso y tusigeno presentes.")],
    [BG("Voz normal; deglucion sin tos ni regurgitacion nasal.")],
], color_marker=C_GREEN)

# ============================================================
# NC XI
# ============================================================
d.h1("NC XI - Nervio Espinal (Accesorio)")
d.para([B("Que evaluas: "), "motor puro del esternocleidomastoideo (ECM) y del trapecio superior."])
d.h2("A. Inspeccion")
d.bullets([
    ["Posicion de la cabeza en reposo (torticolis, inclinacion)."],
    ["Relieves del ECM y contorno del trapecio (atrofia, asimetria)."],
    ["Altura de los hombros (un hombro caido)."],
])
d.h2("B. Esternocleidomastoideo")
d.steps([
    [B("Rotacion contra resistencia: "), "pide girar la cabeza hacia un lado mientras opones resistencia en el menton. "
     "El ECM que trabaja es el CONTRARIO al lado al que mira (ECM derecho -> gira a la izquierda)."],
    ["Palpa el ECM en contraccion y compara fuerza en ambos lados."],
    [B("Flexion: "), "pide llevar el menton al pecho contra resistencia (ambos ECM juntos)."],
])
d.h2("C. Trapecio (porcion superior)")
d.steps([
    ["Pide elevar ambos hombros hacia las orejas."],
    ["Coloca tus manos sobre los hombros y pide que los eleve contra resistencia; compara."],
    [B("Lesion del XI: "), "el hombro ipsilateral no se eleva bien; puede haber escapula alada."],
])
d.h3("Hallazgos normales - NC XI")
d.bullets([
    [BG("Cabeza y hombros simetricos; rotacion y elevacion con fuerza adecuada.")],
    [BG("ECM y trapecio de volumen normal, sin atrofia ni torticolis.")],
], color_marker=C_GREEN)

# ============================================================
# NC XII
# ============================================================
d.h1("NC XII - Nervio Hipogloso")
d.para([B("Que evaluas: "), "motor puro de la lengua. Su lesion da disartria (consonantes linguales: d, t, l, r, s, n), "
        "disfagia, atrofia y fasciculaciones."])
d.h2("A. Inspeccion en reposo")
d.steps([
    ["Pide abrir la boca y mantener la lengua en el piso de la boca (SIN sacarla)."],
    ["Busca: simetria del volumen, surcos por atrofia y fasciculaciones (movimientos fibrilares finos)."],
])
d.para([B("Fasciculaciones + atrofia en reposo = "), "lesion de neurona motora inferior (p. ej. ELA)."])
d.h2("B. Protrusion y movimientos")
d.steps([
    ["Pide sacar la lengua al frente: normalmente sale en la linea media."],
    ["Pide moverla hacia arriba, abajo y a cada comisura; empujar la mejilla contra tu dedo (fuerza)."],
    ["Empujar contra un bajalenguas en distintas direcciones (fuerza comparada)."],
])
d.callout("Direccion de la desviacion de la lengua",
          [B("Lesion PERIFERICA unilateral: "), "la lengua se desvia HACIA EL LADO AFECTADO "
           "(el geniogloso sano la empuja), con atrofia y fasciculaciones de ese lado.   ",
           B("Lesion CENTRAL (NMS): "), "se desvia hacia el lado CONTRARIO a la lesion cerebral, SIN atrofia ni "
           "fasciculaciones."], color=C_ACCENT)
d.h2("C. Articulacion (disartria lingual)")
d.para(["Pide repetir rapido: 'la-la-la', 'ta-ta-ta', 'ra-ra-ra'. Busca imprecision, enlentecimiento o fatiga."])
d.h3("Hallazgos normales - NC XII")
d.bullets([
    [BG("Lengua simetrica en reposo, sin atrofia ni fasciculaciones.")],
    [BG("Protrusion en linea media; movimientos completos; articulacion correcta.")],
], color_marker=C_GREEN)

d.pagebreak()

# ============================================================
# TABLAS DE DIFERENCIACION
# ============================================================
d.h1("Tablas de diferenciacion clave (memoriza estas)")
d.table(
    ["Situacion", "Lo que debes recordar"],
    [
        ["Paralisis facial central vs. periferica", "Central = solo hemicara inferior. Periferica = toda la hemicara (incluida la frente)."],
        ["Desviacion de la uvula", "Se desvia hacia el lado SANO (el musculo sano jala mas)."],
        ["Desviacion de la lengua (periferica)", "Se desvia hacia el lado AFECTADO."],
        ["Weber lateraliza al oido MEJOR", "Hipoacusia neurosensorial (lesion del nervio/coclea)."],
        ["Weber lateraliza al oido PEOR", "Hipoacusia de conduccion (obstruccion mecanica)."],
        ["Nistagmo SE MODIFICA con la posicion", "Origen vestibular (VIII / laberinto)."],
        ["Nistagmo NO se modifica con la posicion", "Origen central (cerebelo / tallo)."],
        ["Reflejo corneal ausente con V intacto", "Lesion del VII (no cierra el parpado)."],
        ["Reflejo corneal ausente con VII intacto", "Lesion del V (no llega el estimulo aferente)."],
        ["Midriasis dolorosa + III par", "Aneurisma de comunicante posterior (emergencia)."],
    ],
    widths=[2100, 2900],
)

# ============================================================
# CHECKLIST PARA LA RONDA
# ============================================================
d.h1("CHECKLIST RAPIDO PARA LLEVAR EN LA MANO")
d.para([I("Una linea por par. Marca lo que exploraste y compara siempre ambos lados.")])
checklist = [
    [B("I Olfatorio: "), "permeabilidad nasal -> olor no irritante por cada fosa, ojos cerrados."],
    [B("II Optico: "), "agudeza (Snellen) -> estenopeico -> campos por confrontacion -> Ishihara -> fondo de ojo -> pupilas/DPAR."],
    [B("III-IV-VI Oculomotores: "), "parpado (ptosis) -> Hirschberg -> pupilas (directo/consensual/acomodacion) -> "
     "movimientos en 'H' -> cover test."],
    [B("V Trigemino: "), "tacto + dolor + temperatura en V1/V2/V3 -> motor (apertura/cierre/lateralidad) -> "
     "reflejo maseterino -> reflejo corneal."],
    [B("VII Facial: "), "inspeccion en reposo -> arrugar frente / cerrar ojos / inflar cachetes / sonreir -> "
     "gusto 2/3 ant. -> Schirmer -> reflejo glabelar."],
    [B("VIII Vestibulococlear: "), "voz susurrada -> Weber / Rinne / Schwabach -> nistagmo -> Dix-Hallpike si vertigo."],
    [B("IX-X Glosofaringeo-Vago: "), "'AAAH' (uvula/velo) -> reflejo nauseoso -> voz (disfonia) -> trago de agua "
     "(tos/regurgitacion) -> tusigeno si coma."],
    [B("XI Espinal: "), "inspeccion -> rotacion de cabeza contra resistencia (ECM) -> elevacion de hombros (trapecio)."],
    [B("XII Hipogloso: "), "lengua en reposo (atrofia/fasciculaciones) -> protrusion (desviacion) -> fuerza -> "
     "'la-ta-ra' (disartria)."],
]
d.bullets(checklist, color_marker=C_PRIMARY)

d.spacer(200)
d.para([(("Documento generado como material de estudio para la ronda. Revisa siempre con tu docente o tutor clinico "
          "antes de aplicar en el paciente. Fuentes de base: apuntes del estudiante (Cediel; Argente & Alvarez) "
          "complementados con Bates, DeJong y Snell."),
         {"italic": True, "color": C_GREY, "size": 9})], after=40)

d.save("Semiotecnia_Pares_Craneales.docx")
print("OK: documento generado")
