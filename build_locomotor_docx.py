# -*- coding: utf-8 -*-
"""
Genera una guia practica imprimible (.docx) de exploracion semiologica
del aparato locomotor, tipo historia clinica, con cajitas de instrucciones
y espacios en blanco para anotar hallazgos.

Construye el .docx desde cero (zip + WordprocessingML) sin dependencias externas.
"""
import zipfile
from xml.sax.saxutils import escape

# ----------------------------------------------------------------------------
# Helpers de bajo nivel para WordprocessingML
# ----------------------------------------------------------------------------

NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')

# Paleta de colores (similar a los recuadros del material)
C_TITULO     = "1F3864"  # azul oscuro
C_REGION     = "2E5496"  # azul region
C_INSPECCION = "DEEAF6"  # azul claro
C_PALPACION  = "E2EFDA"  # verde claro
C_MOVILIDAD  = "FFF2CC"  # amarillo claro
C_MANIOBRA   = "FCE4D6"  # naranja claro
C_HEADER     = "D9D9D9"  # gris encabezado tabla
C_DATO       = "FFF2CC"  # amarillo dato clave
C_BLANCO     = "FFFFFF"


def esc(t):
    return escape(t if t is not None else "")


def run(text, bold=False, italic=False, size=20, color="000000"):
    """Devuelve un <w:r> (un 'run' de texto). size en half-points (20=10pt)."""
    rpr = "<w:rPr>"
    if bold:
        rpr += "<w:b/>"
    if italic:
        rpr += "<w:i/>"
    rpr += '<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (size, size)
    rpr += '<w:color w:val="%s"/>' % color
    rpr += '<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>'
    rpr += "</w:rPr>"
    return '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, esc(text))


def para(runs_xml, align=None, space_before=0, space_after=40, shading=None,
         border=False, line=None):
    """Devuelve un <w:p>. runs_xml puede ser una lista de runs o un string."""
    if isinstance(runs_xml, (list, tuple)):
        runs_xml = "".join(runs_xml)
    ppr = "<w:pPr>"
    sp = '<w:spacing w:before="%d" w:after="%d"' % (space_before, space_after)
    if line:
        sp += ' w:line="%d" w:lineRule="auto"' % line
    sp += "/>"
    ppr += sp
    if align:
        ppr += '<w:jc w:val="%s"/>' % align
    if shading:
        ppr += '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % shading
    if border:
        ppr += ('<w:pBdr>'
                '<w:top w:val="single" w:sz="6" w:space="2" w:color="BFBFBF"/>'
                '<w:left w:val="single" w:sz="6" w:space="2" w:color="BFBFBF"/>'
                '<w:bottom w:val="single" w:sz="6" w:space="2" w:color="BFBFBF"/>'
                '<w:right w:val="single" w:sz="6" w:space="2" w:color="BFBFBF"/>'
                '</w:pBdr>')
    ppr += "</w:pPr>"
    return "<w:p>%s%s</w:p>" % (ppr, runs_xml)


def empty_p(after=0):
    return '<w:p><w:pPr><w:spacing w:before="0" w:after="%d"/></w:pPr></w:p>' % after


def cell(content_xml, width=None, shading=None, valign="center", margins=True,
         borders=True):
    """Una celda <w:tc>."""
    tcpr = "<w:tcPr>"
    if width:
        tcpr += '<w:tcW w:w="%d" w:type="dxa"/>' % width
    if borders:
        tcpr += ('<w:tcBorders>'
                 '<w:top w:val="single" w:sz="6" w:color="9CA3AF"/>'
                 '<w:left w:val="single" w:sz="6" w:color="9CA3AF"/>'
                 '<w:bottom w:val="single" w:sz="6" w:color="9CA3AF"/>'
                 '<w:right w:val="single" w:sz="6" w:color="9CA3AF"/>'
                 '</w:tcBorders>')
    if shading:
        tcpr += '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % shading
    if margins:
        tcpr += ('<w:tcMar>'
                 '<w:top w:w="60" w:type="dxa"/><w:left w:w="90" w:type="dxa"/>'
                 '<w:bottom w:w="60" w:type="dxa"/><w:right w:w="90" w:type="dxa"/>'
                 '</w:tcMar>')
    tcpr += '<w:vAlign w:val="%s"/>' % valign
    tcpr += "</w:tcPr>"
    if isinstance(content_xml, (list, tuple)):
        content_xml = "".join(content_xml)
    if not content_xml:
        content_xml = empty_p()
    return "<w:tc>%s%s</w:tc>" % (tcpr, content_xml)


def row(cells_xml, height=None, header=False):
    trpr = ""
    pr = ""
    if height:
        pr += '<w:trHeight w:val="%d" w:hRule="atLeast"/>' % height
    if header:
        pr += "<w:tblHeader/>"
    if pr:
        trpr = "<w:trPr>%s</w:trPr>" % pr
    return "<w:tr>%s%s</w:tr>" % (trpr, "".join(cells_xml))


def table(rows_xml, widths):
    grid = "".join('<w:gridCol w:w="%d"/>' % w for w in widths)
    total = sum(widths)
    tblpr = ('<w:tblPr>'
             '<w:tblW w:w="%d" w:type="dxa"/>'
             '<w:tblBorders>'
             '<w:top w:val="single" w:sz="6" w:color="9CA3AF"/>'
             '<w:left w:val="single" w:sz="6" w:color="9CA3AF"/>'
             '<w:bottom w:val="single" w:sz="6" w:color="9CA3AF"/>'
             '<w:right w:val="single" w:sz="6" w:color="9CA3AF"/>'
             '<w:insideH w:val="single" w:sz="6" w:color="9CA3AF"/>'
             '<w:insideV w:val="single" w:sz="6" w:color="9CA3AF"/>'
             '</w:tblBorders>'
             '<w:tblLayout w:type="fixed"/>'
             '</w:tblPr>' % total)
    return ('<w:tbl>%s<w:tblGrid>%s</w:tblGrid>%s</w:tbl>'
            % (tblpr, grid, "".join(rows_xml)))


# ----------------------------------------------------------------------------
# Componentes de alto nivel
# ----------------------------------------------------------------------------
FULL = 10800  # ancho util con margenes 0.75"

def heading_region(num, titulo):
    """Barra de titulo de region a todo el ancho."""
    c = cell([para(run("%s. %s" % (num, titulo), bold=True, size=26, color="FFFFFF"),
                   space_after=0)],
             width=FULL, shading=C_REGION, valign="center")
    return table([row([c], height=380)], [FULL])


def step_box(label, color, instruccion, espacio_lineas=2):
    """Caja de un paso: fila instruccion (color) + fila en blanco para escribir."""
    # Fila 1: instruccion
    inst_runs = [run(label + ":  ", bold=True, size=19, color="1F3864")]
    inst_runs.append(run(instruccion, size=19, color="404040"))
    c1 = cell([para(inst_runs, space_after=0)], width=FULL, shading=color)
    r1 = row([c1])
    # Fila 2: espacio en blanco para hallazgos
    blank = [para(run("Hallazgos:", italic=True, size=17, color="808080"), space_after=20)]
    for _ in range(espacio_lineas):
        blank.append(empty_p(after=60))
    c2 = cell(blank, width=FULL, shading=C_BLANCO, valign="top")
    r2 = row([c2], height=max(360, espacio_lineas * 260))
    return table([r1, r2], [FULL])


def maniobras_table(maniobras):
    """Tabla de maniobras: Maniobra | Como hacerla | Positivo / que evalua | Hallazgo(blanco)."""
    w = [2150, 4400, 2350, 1900]
    # encabezado
    hcells = [
        cell([para(run("Maniobra / Signo", bold=True, size=18, color="FFFFFF"), space_after=0)],
             width=w[0], shading=C_MANIOBRA_HDR),
        cell([para(run("Cómo se realiza (semiotecnia)", bold=True, size=18, color="FFFFFF"), space_after=0)],
             width=w[1], shading=C_MANIOBRA_HDR),
        cell([para(run("Positivo / qué evalúa", bold=True, size=18, color="FFFFFF"), space_after=0)],
             width=w[2], shading=C_MANIOBRA_HDR),
        cell([para(run("Hallazgo", bold=True, size=18, color="FFFFFF"), space_after=0)],
             width=w[3], shading=C_MANIOBRA_HDR),
    ]
    rows = [row(hcells, header=True)]
    for nombre, como, positivo in maniobras:
        c = [
            cell([para(run(nombre, bold=True, size=18, color="833C00"), space_after=0)],
                 width=w[0], shading=C_MANIOBRA, valign="top"),
            cell([para(run(como, size=18, color="404040"), space_after=0)],
                 width=w[1], valign="top"),
            cell([para(run(positivo, size=18, color="404040"), space_after=0)],
                 width=w[2], valign="top"),
            cell("", width=w[3], valign="top"),
        ]
        rows.append(row(c, height=520))
    return maniobras_intro() + table(rows, w)


C_MANIOBRA_HDR = "C55A11"  # naranja oscuro encabezado


def maniobras_intro():
    return para([run("MANIOBRAS ESPECIALES", bold=True, size=20, color="833C00")],
                space_before=80, space_after=40)


def step_title(text):
    return para([run(text, bold=True, size=20, color="1F3864")],
                space_before=100, space_after=20)


def nota_caja(texto, titulo="PERLA DE EXAMEN", color="FFF2CC", tcolor="7F6000"):
    runs = [run(titulo + ":  ", bold=True, size=18, color=tcolor),
            run(texto, size=18, color="404040")]
    c = cell([para(runs, space_after=0)], width=FULL, shading=color)
    return table([row([c])], [FULL])


# ----------------------------------------------------------------------------
# CONTENIDO  (basado en el material aportado por el usuario)
# ----------------------------------------------------------------------------

body = []

# ---- Portada / encabezado ----
body.append(para([run("GUÍA PRÁCTICA DE EXPLORACIÓN", bold=True, size=40, color=C_TITULO)],
                 align="center", space_after=20))
body.append(para([run("APARATO LOCOMOTOR (SISTEMA OSTEOARTICULAR)", bold=True, size=30, color=C_REGION)],
                 align="center", space_after=20))
body.append(para([run("Historia clínica semiológica · Inspección · Palpación · Movilidad · Maniobras especiales",
                      italic=True, size=19, color="595959")],
                 align="center", space_after=120))

# Datos del paciente (cajita rellenable)
def campo(label, ancho):
    return cell([para([run(label + ": ", bold=True, size=18, color="1F3864")], space_after=0)],
                width=ancho, shading=C_BLANCO, valign="center")

dw = FULL // 2
fila1 = row([campo("Nombre del paciente", dw), campo("Edad", dw)], height=320)
fila2 = row([campo("N.º de historia / Documento", dw), campo("Cama / Habitación", dw)], height=320)
fila3 = row([campo("Servicio / Unidad", dw), campo("Fecha", dw)], height=320)
fila4 = row([campo("Motivo de consulta", FULL)], height=320)
fila4b = row([campo("Examinador(a)", FULL)], height=320)
body.append(table([fila1, fila2, fila3, fila4, fila4b], [dw, dw]))
body.append(empty_p(after=80))

# Regla de oro
body.append(nota_caja(
    "Todo examen osteoarticular sigue SIEMPRE la misma secuencia: Inspección → Palpación → "
    "Movilidad (activa, pasiva y contra resistencia) → Maniobras especiales. Compara SIEMPRE "
    "el lado afectado con el lado sano (examen comparativo y simétrico). La anamnesis orienta; el examen confirma.",
    titulo="REGLA DE ORO", color=C_DATO, tcolor="7F6000"))
body.append(empty_p(after=40))

# Leyenda de colores
leg_w = [FULL//4]*4
leg = row([
    cell([para(run("Inspección", bold=True, size=17, color="1F3864"), space_after=0)], width=leg_w[0], shading=C_INSPECCION),
    cell([para(run("Palpación", bold=True, size=17, color="375623"), space_after=0)], width=leg_w[1], shading=C_PALPACION),
    cell([para(run("Movilidad", bold=True, size=17, color="7F6000"), space_after=0)], width=leg_w[2], shading=C_MOVILIDAD),
    cell([para(run("Maniobras", bold=True, size=17, color="833C00"), space_after=0)], width=leg_w[3], shading=C_MANIOBRA),
], height=300)
body.append(para([run("Código de color de las cajitas:", bold=True, size=17, color="595959")], space_before=40, space_after=20))
body.append(table([leg], leg_w))

# Salto de pagina antes de empezar regiones
body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')

# ====================================================================
# Definicion de regiones
# Cada region: dict con inspeccion, palpacion, movilidad, maniobras, notas
# ====================================================================

def build_region(num, titulo, inspeccion, palpacion, movilidad, maniobras,
                 perla=None, page_break_after=True):
    body.append(heading_region(num, titulo))
    body.append(step_title("1) INSPECCIÓN"))
    body.append(step_box("Cómo explorar", C_INSPECCION, inspeccion, espacio_lineas=2))
    body.append(step_title("2) PALPACIÓN"))
    body.append(step_box("Cómo explorar", C_PALPACION, palpacion, espacio_lineas=2))
    body.append(step_title("3) MOVILIDAD"))
    body.append(step_box("Cómo explorar", C_MOVILIDAD, movilidad, espacio_lineas=2))
    if maniobras:
        body.append(maniobras_table(maniobras))
    if perla:
        body.append(empty_p(after=40))
        body.append(nota_caja(perla, titulo="PERLA DE EXAMEN", color=C_DATO, tcolor="7F6000"))
    if page_break_after:
        body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')


# -------------------- 1. COLUMNA CERVICAL --------------------
build_region(
    "1", "COLUMNA CERVICAL",
    inspeccion="Paciente sentado o de pie, sin camisa. Observa la posición de la cabeza (centrada sobre la línea media), "
               "simetría de hombros y trapecios, contracturas visibles, tortícolis y actitud antálgica.",
    palpacion="Recorre apófisis espinosas (línea media) y musculatura paravertebral/trapecio buscando dolor, "
              "contractura o puntos gatillo. Palpa la ATM (por delante del trago) buscando dolor o chasquidos. "
              "Busca adenopatías.",
    movilidad="Activa y luego pasiva, desde posición neutra (mirada al frente). Flexión 45–60° (mentón al pecho); "
              "Extensión 45–75°; Flexión lateral 40–45° a cada lado (oreja al hombro); Rotación 70–80° (origen en C1–C2). "
              "Registra limitación y dolor.",
    maniobras=[
        ("Spurling", "Extiende e inclina el cuello hacia el lado sintomático; aplica presión axial firme sobre el vértice de la cabeza.",
         "Reproduce dolor radicular (corrientazo) hacia hombro/brazo → compresión foraminal."),
        ("Distracción cervical", "Tracciona suavemente la cabeza hacia arriba.",
         "Alivia los síntomas radiculares → confirma origen radicular (junto con Spurling +)."),
        ("Adson", "Localiza el pulso radial; abduce/extiende algo el brazo, gira la cabeza al lado examinado y pide inspiración profunda en apnea.",
         "Disminuye/desaparece el pulso o aparecen síntomas → compresión del estrecho torácico."),
        ("Wright (hiperabducción)", "Hiperabduce ambos brazos por encima de la cabeza.",
         "Reproduce síntomas o abole el pulso → compresión por pectoral menor."),
        ("De Klein (con precaución)", "En decúbito con cabeza al borde de la camilla, hiperextensión y rotación.",
         "Vértigo, nistagmo o náuseas → compromiso de arteria vertebral. Suspender de inmediato."),
    ],
    perla="En todo trauma cervical de alta energía: inmovilizar (collar) y aplicar criterios (NEXUS / regla canadiense) "
          "ANTES de explorar la movilidad. Recuerda el dolor referido: IAM (hombro/cuello izq.), colecistitis e irritación "
          "diafragmática (hombro/cuello der., nervio frénico C3–C5).",
)

# -------------------- 2. HOMBRO --------------------
build_region(
    "2", "HOMBRO",
    inspeccion="Observa desde que el paciente entra (cómo mueve y protege el brazo). Compara ambos hombros: contorno "
               "redondeado del deltoides, atrofias, tumefacciones, cicatrices. Busca 'hombro en charretera' (luxación) y "
               "actitud antálgica (signo del cabestrillo: sostiene el codo con la mano contraria).",
    palpacion="Sistemática y comparativa. Anterior: corredera bicipital, troquíter (supraespinoso), articulación "
              "acromioclavicular. Posterior: trapecio, romboides, infraespinoso, ángulo superomedial de la escápula. "
              "Para el manguito: desde atrás, lleva el brazo a extensión leve y palpa la inserción del supraespinoso por delante del acromion.",
    movilidad="Activa y pasiva, comparando lados. Flexión 0–180°; Extensión 0–45/60°; Abducción 0–180°; Aducción 0–30/45°; "
              "Rotación externa (codo a 90°) 0–80/90°; Rotación interna 0–90° (pulgar alcanza ~T7). Ritmo escapulohumeral 2:1.",
    maniobras=[
        ("Rascado de Apley", "Fase alta: mano por detrás de la cabeza al ángulo superior de la escápula opuesta. Fase baja: mano por detrás de la espalda al ángulo inferior opuesto.",
         "Dolor o asimetría → patología del manguito o capsulitis (screening global)."),
        ("Jobe (lata vacía)", "Brazo a 90° de abducción, 30° de flexión horizontal y pulgar hacia abajo; empuja contra resistencia.",
         "Dolor/debilidad → supraespinoso."),
        ("Patte", "Codo a 90°; rotación externa contra resistencia.",
         "Dolor/debilidad → infraespinoso / redondo menor."),
        ("Gerber (lift-off)", "Dorso de la mano sobre la región lumbar; pide separarla de la espalda.",
         "No puede separar la mano → subescapular."),
        ("Neer / Hawkins", "Maniobras de pinzamiento subacromial (elevación pasiva / rotación interna en flexión).",
         "Dolor → pinzamiento (impingement) subacromial."),
        ("Aprensión / recolocación", "Brazo en abducción 90° y rotación externa máxima; luego presión posterior sobre la cabeza humeral.",
         "Aprensión (miedo a luxación) que alivia con recolocación → inestabilidad anterior."),
        ("Signo del surco", "Tracción firme del brazo hacia abajo (caudal).",
         "Surco visible entre acromion y cabeza humeral → inestabilidad inferior."),
        ("Desault", "Fija la escápula por su ángulo inferior y pide abducción.",
         "Arco glenohumeral reducido al fijar la escápula → patología glenohumeral/manguito."),
    ],
    perla="Antes y después de reducir una luxación de hombro, documenta SIEMPRE el nervio axilar (sensibilidad en 'parche del "
          "sargento' y contracción del deltoides) y el pulso radial. Luxación anterior (>90%): charretera + signo del hachazo + "
          "brazo en abducción y rotación externa fija.",
)

# -------------------- 3. CODO --------------------
build_region(
    "3", "CODO",
    inspeccion="En extensión valora el eje: valgo fisiológico (ángulo de carga) de 5–15°. Busca tumefacción (bursitis "
               "olecraniana), deformidades (cubitus varus/valgus), rubor y cambios de coloración.",
    palpacion="Relieves: epicóndilo lateral, epicóndilo medial (epitróclea) y olécranon → triángulo de Hueter en flexión "
              "(se alinean en extensión). Palpa el surco del nervio cubital (entre olécranon y epitróclea): la percusión "
              "reproduce corrientazo al 4.º–5.º dedos (Tinel cubital). Palpa la bolsa olecraniana.",
    movilidad="Flexión 0–145/150°; Extensión 0° (hasta 5–10° de hiperextensión en laxos). Prono-supinación 0–80/90° "
              "con el codo flexionado a 90° y pegado al cuerpo (depende de las radiocubitales, no del codo).",
    maniobras=[
        ("Cozen", "Estabiliza el codo; el paciente extiende la muñeca con el puño cerrado mientras te opones.",
         "Dolor en epicóndilo lateral → epicondilitis lateral ('codo de tenista')."),
        ("Mill", "Estiramiento pasivo de los extensores: flexión de muñeca con codo extendido.",
         "Dolor en epicóndilo lateral → epicondilitis lateral."),
        ("Maniobra inversa (epitroclear)", "Te opones a la flexión de la muñeca del paciente.",
         "Dolor en epicóndilo medial → epicondilitis medial ('codo de golfista')."),
        ("Tinel cubital", "Percute el nervio cubital en el surco retroepitroclear.",
         "Corrientazo hacia 4.º–5.º dedos → síndrome del túnel cubital."),
    ],
    perla="Triángulo de Hueter: se CONSERVA en la fractura supracondílea (lesión proximal a la articulación) y se PIERDE en "
          "la luxación de codo. En la fractura supracondílea del niño: explora siempre pulso radial, relleno capilar y función "
          "sensitivomotora (riesgo de lesión de arteria braquial / nervio mediano y contractura de Volkmann).",
)

# -------------------- 4. MUÑECA Y MANO --------------------
build_region(
    "4", "MUÑECA Y MANO",
    inspeccion="Observa eminencias tenar e hipotenar, alineación de los dedos y deformidades: cuello de cisne y ojal "
               "(boutonnière) y desviación cubital 'en ráfaga' (artritis reumatoide); nódulos de Heberden (IFD) y Bouchard (IFP) "
               "(artrosis); contractura de Dupuytren (4.º–5.º dedos). Busca 'dorso de tenedor' (Colles) o 'pala de jardinero' (Smith).",
    palpacion="Articulación por articulación (MCF, IFP, IFD) buscando dolor, calor, tumefacción sinovial (elástica) o "
              "nódulos duros; usa palpación bidigital para sinovitis. Palpa la tabaquera anatómica: dolor tras caída con mano "
              "extendida sugiere fractura de escafoides.",
    movilidad="Muñeca: flexión 80°, extensión 70°, desviación radial 20°, desviación cubital 30–35°. Explora flexoextensión "
              "de dedos, pinza y oposición del pulgar. Valora fuerza y destreza para actividades (abotonar, pinzar).",
    maniobras=[
        ("Tinel (carpo)", "Percute el nervio mediano en la cara palmar de la muñeca.",
         "Parestesias/corrientazo a dedos 1–3 → túnel del carpo."),
        ("Phalen", "Muñecas en flexión máxima (90°) enfrentando el dorso de ambas manos, 30–60 s.",
         "Reproduce parestesias en territorio del mediano → túnel del carpo."),
        ("Finkelstein", "Pulgar dentro del puño; desviación cubital de la muñeca.",
         "Dolor agudo en estiloides radial → tenosinovitis de De Quervain."),
        ("Froment", "Pide sujetar un papel entre pulgar e índice y tira de él.",
         "Flexiona la falange distal del pulgar (compensa) → parálisis cubital (aductor del pulgar)."),
        ("Prueba de la tarjeta", "Coloca una tarjeta entre dos dedos y pide que la retenga.",
         "No la retiene → debilidad de interóseos (nervio cubital)."),
        ("Signo del 'OK'", "Pide formar un círculo con pulgar e índice y separar el resto de dedos.",
         "Círculo aplanado → mediano; falla extensión → radial; no separa dedos → cubital."),
    ],
    perla="Es Finkelstein, no 'Frankenstein'. Manos características por nervio: Radial → mano péndula (caída); Mediano → mano "
          "del predicador/simio; Cubital → mano en garra. El dolor en tabaquera tras caída obliga a descartar escafoides aunque "
          "la radiografía inicial sea normal (riesgo de necrosis avascular).",
)

# -------------------- 5. COLUMNA TORACOLUMBAR Y SACROILÍACA --------------------
build_region(
    "5", "COLUMNA TORACOLUMBAR Y ARTICULACIÓN SACROILÍACA",
    inspeccion="Paciente de pie, con poca ropa, en 3 planos. POSTERIOR: alineación de apófisis espinosas con el pliegue "
               "interglúteo (escoliosis), simetría de escápulas, pliegues glúteos/poplíteos (dismetría). LATERAL: curvaturas "
               "(lordosis cervical/lumbar, cifosis dorsal/sacra), hipercifosis ('giba'). ANTERIOR: simetría de hombros, tórax y EIAS.",
    palpacion="Apófisis espinosas (descendente, presión firme), espacios interespinosos y musculatura paravertebral "
              "(contractura). Percusión suave sobre espinosas: dolor 'exquisito' orienta a fractura, infección o tumor. "
              "Reparos: C7 (vértebra prominente), línea de las crestas ilíacas ≈ L4–L5, hoyuelos de Venus ≈ S2.",
    movilidad="Flexión (tocar los pies), extensión, inclinaciones laterales y rotaciones del tronco. Observa la marcha "
              "(base, simetría, cojera) y la marcha en talones (L4–L5) y en puntas (S1) como cribado radicular motor.",
    maniobras=[
        ("Test de Adams", "El paciente flexiona el tronco hacia delante, rodillas extendidas y brazos colgando; observa desde atrás.",
         "Aparece giba costal (rotación) → escoliosis estructural; si desaparece → postural."),
        ("Signo de la plomada", "Plomada desde la apófisis espinosa de C7 dejándola caer por la espalda.",
         "Cae lateral al pliegue interglúteo → desequilibrio del eje (escoliosis descompensada)."),
        ("Test de Schober", "Marca L5–S1 y un punto 10 cm por encima; pide flexión anterior máxima y vuelve a medir.",
         "Aumento < 5 cm → rigidez lumbar (p. ej., espondilitis anquilosante)."),
        ("Lasègue", "En decúbito supino, eleva la pierna con la rodilla en EXTENSIÓN.",
         "Dolor radicular a 30–70° → irritación de raíz (L5–S1)."),
        ("Bragard", "Eleva hasta justo antes del dolor y añade dorsiflexión pasiva del pie.",
         "Reaparece el dolor irradiado → confirma origen neural (sensibiliza Lasègue)."),
        ("Patrick (FABERE)", "Tobillo sobre la rodilla opuesta (forma de '4'); fija la pelvis y empuja la rodilla hacia la camilla.",
         "Dolor inguinal → cadera; glúteo/sacro → sacroilíaca; corrientazo → raíz."),
        ("Maniobras 'en libro'", "Presión sobre ambas EIAS hacia afuera (abrir) o hacia la línea media (cerrar).",
         "Dolor sacro a la provocación → patología sacroilíaca."),
    ],
    perla="Dolor mecánico: mejora con reposo, empeora con actividad. Dolor inflamatorio: empeora con reposo, rigidez "
          "matutina > 30 min, mejora con el movimiento. El Lasègue contralateral (cruzado) es muy específico de hernia discal. "
          "Si una desviación en bipedestación desaparece al sentarse → es dismetría, no escoliosis estructural.",
)

# -------------------- 6. CADERA --------------------
build_region(
    "6", "CADERA",
    inspeccion="Observa la marcha desde que entra (cojera antálgica vs. no antálgica, marcha 'en pato'). De pie: simetría "
               "de crestas ilíacas y pliegues inguinales/glúteos (desnivel → posible acortamiento de un miembro).",
    palpacion="Puntos dolorosos según localización: anterior/inguinal (articular, coxartrosis), lateral/trocantérea "
              "(bursitis trocantérea, abductores), posterior (sacroilíaca/lumbar referido). Mide longitud REAL (EIAS → maléolo "
              "interno) y APARENTE (ombligo → maléolo interno).",
    movilidad="Activa y pasiva (mejor en decúbito en ancianos/hospitalizados). Flexión ~120° (rodilla flexionada); "
              "Extensión 15–30° (fijando la pelvis); Abducción ~45°; Aducción 20–30°; Rotación interna 35–45°; Rotación externa ~45°.",
    maniobras=[
        ("Galeazzi (Allis)", "Decúbito supino; flexiona ambas caderas y rodillas con los pies juntos sobre la camilla.",
         "Una rodilla más baja (tibia corta) o más adelantada (fémur corto/luxación) → dismetría o luxación congénita."),
        ("Trendelenburg", "El paciente se sostiene sobre una pierna y eleva la otra; observa la pelvis desde atrás.",
         "La pelvis CAE hacia el lado elevado → insuficiencia del glúteo medio del lado que APOYA."),
        ("Ortolani / Barlow", "Neonatos: Ortolani reduce (clunk al abducir); Barlow luxa (al aducir y empujar).",
         "Clunk / inestabilidad → displasia del desarrollo de la cadera."),
        ("Patrick (FABERE)", "Forma de '4'; fija pelvis contralateral y presiona la rodilla hacia la camilla.",
         "Dolor inguinal → patología coxofemoral."),
    ],
    perla="Coxartrosis: la limitación dolorosa de la ROTACIÓN INTERNA es el signo más precoz. Trauma: fractura de cuello "
          "femoral → miembro acortado y en rotación EXTERNA (en el anciano la fractura suele preceder a la caída). Luxación "
          "posterior (la más frecuente): aducción + rotación interna ('bañista sorprendida'); anterior: abducción + rotación externa.",
)

# -------------------- 7. RODILLA --------------------
build_region(
    "7", "RODILLA",
    inspeccion="En 3 planos: ejes (genu varo 'en paréntesis', genu valgo 'en X', recurvatum, flexum). Busca derrame "
               "(rodilla 'insuflada', se borran las depresiones parapatelares), atrofia del cuádriceps, masa poplítea (quiste de "
               "Baker) y bursitis prerrotuliana/infrarrotuliana.",
    palpacion="Interlínea articular medial y lateral (rodilla en ligera flexión): dolor → lesión meniscal. Palpa rótula, "
              "tendones y fondos de saco. Mide perímetros del muslo (a 10–15 cm del polo superior de la rótula) para detectar atrofia.",
    movilidad="Flexoextensión 0° → 130–140° (en decúbito dorsal); valora crepitación. Para la rotación, aísla en decúbito "
              "ventral con la rodilla a 90° fijando el muslo (si no, mueves la cadera).",
    maniobras=[
        ("Témpano (peloteo rotuliano)", "Rodilla en extensión; comprime el fondo de saco suprarrotuliano y empuja la rótula contra el fémur.",
         "La rótula 'flota', choca y rebota → derrame articular."),
        ("Fairbank (aprensión)", "Empuja la rótula hacia lateral mientras el paciente flexiona lentamente la rodilla.",
         "Dolor/aprensión, detiene la maniobra → inestabilidad/luxación rotuliana."),
        ("Cajón anterior", "Rodilla a 90°, pie fijo; tracciona la tibia proximal hacia delante.",
         "Desplazamiento anterior excesivo → lesión del LCA."),
        ("Cajón posterior / sag", "Misma posición; empuja la tibia hacia atrás (o observa de perfil si 'cae').",
         "Desplazamiento posterior → lesión del LCP."),
        ("Lachman", "Rodilla en ligera flexión (20–30°); fija el fémur y desplaza la tibia hacia delante.",
         "Desplazamiento anterior con tope BLANDO → LCA (la más sensible)."),
        ("McMurray", "Flexión máxima; rotación externa + extensión (menisco medial) / rotación interna + extensión (lateral).",
         "Chasquido o dolor en interlínea → desgarro meniscal."),
        ("Apley (rodilla)", "Decúbito ventral, rodilla a 90°; compresión axial con rotación, luego tracción con rotación.",
         "Dolor que mejora con tracción → meniscal; dolor en ambas → ligamento/cápsula."),
        ("Bostezos (valgo/varo)", "Fuerza valgo (apoyo lateral) o varo (apoyo medial), en extensión y a 20–30°.",
         "Apertura anormal de la interlínea → lesión del colateral medial (LCM) o lateral (LCL)."),
    ],
    perla="Compara SIEMPRE con la rodilla sana para distinguir laxitud fisiológica de lesión. Tríada infausta (O'Donoghue): "
          "valgo-rotación → LCA + LCM + menisco medial. Bloqueo súbito → cuerpo libre o menisco 'en asa de cubo'; 'falseo' (giving "
          "way) → insuficiencia del LCA.",
)

# -------------------- 8. PIE Y TOBILLO --------------------
build_region(
    "8", "PIE Y TOBILLO",
    inspeccion="Descalzo, de pie. Valora retropié, mediopié y antepié; eritema o equimosis. Arco longitudinal medial en "
               "vista lateral: pie plano (arco colapsado), pie cavo (arco exagerado). Busca hallux valgus ('juanete'), dedos en "
               "garra y deformidades. Inspecciona el desgaste de la suela del calzado y las callosidades plantares.",
    palpacion="Maléolos y ligamentos (lateral: peroneoastragalino anterior, peroneocalcáneo; medial: deltoideo). Túnel del "
              "tarso (detrás del maléolo medial): Tinel → síndrome del túnel tarsiano. Cabezas metatarsianas y 3.er espacio "
              "interdigital (neuroma de Morton). Inserción de fascia plantar en calcáneo (fascitis).",
    movilidad="Dorsiflexión y flexión plantar del tobillo; inversión/eversión del retropié; flexoextensión de los dedos. "
              "Cribado motor: marcha en talones (dorsiflexión, L4–L5) y en puntas (flexión plantar, S1).",
    maniobras=[
        ("Bostezos del tobillo", "Fuerza varo (estresa ligamentos LATERALES) o valgo (estresa el deltoideo MEDIAL).",
         "Apertura excesiva o sensación de que cede → inestabilidad ligamentaria."),
        ("Cajón anterior del tobillo", "Fija la pierna y desplaza el retropié (calcáneo/astrágalo) hacia delante.",
         "Desplazamiento anormal del astrágalo → insuficiencia del LPAA."),
        ("Tinel (túnel del tarso)", "Percute por detrás del maléolo medial (nervio tibial posterior).",
         "Parestesias en la planta → síndrome del túnel tarsiano."),
        ("Signo de Mulder", "Compresión latero-lateral del antepié palpando el 3.er espacio.",
         "Resalto doloroso → neuroma de Morton."),
    ],
    perla="Esguince por INVERSIÓN (planta hacia la línea media) es el más frecuente → ligamentos laterales. Eversión → "
          "deltoideo (menos frecuente pero más grave). Reglas de Ottawa: deciden si se necesita radiografía (dolor óseo en "
          "maléolos, base del 5.º metatarsiano o escafoides, o incapacidad para dar 4 pasos). Dermatomas del pie: L4 medial, "
          "L5 dorso/central, S1 lateral y planta.",
    page_break_after=False,
)

# Cierre
body.append(empty_p(after=80))
body.append(nota_caja(
    "Razona antes que memorizar: comprende la biomecánica de cada maniobra ('¿para qué coloco la estructura en esta "
    "posición?'). Compara siempre con el lado sano. Explora el miembro y la columna como una unidad funcional: una articulación "
    "repercute en las demás.",
    titulo="RECOMENDACIÓN FINAL", color=C_PALPACION, tcolor="375623"))
body.append(empty_p(after=40))
body.append(para([run("Material elaborado a partir de las clases de Semiología (Aparato Locomotor). "
                      "Referencias guía: Argente & Álvarez · Cediel · Gerstner · Hoppenfeld · Buckup · Magee. Uso académico.",
                      italic=True, size=16, color="808080")], align="center"))

# ----------------------------------------------------------------------------
# Documento final
# ----------------------------------------------------------------------------
sectPr = ('<w:sectPr>'
          '<w:pgSz w:w="12240" w:h="15840"/>'
          '<w:pgMar w:top="1080" w:right="1080" w:bottom="1080" w:left="1080" '
          'w:header="720" w:footer="720" w:gutter="0"/>'
          '</w:sectPr>')

document_xml = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<w:document %s><w:body>%s%s</w:body></w:document>'
                % (NS, "".join(body), sectPr))

content_types = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                 '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                 '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                 '<Default Extension="xml" ContentType="application/xml"/>'
                 '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                 '</Types>')

rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '</Relationships>')

out = "Guia_Practica_Aparato_Locomotor.docx"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", content_types)
    z.writestr("_rels/.rels", rels)
    z.writestr("word/document.xml", document_xml)

print("OK ->", out)
print("Tamano document.xml:", len(document_xml), "bytes")
