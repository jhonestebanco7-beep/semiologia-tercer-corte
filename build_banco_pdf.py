# -*- coding: utf-8 -*-
"""Generador de PDF sin dependencias externas para el banco de preguntas
de Semiologia (Universidad de Caldas) con respuestas y justificaciones."""

import zlib

# ----------------------------------------------------------------------------
# Metricas aproximadas de Helvetica (unidades / 1000). Suficiente para envolver
# texto con un margen de seguridad.
# ----------------------------------------------------------------------------
W = {
    ' ': 278, '!': 278, '"': 355, '#': 556, '$': 556, '%': 889, '&': 667,
    "'": 191, '(': 333, ')': 333, '*': 389, '+': 584, ',': 278, '-': 333,
    '.': 278, '/': 278, '0': 556, '1': 556, '2': 556, '3': 556, '4': 556,
    '5': 556, '6': 556, '7': 556, '8': 556, '9': 556, ':': 278, ';': 278,
    '<': 584, '=': 584, '>': 584, '?': 556, '@': 1015, 'A': 667, 'B': 667,
    'C': 722, 'D': 722, 'E': 667, 'F': 611, 'G': 778, 'H': 722, 'I': 278,
    'J': 500, 'K': 667, 'L': 556, 'M': 833, 'N': 722, 'O': 778, 'P': 667,
    'Q': 778, 'R': 722, 'S': 667, 'T': 611, 'U': 722, 'V': 667, 'W': 944,
    'X': 667, 'Y': 667, 'Z': 611, '[': 278, '\\': 278, ']': 278, '^': 469,
    '_': 556, '`': 333, 'a': 556, 'b': 556, 'c': 500, 'd': 556, 'e': 556,
    'f': 278, 'g': 556, 'h': 556, 'i': 222, 'j': 222, 'k': 500, 'l': 222,
    'm': 833, 'n': 556, 'o': 556, 'p': 556, 'q': 556, 'r': 333, 's': 500,
    't': 278, 'u': 556, 'v': 500, 'w': 722, 'x': 500, 'y': 500, 'z': 500,
    '{': 334, '|': 260, '}': 334, '~': 584,
}
# Acentos y signos en espanol (aprox).
for ch in 'áàäâ':
    W[ch] = 556
for ch in 'éèëê':
    W[ch] = 556
for ch in 'íìïî':
    W[ch] = 278
for ch in 'óòöô':
    W[ch] = 556
for ch in 'úùüû':
    W[ch] = 556
W['ñ'] = 556
W['Á'] = 667; W['É'] = 667; W['Í'] = 278; W['Ó'] = 778; W['Ú'] = 722
W['Ñ'] = 722; W['Ü'] = 722
W['¿'] = 556; W['¡'] = 333; W['°'] = 400; W['"'] = 333


def text_width(s, size, bold=False):
    factor = 1.06 if bold else 1.0
    total = 0
    for c in s:
        total += W.get(c, 556)
    return total / 1000.0 * size * factor


def wrap(text, size, max_w, bold=False):
    words = text.split(' ')
    lines = []
    cur = ''
    for word in words:
        trial = word if cur == '' else cur + ' ' + word
        if text_width(trial, size, bold) <= max_w or cur == '':
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur != '':
        lines.append(cur)
    return lines


# ----------------------------------------------------------------------------
# Documento -> lista de bloques.
# ----------------------------------------------------------------------------
PAGE_W, PAGE_H = 595.28, 841.89
ML, MR, MT, MB = 55, 55, 55, 60
USABLE = PAGE_W - ML - MR

# Estilos: (font_index, size, leading, space_before, indent, bold)
STYLES = {
    'h1':    (2, 13, 16, 4, 0, True),
    'h2':    (2, 10.5, 14, 14, 0, True),
    'q':     (2, 10.5, 13.5, 12, 0, True),
    'opt':   (1, 10, 12.5, 1, 16, False),
    'ans':   (2, 10, 13, 6, 12, True),
    'just':  (1, 10, 12.5, 1, 12, False),
    'note':  (3, 9.5, 12, 4, 0, False),
    'rule':  (1, 1, 8, 6, 0, False),
}

blocks = []


def add(style, text=''):
    blocks.append((style, text))


# ---- Encabezado ----
add('h1', 'UNIVERSIDAD DE CALDAS - FACULTAD DE CIENCIAS PARA LA SALUD')
add('h1', 'SEMIOLOGIA GENERAL Y PROPEDEUTICA')
add('h2', 'Tercer Examen Escrito 2026-2  -  Banco de preguntas resueltas')
add('note', 'Documento de estudio. Las respuestas y justificaciones tienen fines academicos; '
            'verifiquelas siempre con el material y el enfoque de su catedra. (Nota: en la '
            'numeracion original del examen no aparece la pregunta 29).')
add('rule')

# ---- Preguntas 1-6: emparejamiento ----
add('h2', 'PREGUNTAS 1 a 6 - Emparejamiento (Columna A con Columna B)')
add('q', 'Columna A (hallazgo) -> Columna B (entidad o topografia). Cada opcion de la Columna B se usa una sola vez.')
add('opt', '1. Aumento del tono muscular constante y uniforme, independiente de la velocidad (tubo de plomo).')
add('opt', '2. Inestabilidad postural con ojos abiertos y cerrados; ensancha la base de sustentacion.')
add('opt', '3. Incapacidad para llegar al punto exacto en la prueba dedo-nariz.')
add('opt', '4. Caida al cerrar los ojos pero estable con ojos abiertos.')
add('opt', '5. Imposibilidad de pronosupinacion rapida y ritmica sin paresia.')
add('opt', '6. Reflejo cutaneo plantar en extension en un adulto.')
add('ans', 'Respuestas: 1 -> E (Rigidez en "tubo de plomo")   |   2 -> D (Ataxia cerebelosa)   |   '
           '3 -> F (Dismetria)   |   4 -> A (Signo de Romberg positivo)   |   '
           '5 -> C (Disdiadococinesia/Adiadococinesia)   |   6 -> H (Lesion de la Primera Motoneurona).')
add('just', 'Quedan sin usar: B (lesion extrapiramidal), G (haz espinotalamico ventral) e I (temblor esencial). '
            'El 1 es la rigidez plastica extrapiramidal en tubo de plomo; el 4 es Romberg positivo (depende de la '
            'vision, por compromiso propioceptivo/cordonal posterior), mientras que el 2 es ataxia cerebelosa '
            '(no mejora con los ojos abiertos). El 6, Babinski, traduce dano de la via corticoespinal (1a motoneurona).')

# ---- Preguntas de opcion multiple ----
def mcq(num, stem, options, answer, justif):
    add('q', '%d. %s' % (num, stem))
    for letter, txt in options:
        add('opt', '%s) %s' % (letter, txt))
    add('ans', 'Respuesta correcta: %s' % answer)
    add('just', 'Justificacion: %s' % justif)


mcq(4,
    'En un sindrome cerebeloso, cual hallazgo seria INCONSISTENTE o sugeriria otra patologia?',
    [('a', 'Dismetria'), ('b', 'Descomposicion del movimiento (asinergia)'),
     ('c', 'Hipotonia'), ('d', 'Rigidez en rueda dentada')],
    'd) Rigidez en rueda dentada',
    'La rigidez en rueda dentada es un signo extrapiramidal (sindrome parkinsoniano), no cerebeloso. '
    'Dismetria, asinergia e hipotonia si son propias del cerebelo.')

mcq(5,
    'Hemiparesia derecha de origen central. Cual hallazgo NO se encontraria tipicamente?',
    [('a', 'Espasticidad con patron en "navaja de muelle"'),
     ('b', 'Hiperreflexia profunda en la extremidad afectada'),
     ('c', 'Atrofia muscular marcada y precoz'),
     ('d', 'Signo de Babinski en el lado paretico')],
    'c) Atrofia muscular marcada y precoz',
    'La lesion de primera motoneurona da espasticidad, hiperreflexia y Babinski. La atrofia marcada y precoz '
    'es propia de la lesion de segunda motoneurona (por denervacion); en la central solo aparece atrofia leve '
    'tardia por desuso.')

mcq(6,
    'Cual afirmacion sobre la evaluacion del sistema motor es INCORRECTA?',
    [('a', 'La paraparesia es la paralisis total de ambos MMII y la paraplejia es la debilidad incompleta.'),
     ('b', 'Fuerza 2/5: mueve la extremidad en todo el arco con la gravedad eliminada y sin resistencia.'),
     ('c', 'Barre y Mingazzini son maniobras sensibles para desenmascarar paresias piramidales sutiles.'),
     ('d', 'Fuerza 4/5: vence gravedad y resistencia moderada (debilidad leve-moderada).')],
    'a) (definiciones invertidas)',
    'Los terminos estan al reves: la PARAPARESIA es la debilidad incompleta y la PARAPLEJIA es la paralisis '
    'total de ambos miembros inferiores. Las opciones b, c y d son correctas.')

mcq(7,
    'La abolicion del reflejo aquiliano en una neuritis ciatica orienta a compresion de:',
    [('a', 'Raiz L4'), ('b', 'Raiz S1'), ('c', 'Plexo lumbosacro completo'), ('d', 'Raiz L5')],
    'b) Raiz nerviosa sacra S1',
    'El reflejo aquiliano depende de S1. El rotuliano depende de L4; L5 no tiene un reflejo osteotendinoso '
    'sistematizado de rutina.')

mcq(8,
    'Radiculopatia cronica por compresion del ciatico. Cual hallazgo seria INCONSISTENTE?',
    [('a', 'Atrofia y asimetria de perimetros musculares meses despues.'),
     ('b', 'Fasciculaciones en los musculos inervados.'),
     ('c', 'Hiperreflexia con clonus.'),
     ('d', 'Hipotonia (flacidez) en la musculatura distal.')],
    'c) Hiperreflexia con clonus',
    'Es una lesion de segunda motoneurona (nervio periferico/raiz): cursa con HIPO o arreflexia, hipotonia, '
    'atrofia y fasciculaciones. La hiperreflexia con clonus es de primera motoneurona (central).')

mcq(9,
    'Signo de Babinski. Senale el enunciado FALSO (tecnica/interpretacion incorrecta):',
    [('a', 'Respuesta patologica: dorsiflexion del 1er dedo y abduccion en abanico de los demas.'),
     ('b', 'Estimulo con objeto romo por el borde lateral de la planta, del talon a los dedos, en un trazo.'),
     ('c', 'La extension del 1er dedo al comprimir el tendon de Aquiles se llama signo de Gordon.'),
     ('d', 'En el adulto es indicativo de lesion de la via corticoespinal.')],
    'c) (es el signo de Schaffer, no de Gordon)',
    'Comprimir el tendon de Aquiles corresponde al signo de Schaffer. El signo de Gordon se obtiene al comprimir '
    'la masa muscular de la pantorrilla (gemelos). Las opciones a, b y d describen correctamente el signo.')

mcq(10,
    'Debilidad proximal de MMII y arreflexia que MEJORAN tras ejercicio breve (facilitacion postetanica):',
    [('a', 'Sindrome miastenico de Lambert-Eaton'), ('b', 'Miastenia gravis'),
     ('c', 'Sindrome de Guillain-Barre'), ('d', 'Poliomielitis')],
    'a) Sindrome miastenico de Lambert-Eaton',
    'El defecto presinaptico (anticuerpos contra canales de calcio) explica la facilitacion postetanica: la '
    'fuerza y los reflejos mejoran transitoriamente tras la contraccion. En la miastenia gravis (postsinaptica) '
    'predomina la fatigabilidad que EMPEORA con el esfuerzo.')

mcq(11,
    'Patron mas caracteristico de una lesion cronica COMPLETA de un nervio periferico:',
    [('a', 'Paralisis espastica, hiperreflexia y Babinski con deficit sensitivo del nervio.'),
     ('b', 'Paresia flacida, hipotonia, arreflexia y anestesia (incluida vibratoria/propioceptiva) en el '
           'territorio de la RAIZ afectada.'),
     ('c', 'Paralisis flacida y arreflexia precoz con preservacion de la sensibilidad vibratoria/propioceptiva.'),
     ('d', 'Compromiso de todas las modalidades sensitivas y motoras en el patron del nervio periferico afectado.')],
    'd)',
    'La lesion completa de un nervio periferico compromete TODAS las modalidades (motoras y sensitivas) en el '
    'territorio de ESE nervio. La opcion b habla de "raiz" (radiculopatia) y la c preserva sensibilidades, lo '
    'que no ocurre en una seccion completa.')

mcq(12,
    'Cual modalidad NO viaja por el sistema columna dorsal - lemnisco medial?',
    [('a', 'Tacto epicritico'), ('b', 'Grafestesia'), ('c', 'Cinestesia'), ('d', 'Termoalgesia')],
    'd) Termoalgesia',
    'El dolor y la temperatura viajan por la via espinotalamica lateral, no por los cordones posteriores. El '
    'tacto epicritico, la cinestesia/propiocepcion y la grafestesia dependen de la columna dorsal-lemnisco medial.')

mcq(13,
    'Senale la correlacion semiologica-anatomica VERDADERA:',
    [('a', 'La estereognosia evalua talamo y lobulo temporal.'),
     ('b', 'La agrafestesia es lesion exclusiva de la via espinotalamica.'),
     ('c', 'No reconocer la posicion de las extremidades con ojos cerrados es lesion cortical, pero NO de vias '
           'perifericas.'),
     ('d', 'La via espinotalamica lateral conduce dolor y temperatura y se decusa en la medula 1 a 3 segmentos '
           'por encima del nivel de entrada.')],
    'd)',
    'La via espinotalamica lateral cruza por la comisura blanca anterior 1-3 segmentos por encima de su entrada. '
    'La estereognosia es funcion del lobulo PARIETAL; la agrafestesia es un signo cortical (parietal), no '
    'espinotalamico exclusivo; y la alteracion propioceptiva puede ser tanto cortical como de vias perifericas/cordonales.')

mcq(14,
    'Hemiseccion medular completa (Brown-Sequard) en T10. Patron mas especifico:',
    [('a', 'Perdida termoalgesica ipsilateral + Babinski + perdida de propiocepcion contralateral.'),
     ('b', 'Hemiplejia espastica e hiperreflexia con perdida vibratoria y de posicion, todo contralateral.'),
     ('c', 'Paralisis flacida e hiporreflexia con perdida de todas las sensibilidades en el lado opuesto.'),
     ('d', 'Hemiplejia espastica e hiperreflexia con perdida de la propiocepcion IPSILATERALES, y anestesia '
           'termoalgesica CONTRALATERAL.')],
    'd)',
    'En Brown-Sequard, por debajo de la lesion hay: deficit motor (1a motoneurona) y perdida de propiocepcion/'
    'vibracion IPSILATERALES (haz corticoespinal y cordones posteriores ya cruzados o que cruzan arriba), y '
    'perdida de dolor/temperatura CONTRALATERAL (espinotalamico ya decusado).')

mcq(15,
    'Hemianopsia bitemporal (pierde campos temporales de ambos ojos). Indica:',
    [('a', 'Lesion del tracto optico derecho'), ('b', 'Lesion del quiasma optico'),
     ('c', 'Lesion del nervio optico izquierdo'), ('d', 'Lesion de la radiacion optica')],
    'b) Lesion del quiasma optico',
    'En el quiasma se cruzan las fibras nasales (que recogen los campos temporales). Su compresion (p. ej. '
    'adenoma hipofisario) produce hemianopsia heteronima bitemporal.')

mcq(16,
    'Percibe todos los olores pero no puede identificarlos ni nombrarlos. Se denomina:',
    [('a', 'Cacosmia'), ('b', 'Agnosia olfatoria'), ('c', 'Hiposmia'), ('d', 'Anosmia')],
    'b) Agnosia olfatoria',
    'La deteccion del olor esta conservada (no hay anosmia ni hiposmia), pero falla el reconocimiento/'
    'identificacion: es un defecto cortical de orden superior (agnosia).')

mcq(17,
    'Paralisis del III par con midriasis por compresion externa. La midriasis se debe a:',
    [('a', 'Las fibras somatomotoras del nucleo de Edinger-Westphal.'),
     ('b', 'Las fibras parasimpaticas que viajan por la parte externa del nervio.'),
     ('c', 'Isquemia de los vasa nervorum en el centro del nervio.'),
     ('d', 'Lesion aislada del ganglio ciliar.')],
    'b)',
    'Las fibras parasimpaticas (pupilomotoras) van por la PERIFERIA del III par, por lo que una compresion '
    'externa (aneurisma, herniacion) las afecta primero -> midriasis. En cambio, la causa isquemica (diabetes) '
    'respeta la pupila porque dana el centro del nervio.')

mcq(18,
    'Ojo derecho no logra mirar abajo y medialmente; diplopia vertical al leer. Nervio afectado:',
    [('a', 'Abducens derecho'), ('b', 'Troclear derecho'),
     ('c', 'Oculomotor derecho'), ('d', 'Troclear izquierdo')],
    'b) Nervio troclear derecho (IV par)',
    'El oblicuo superior (inervado por el IV par) deprime el ojo cuando esta en aduccion (mirar abajo y hacia '
    'la nariz). Su paralisis da diplopia vertical que empeora al leer o bajar escaleras.')

mcq(19,
    'En el estrabismo, que hallazgo sugiere origen PARALITICO (no restrictivo)?',
    [('a', 'La diplopia desaparece al ocluir un ojo.'),
     ('b', 'La desviacion es constante en todas las posiciones de la mirada.'),
     ('c', 'La desviacion es mayor al mirar en la direccion del musculo paretico.'),
     ('d', 'El estrabismo esta presente desde el nacimiento.')],
    'c)',
    'El estrabismo paralitico es INCOMITANTE: la desviacion (y la diplopia) aumenta en el campo de accion del '
    'musculo debilitado. La desviacion constante (comitante) orienta a estrabismo no paralitico/congenito.')

mcq(20,
    'Reflejo corneal (V par). Cual describe correctamente su via?',
    [('a', 'Aferencia: rama oftalmica (V1). Eferencia: nervio facial (VII).'),
     ('b', 'Aferencia: nervio optico (II). Eferencia: facial (VII).'),
     ('c', 'Aferencia: rama maxilar (V2). Eferencia: trigemino (V).'),
     ('d', 'Aferencia: rama oftalmica (V1). Eferencia: oculomotor (III).')],
    'a)',
    'La sensibilidad de la cornea llega por V1 (aferente) y el cierre palpebral (orbicular de los parpados) lo '
    'ejecuta el VII par (eferente).')

# ---- Preguntas 21-24: respuesta corta ----
add('h2', 'PREGUNTAS 21 a 24 - Nombre del par craneal afectado')
add('q', '21. Rotacion de la cabeza hacia el lado opuesto y elevacion del hombro.')
add('ans', 'Respuesta: XI par - Nervio Accesorio (espinal).')
add('just', 'Justificacion: inerva el esternocleidomastoideo (gira la cabeza al lado contrario) y el trapecio '
            '(eleva el hombro).')
add('q', '22. Atrofia, fasciculaciones y desviacion de la lengua hacia el lado al protruirla.')
add('ans', 'Respuesta: XII par - Nervio Hipogloso (del lado hacia el que se desvia / ipsilateral a la lesion).')
add('just', 'Justificacion: la lengua se desvia HACIA el lado lesionado por predominio del geniogloso sano; la '
            'atrofia y fasciculaciones indican lesion de 2a motoneurona.')
add('q', '23. Endotropia del ojo derecho e incapacidad para abducir ese ojo.')
add('ans', 'Respuesta: VI par - Nervio Abducens derecho.')
add('just', 'Justificacion: el VI par inerva el recto lateral (abductor). Su paralisis deja el ojo en endotropia '
            '(desviado hacia adentro) y diplopia horizontal.')
add('q', '24. Incapacidad para pronunciar consonantes velares.')
add('ans', 'Respuesta: X par - Nervio Vago.')
add('just', 'Justificacion: el vago inerva la musculatura del velo del paladar y la faringe; su lesion altera '
            'las consonantes velares/guturales y produce voz nasal (rinolalia).')

# ---- Continuan MCQ ----
mcq(25,
    'Al estimular la cornea derecha NO parpadea el ojo derecho, pero el izquierdo si. Lesion en:',
    [('a', 'Nervio facial (VII) derecho.'), ('b', 'Nervio trigemino (V) derecho.'),
     ('c', 'Nervio facial (VII) izquierdo.'), ('d', 'Nervio oculomotor (III) derecho.')],
    'a) Nervio facial (VII) derecho',
    'Como el ojo izquierdo SI parpadea (respuesta consensual), la aferencia (V derecho) esta intacta. El que no '
    'cierre el ojo derecho indica fallo de la eferencia motora: VII par derecho.')

mcq(26,
    'Epifora, hiperacusia, ageusia en 2/3 anteriores de la lengua y paralisis facial izquierda. Consistente con:',
    [('a', 'Lesion periferica del nervio facial.'), ('b', 'Lesion central del nervio facial.'),
     ('c', 'Lesion en el ganglio geniculado.'), ('d', 'Lesion del trigemino y facial.')],
    'a) Lesion periferica del nervio facial',
    'Hay compromiso de toda la hemicara mas funciones del trayecto intratemporal: hiperacusia (nervio del '
    'estapedio) y ageusia por la cuerda del timpano. Una lesion central respetaria la frente y no daria estos '
    'sintomas. La conservacion del lagrimeo (epifora, no ojo seco) ubica la lesion por debajo del ganglio '
    'geniculado, dentro del trayecto periferico del nervio.')

mcq(27,
    'Sobre la inervacion sensitiva de cabeza y cuello, senale el enunciado VERDADERO:',
    [('a', 'La piel posterior del pabellon auricular la inerva el trigemino (V).'),
     ('b', 'La mucosa de los senos paranasales la inerva el glosofaringeo.'),
     ('c', 'El tercio posterior de la lengua tiene inervacion sensitiva por el glosofaringeo (IX).'),
     ('d', 'El gusto del tercio posterior de la lengua va por el facial.')],
    'c)',
    'El IX par da la sensibilidad general y gustativa del tercio posterior de la lengua. La piel retroauricular '
    'depende del plexo cervical; los senos paranasales, del trigemino (V); y el gusto posterior, del IX (no del VII).')

# ---- Pregunta 28: respuesta corta (Rinne/Weber) ----
add('h2', 'PREGUNTA 28 - Pruebas de Rinne y Weber')
add('q', '28. Rinne (oido derecho): NEGATIVO. Weber: lateralizado al oido derecho. Tipo de hipoacusia?')
add('ans', 'Respuesta: Hipoacusia de CONDUCCION (de transmision) del oido derecho en ambas pruebas.')
add('just', 'Justificacion: Rinne negativo = conduccion osea mayor que la aerea, propio de la hipoacusia '
            'conductiva. En hipoacusia de conduccion el Weber LATERALIZA hacia el oido enfermo (el derecho). '
            'Ambos hallazgos coinciden: hipoacusia conductiva derecha.')

add('note', 'La pregunta 29 no aparece en la numeracion original del documento.')

# ---- Continuan MCQ 30-37 ----
mcq(30,
    'Escoliosis toraco-lumbar de convexidad derecha. Cuando se sospecha origen POSTURAL?',
    [('a', 'Si la flexion del tronco hace desaparecer la desviacion.'),
     ('b', 'Si la gibosidad asienta en el lado de la convexidad.'),
     ('c', 'Si la asimetria del contorno abdominal es poco evidente.'),
     ('d', 'Si la desviacion persiste en decubito ventral.')],
    'a)',
    'La escoliosis postural (no estructurada) es flexible: se corrige/desaparece con la flexion del tronco o el '
    'decubito y NO presenta giba costal. Si persiste o hay gibosidad, es estructural.')

mcq(31,
    'En la luxacion ANTERIOR de hombro se encuentran los siguientes signos, EXCEPTO:',
    [('a', 'Signo del hachazo (hombro en charretera).'), ('b', 'Brazo en abduccion.'),
     ('c', 'Brazo en rotacion interna.'), ('d', 'Perdida del contorno del hombro.')],
    'c) Brazo en rotacion interna',
    'La luxacion anterior mantiene el brazo en ligera ABDUCCION y ROTACION EXTERNA. La rotacion interna fija es '
    'tipica de la luxacion POSTERIOR. El hombro en charretera y la perdida del contorno deltoideo si aparecen.')

mcq(32,
    'El signo del tempano (peloteo rotuliano) es util para:',
    [('a', 'Evaluar la estabilidad de los ligamentos cruzados.'),
     ('b', 'Detectar derrame articular (liquido en la cavidad).'),
     ('c', 'Identificar lesiones meniscales.'),
     ('d', 'Comprobar la integridad del tendon rotuliano.')],
    'b) Detectar derrame articular',
    'Al presionar la rotula contra la troclea femoral con liquido intraarticular, esta "flota" y rebota: confirma '
    'derrame.')

mcq(33,
    'Cual signo indica lesion del menisco MEDIAL de la rodilla?',
    [('a', 'Prueba de Lachman positiva.'),
     ('b', 'Dolor medial en la maniobra de valgo forzado.'),
     ('c', 'McMurray con chasquido palpable y dolor al extender la rodilla con rotacion externa.'),
     ('d', 'Signo del cajon posterior positivo.')],
    'c)',
    'La maniobra de McMurray con rotacion EXTERNA explora el menisco medial; el chasquido doloroso es positivo. '
    'Lachman valora el LCA, el valgo forzado el ligamento colateral medial y el cajon posterior el LCP.')

mcq(34,
    'La maniobra de Thomas se utiliza para:',
    [('a', 'Evaluar contractura en flexion de cadera (acortamiento del psoas iliaco).'),
     ('b', 'Detectar displasia congenita de cadera.'),
     ('c', 'Identificar pinzamiento femoroacetabular.'),
     ('d', 'Medir discrepancia de longitud de los miembros.')],
    'a)',
    'La prueba de Thomas pone de manifiesto la contractura en flexion de la cadera: al flexionar la cadera '
    'contralateral, la afectada se levanta de la camilla por acortamiento del iliopsoas.')

mcq(35,
    'Cual prueba evalua la integridad del ligamento cruzado ANTERIOR?',
    [('a', 'Prueba de Apley.'), ('b', 'Prueba de Lachman.'),
     ('c', 'Estres en varo.'), ('d', 'Maniobra de McMurray.')],
    'b) Prueba de Lachman',
    'La prueba de Lachman (y el cajon anterior) valora el LCA. Apley y McMurray exploran meniscos y el estres en '
    'varo el ligamento colateral lateral.')

mcq(36,
    'Para confirmar un derrame articular masivo (hemartrosis) con "rebote" de la rotula, el hallazgo se conoce como:',
    [('a', 'Signo del tempano.'), ('b', 'Signo de la onda rotuliana.'),
     ('c', 'Signo de la tecla.'), ('d', 'Prueba de pivot shift.')],
    'a) Signo del tempano (choque rotuliano)',
    'En derrames abundantes, al empujar la rotula esta choca y rebota contra el femur: signo del tempano o choque '
    'rotuliano. El signo de la onda se usa en derrames pequenos y el pivot shift valora inestabilidad del LCA.')

mcq(37,
    'Varon de 50 anos con arco doloroso entre 60-120 grados y prueba de Jobe (lata vacia) positiva. Diagnostico:',
    [('a', 'Lesion/desgarro del subescapular.'), ('b', 'Inestabilidad glenohumeral anterior.'),
     ('c', 'Tendinopatia del supraespinoso.'), ('d', 'Tendinitis del deltoides.')],
    'c) Tendinopatia del supraespinoso',
    'El arco doloroso medio (60-120 grados) y la prueba de Jobe positiva son caracteristicos del compromiso del '
    'supraespinoso, el tendon del manguito rotador mas frecuentemente afectado.')

add('rule')
add('note', 'Fin del banco de preguntas resueltas - Semiologia General y Propedeutica, U. de Caldas.')


# ----------------------------------------------------------------------------
# Render a PDF (sin librerias). Fuentes base 14 con WinAnsiEncoding.
# ----------------------------------------------------------------------------
def esc(s):
    return s.replace('\\', r'\\').replace('(', r'\(').replace(')', r'\)')


def encode(s):
    # cp1252 cubre los caracteres del espanol; reemplaza lo que no exista.
    return s.encode('cp1252', 'replace')


pages = []          # cada pagina: lista de instrucciones de texto
cur_ops = []
y = PAGE_H - MT


def new_page():
    global cur_ops, y
    if cur_ops:
        pages.append(cur_ops)
    cur_ops = []
    y = PAGE_H - MT


for style, text in blocks:
    fidx, size, leading, sb, indent, bold = STYLES[style]
    if style == 'rule':
        # linea horizontal
        if y - sb < MB:
            new_page()
        y -= sb
        cur_ops.append(('line', ML, y + 3, PAGE_W - MR, y + 3))
        y -= leading
        continue
    y -= sb
    max_w = USABLE - indent
    lines = wrap(text, size, max_w, bold)
    for ln in lines:
        if y - leading < MB:
            new_page()
        y -= leading
        cur_ops.append(('text', fidx, size, ML + indent, y, ln))

new_page()  # flush ultima

# Construir objetos PDF
objects = []


def add_obj(data):
    objects.append(data)
    return len(objects)  # numero de objeto (1-based)


# Reservaremos: 1 Catalog, 2 Pages, luego fonts, luego cada pagina (content+page)
font_regular = None  # placeholder ids set later

# Construir contenidos de cada pagina
page_content_streams = []
for ops in pages:
    parts = []
    for op in ops:
        if op[0] == 'text':
            _, fidx, size, x, ty, ln = op
            parts.append('BT /F%d %.2f Tf %.2f %.2f Td (%s) Tj ET' %
                         (fidx, size, x, ty, esc(ln)))
        elif op[0] == 'line':
            _, x1, y1, x2, y2 = op
            parts.append('0.45 w 0.5 0.5 0.5 RG %.2f %.2f m %.2f %.2f l S 0 0 0 RG' %
                         (x1, y1, x2, y2))
    stream = '\n'.join(parts)
    page_content_streams.append(stream)

# Asignacion de numeros de objeto
# 1: Catalog
# 2: Pages
# 3: Font F1 (Helvetica)
# 4: Font F2 (Helvetica-Bold)
# 5: Font F3 (Helvetica-Oblique)
# luego por cada pagina: content obj y page obj
num_pages = len(page_content_streams)
content_obj_ids = []
page_obj_ids = []
next_id = 6
for i in range(num_pages):
    content_obj_ids.append(next_id); next_id += 1
    page_obj_ids.append(next_id); next_id += 1

obj_bytes = {}

obj_bytes[1] = b'<< /Type /Catalog /Pages 2 0 R >>'
kids = ' '.join('%d 0 R' % pid for pid in page_obj_ids)
obj_bytes[2] = ('<< /Type /Pages /Count %d /Kids [%s] >>' % (num_pages, kids)).encode('latin-1')
obj_bytes[3] = b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>'
obj_bytes[4] = b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>'
obj_bytes[5] = b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Oblique /Encoding /WinAnsiEncoding >>'

for i in range(num_pages):
    raw = encode(page_content_streams[i])
    comp = zlib.compress(raw)
    cid = content_obj_ids[i]
    head = ('<< /Length %d /Filter /FlateDecode >>\nstream\n' % len(comp)).encode('latin-1')
    obj_bytes[cid] = head + comp + b'\nendstream'
    pid = page_obj_ids[i]
    page_dict = ('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.2f %.2f] '
                 '/Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> '
                 '/Contents %d 0 R >>' % (PAGE_W, PAGE_H, cid)).encode('latin-1')
    obj_bytes[pid] = page_dict

total_objs = next_id - 1

# Ensamblar archivo con tabla xref
out = bytearray()
out += b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'
offsets = {}
for i in range(1, total_objs + 1):
    offsets[i] = len(out)
    body = obj_bytes[i]
    out += ('%d 0 obj\n' % i).encode('latin-1')
    out += body
    out += b'\nendobj\n'

xref_pos = len(out)
out += ('xref\n0 %d\n' % (total_objs + 1)).encode('latin-1')
out += b'0000000000 65535 f \n'
for i in range(1, total_objs + 1):
    out += ('%010d 00000 n \n' % offsets[i]).encode('latin-1')
out += ('trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n'
        % (total_objs + 1, xref_pos)).encode('latin-1')

with open('Semiologia_Banco_Preguntas_Resueltas.pdf', 'wb') as f:
    f.write(out)

print('PDF generado con %d paginas y %d objetos.' % (num_pages, total_objs))
