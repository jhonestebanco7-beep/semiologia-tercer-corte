# -*- coding: utf-8 -*-
from docx_builder import Doc, C_PRIMARY, C_ACCENT, C_GREEN, C_RED, C_GREY
import diagramas as dg

# Generar (o regenerar) todos los diagramas y guardar sus tamanos
SZ = {}
for fn in dg.ALL:
    path, w, h = fn()
    SZ[path] = (w, h)


def img(d, name, caption):
    path = f"diagramas/{name}.png"
    w, h = SZ[path]
    d.image(path, w, h, caption=caption)


d = Doc()

B = lambda t: (t, {"bold": True})
I = lambda t: (t, {"italic": True})
BR = lambda t: (t, {"bold": True, "color": C_RED})
BG = lambda t: (t, {"bold": True, "color": C_GREEN})

# ===================== PORTADA =====================
d.title("GUIA PRACTICA: REFLEJOS Y SIGNOS RADICULARES",
        "Semiotecnia paso a paso para la ronda hospitalaria")
d.para([B("Con diagramas esquematicos de cada maniobra")], after=40)
d.para([(("Documento de estudio y consulta rapida. Basado en los apuntes de clase del estudiante "
          "(Cediel; Argente & Alvarez) y complementado con semiologia/neurologia clasica "
          "(DeJong, Bickerstaff, Bates) donde el material lo requeria. Las cruces (+), niveles medulares "
          "y maniobras siguen la convencion habitual; verifica siempre contra las diapositivas de tu docente."),
         {"italic": True, "color": C_GREY, "size": 10})], after=60)

d.callout("Como usar esta guia",
          [("Estructura: "), B("PARTE 1 - Reflejos"), (" (teoria + tecnica), "),
           B("PARTE 2 - Signos radiculares"), (", "), B("PARTE 3 - Manual paso a paso"),
           (", y al final un "), B("CHECKLIST"), (" y un "), B("GLOSARIO"),
           (". Los diagramas muestran la posicion y donde percutir. Cajas azules = perlas; rojas = alarma.")],
          color=C_ACCENT)

# =====================================================================
# PARTE 1 - REFLEJOS
# =====================================================================
d.h1("PARTE 1 - REFLEJOS")

d.h2("1.1 Que es un reflejo y el arco reflejo")
d.para(["Un reflejo es una respuesta motora o secretora ", B("involuntaria, estereotipada y predecible"),
        " ante un estimulo adecuado. No requiere voluntad ni conciencia: el circuito nervioso responde de forma "
        "automatica. Para que ocurra, debe estar integro el ", B("arco reflejo"), "."])
img(d, "arco_reflejo", "Figura 1. Arco reflejo miotatico: el estimulo (1) activa el receptor, viaja por la via "
    "aferente (2) hasta la medula (3, centro integrador), y la orden vuelve por la via eferente (4) al musculo, "
    "que se contrae (5).")
d.callout("Precision importante",
          ["El centro integrador NO siempre es el cerebro. En los reflejos osteotendinosos (miotaticos) esta en la "
           "MEDULA ESPINAL; en algunos craneales, en la protuberancia/tronco; solo algunos complejos involucran "
           "estructuras superiores."], color=C_ACCENT)
d.h3("Componentes del arco reflejo")
d.bullets([
    [B("Receptor: "), "capta el estimulo (huso neuromuscular, organo tendinoso de Golgi, receptores cutaneos)."],
    [B("Via aferente (sensitiva): "), "conduce el impulso hasta el centro integrador."],
    [B("Centro integrador: "), "medula espinal o tronco encefalico, donde se procesa."],
    [B("Via eferente (motora): "), "lleva la orden hasta el efector."],
    [B("Efector: "), "musculo (se contrae) o glandula (secreta)."],
])

d.h2("1.2 Propiedades fisiologicas de los reflejos")
d.table(
    ["Propiedad", "Definicion"],
    [
        ["Umbral", "Intensidad minima del estimulo capaz de desencadenar la respuesta. Por debajo, no hay reflejo."],
        ["Latencia", "Tiempo entre el estimulo y la respuesta (lo que tarda el impulso en recorrer el arco)."],
        ["Periodo refractario", "Tiempo que necesita la membrana para repolarizarse; durante el, un nuevo estimulo no genera respuesta."],
        ["Fatiga", "Agotamiento de la respuesta al estimular repetidamente la misma estructura. Por eso no se percute muchas veces seguidas."],
    ],
    widths=[1500, 3500],
)
d.para([B("Otras (Cediel/Argente): "), "sumacion (varios estimulos subumbrales se suman), irradiacion (un estimulo "
        "intenso activa musculos vecinos) e inervacion reciproca (al contraerse el agonista, se relaja el antagonista)."])

d.h2("1.3 Clasificacion segun el receptor")
d.bullets([
    [B("Exteroceptivos (superficiales): "), "se estimula piel o mucosa con un objeto. Ej.: corneal, maseterino, "
     "cutaneos abdominales, cremasteriano, plantar."],
    [B("Propioceptivos (profundos): "), "receptores en musculos, tendones y articulaciones (husos, Golgi). Mantienen "
     "postura y equilibrio. Aqui estan los osteotendinosos/miotaticos."],
    [B("Visceroceptivos (vegetativos): "), "se originan en visceras (autonomo). Ej.: secrecion gastrica ante el "
     "alimento, reflejo pupilar, miccion, defecacion."],
])

d.h2("1.4 Clasificacion segun el momento de la vida")
d.bullets([
    [B("Primitivos (arcaicos): "), "presentes al nacer (succion, busqueda/rooting, prension palmar, Moro, marcha "
     "automatica); desaparecen al madurar. Su persistencia/reaparicion en el adulto es patologica."],
    [B("Innatos (de defensa): "), "respuestas protectoras; ej.: reflejo de retirada/flexor nociceptivo (apartar la "
     "mano del fuego antes de sentir el dolor)."],
    [B("Normales: "), "los de rutina en el sano (osteotendinosos, cutaneos, pupilar). Su presencia simetrica y "
     "adecuada indica normalidad."],
    [B("De maduracion: "), "aparecen al madurar el SN (sostener la cabeza, sentarse, caminar; reacciones de "
     "enderezamiento y equilibrio)."],
    [B("Adquiridos (condicionados): "), "habilidades aprendidas y automatizadas (montar bici, conducir)."],
    [B("Patologicos: "), "no existen en el adulto sano; su aparicion indica lesion (tipicamente piramidal). "
     "Ej.: Babinski; reaparicion de primitivos."],
])

d.h2("1.5 Tres claves de toda exploracion (semiotecnia general)")
d.steps([
    [B("Conocer la via que estimulas"), " (que nervio/raiz y donde se integra)."],
    [B("Lograr la posicion adecuada"), " del paciente y del segmento (relajado)."],
    [B("Usar bien el martillo: "), "golpe seco, breve y perpendicular, dejando caer el peso con un movimiento libre "
     "de la muneca (no del brazo)."],
])

d.h2("1.6 Reflejos osteotendinosos (profundos / miotaticos)")
d.para(["Se obtienen percutiendo un tendon: se estira bruscamente el musculo, se activan los husos y el musculo se "
        "contrae. Son ", B("monosinapticos"), " y su centro esta en la medula. Permiten localizar el nivel "
        "medular/radicular afectado."])
d.table(
    ["Reflejo", "Nivel / raiz", "Respuesta normal"],
    [
        ["Maseterino", "Protuberancia (V par)", "Cierre de la boca"],
        ["Palpebral", "Protuberancia (V-VII)", "Cierre de parpados"],
        [("Bicipital", {"bold": True}), ("C5 - C6", {"bold": True}), "Flexion del antebrazo"],
        ["Estilorradial (supinador)", "C5 - C6", "Flexion y supinacion"],
        [("Tricipital", {"bold": True}), ("C7 (- C8)", {"bold": True}), "Extension del antebrazo"],
        ["Flexor de los dedos", "C8 - T1", "Flexion de los dedos"],
        ["Mediopubiano", "T12 - L1", "Contraccion abdominal/aductores"],
        [("Rotuliano (patelar)", {"bold": True}), ("L2 - L3 - L4", {"bold": True}), "Extension de la pierna"],
        [("Aquiliano", {"bold": True}), ("S1", {"bold": True}), "Flexion plantar del pie"],
    ],
    widths=[1800, 1500, 1700],
)

d.h2("1.7 Graduacion de la respuesta refleja")
img(d, "graduacion", "Figura 2. Escala de graduacion de los reflejos osteotendinosos, de 0 (ausente) a ++++ "
    "(con clonus).")
d.table(
    ["Grado", "Significado"],
    [
        ["0", "Ausente (arreflexia). No hay respuesta."],
        ["+ (1 cruz)", "Disminuido / hipoactivo (hiporreflexia)."],
        ["++ (2 cruces)", "Normal / normoactivo."],
        ["+++ (3 cruces)", "Exaltado / aumentado (hiperreflexia), sin clonus."],
        ["++++ (4 cruces)", "Muy exaltado, con CLONUS."],
    ],
    widths=[1300, 3700],
)
d.callout("Clonus",
          ["Sucesion de contracciones ritmicas e involuntarias al mantener un musculo en estiramiento brusco. Indica "
           "hiperexcitabilidad por lesion piramidal (neurona motora superior). Tipos: de pie, de rotula, de mano y "
           "mandibular."], color=C_ACCENT)

d.h2("1.8 Reflejos superficiales (cutaneos y mucosos)")
d.para(["Se estimula piel o mucosa con un objeto romo. A diferencia de los profundos, ", B("su AUSENCIA"),
        " (no su exaltacion) suele indicar lesion de la via piramidal."])
d.bullets([
    [B("Corneano: "), "tocar la cornea con algodon -> cierre palpebral (aferente V, eferente VII)."],
    [B("Nauseoso: "), "estimular la pared posterior de la faringe -> nausea (aferente IX, eferente X)."],
    [B("Cutaneos abdominales: "), "rozar de la periferia a la linea media en 4 cuadrantes -> el ombligo se desvia al "
     "lado estimulado. Centros T7-L1."],
    [B("Cremasteriano: "), "rozar cara interna del muslo -> asciende el testiculo ipsilateral (L1-L2). Su ausencia "
     "obliga a descartar torsion testicular."],
    [B("Anal superficial (guino anal): "), "estimulo perianal -> contraccion del esfinter (S2-S4). Util en cola de "
     "caballo/cono medular."],
    [B("Plantar: "), "rozar el borde lateral de la planta del talon hacia los dedos. Normal: flexion de los dedos."],
])

d.h2("1.9 Reflejos patologicos")
d.h3("Signo de Babinski y sucedaneos (via piramidal)")
d.para(["El ", B("signo de Babinski"), " es la ", B("extension dorsal del hallux + apertura en abanico"),
        " de los demas dedos al estimular la planta. Indica lesion piramidal (neurona motora superior). En lactantes "
        "(hasta ~12-18 meses) la extension es fisiologica."])
img(d, "babinski", "Figura 3. Reflejo plantar normal (flexion de los dedos) frente al signo de Babinski "
    "(extension del hallux con apertura en abanico).")
d.para([B("Sucedaneos"), " (buscan la misma extension del hallux estimulando otra zona, utiles si la planta no es "
        "valorable):"])
d.bullets([
    [B("Oppenheim: "), "deslizar los nudillos por la cara anterior de la tibia, de arriba hacia abajo."],
    [B("Schaeffer: "), "comprimir el tendon de Aquiles."],
    [B("Gordon: "), "comprimir las masas de la pantorrilla (gemelos)."],
    [B("Chaddock: "), "estimular el borde lateral del dorso del pie, bajo el maleolo externo."],
])
d.h3("Patologicos del miembro superior y liberacion frontal")
d.bullets([
    [B("Hoffmann / Trommer: "), "chasquear la falange distal del dedo medio (Hoffmann) o percutir su pulpejo "
     "(Trommer) -> flexion del pulgar y dedos. Indica lesion piramidal cervical."],
    [B("Palmomentoniano, prension forzada (grasping), succion, hociqueo (snout): "),
     "reaparicion de primitivos -> lesion frontal/prefrontal."],
])

d.h2("1.10 Localizar la lesion: neurona motora superior vs. inferior")
d.table(
    ["Tipo de lesion", "Patron de reflejos", "Otros signos"],
    [
        [("NMS (piramidal / central)", {"bold": True}),
         ("HIPERreflexia, clonus, abolicion de cutaneos", {"color": C_RED}),
         "Babinski presente, espasticidad, debilidad"],
        [("NMI (nervio periferico / raiz)", {"bold": True}),
         ("HIPOrreflexia o ARREFLEXIA del territorio afectado", {"color": C_RED}),
         "Hipotonia, atrofia, fasciculaciones"],
    ],
    widths=[1700, 1900, 1400],
)
d.callout("Regla de oro para localizar",
          [B("Lesion piramidal = hiperreflexia + Babinski + clonus + espasticidad.   "),
           B("Lesion de nervio periferico = hiporreflexia/arreflexia limitada al territorio afectado + atrofia + "
             "fasciculaciones."),
           "  Compara siempre los reflejos por encima y por debajo del nivel sospechado."],
          color=C_ACCENT)

d.pagebreak()

# =====================================================================
# PARTE 2 - SIGNOS RADICULARES
# =====================================================================
d.h1("PARTE 2 - SIGNOS RADICULARES")
d.para(["Un ", B("signo radicular"), " indica que una raiz nerviosa esta comprimida o irritada. Se manifiesta por: "
        "alteracion sensitiva en el ", B("dermatoma"), ", deficit motor en el ", B("miotoma"),
        " y alteracion del ", B("reflejo"), " cuyo arco depende de esa raiz."])
d.bullets([
    [B("Generales: "), "indican que hay compromiso (cervical o lumbar) pero no precisan la raiz."],
    [B("Focales: "), "identifican la raiz concreta combinando sensibilidad + fuerza + reflejos."],
])
d.para([B("Pista del interrogatorio: "), "dolor cervical irradiado al brazo = cervicobraquialgia (cervical); lumbago "
        "irradiado a la pierna = lumbociatalgia (lumbar)."])

d.h2("2.1 Signos radiculares CERVICALES")
d.h3("Generales")
d.bullets([
    [B("Spurling (compresion): "), "extender/inclinar la cabeza al lado sintomatico + compresion axial hacia abajo. "
     "Positivo si reproduce el dolor irradiado al brazo."],
    [B("Traccion/distraccion: "), "elongar el cuello hacia arriba; si ALIVIA, apoya compresion radicular."],
    [B("Seze y Godlewski: "), "reproducen dolor en el brazo (compresion cervical), sin precisar la raiz."],
])
d.h3("Focales (raiz por raiz)")
d.table(
    ["Raiz", "Sensitivo (dermatoma)", "Motor (miotoma)", "Reflejo"],
    [
        ["C5", "Cara lateral del hombro/brazo", "Deltoides, biceps (abduccion)", "Bicipital"],
        ["C6", "Antebrazo lateral, pulgar e indice", "Biceps, extensores de muneca", "Bicipital y estilorradial"],
        ["C7", "Dedo medio, cara posterior antebrazo", "Triceps, flexores de muneca", "Tricipital"],
        ["C8", "Borde cubital, anular y menique", "Flexores de dedos, mano", "Flexor de los dedos"],
    ],
    widths=[600, 1900, 1500, 1000],
)
d.para([I("Ejemplo: dolor/parestesias en pulgar e indice + debilidad para flexionar el codo + bicipital disminuido "
          "-> raiz C6.")])

d.h2("2.2 Signos radiculares LUMBARES")
d.h3("Generales")
img(d, "lasegue", "Figura 4. Maniobra de Lasegue: se eleva la pierna extendida; es positiva si entre 30 y 70 grados "
    "aparece dolor o parestesias en trayecto ciatico.")
d.bullets([
    [B("Lasegue: "), "en supino, elevar el miembro extendido (rodilla recta). Positivo si entre ~30 y 70 grados "
     "aparece dolor/parestesias ciaticas. Explora L4-L5-S1. Dolor solo > 70 grados suele ser muscular/articular."],
    [B("Bragard (sensibilizado): "), "al ceder el dolor, bajar un poco la pierna y hacer dorsiflexion forzada del "
     "pie; si reaparece, confirma origen radicular."],
    [B("Lasegue invertido / femoral: "), "en prono, extender la cadera y flexionar la rodilla; dolor en cara "
     "anterior del muslo orienta a L2-L4."],
    [B("Patrick (FABERE): "), "tobillo sobre la rodilla contraria (figura de '4'); dolor orienta a sacroiliaca/cadera."],
    [B("Naffziger: "), "comprimir las yugulares unos segundos; si aumenta el dolor, sugiere lesion ocupante en el canal."],
])
d.h3("Focales (raiz por raiz)")
d.table(
    ["Raiz", "Sensitivo (dermatoma)", "Motor (miotoma)", "Reflejo"],
    [
        ["L1-L2", "Inguinal y cara anterosuperior del muslo", "Flexores de cadera (psoas)", "Cremasteriano/mediopubiano"],
        ["L3", "Cara anterior del muslo y rodilla", "Cuadriceps (extension rodilla)", "Rotuliano (parcial)"],
        ["L4", "Cara medial de la pierna y maleolo interno", "Cuadriceps, tibial anterior", "Rotuliano (patelar)"],
        ["L5", "Cara lateral pierna y dorso del pie", "Extensor del hallux, dorsiflexion", "Ninguno constante"],
        ["S1", "Cara posterior pierna, talon, borde lateral", "Gemelos (flexion plantar)", "Aquiliano"],
    ],
    widths=[500, 1900, 1500, 1100],
)
d.callout("Claves practicas",
          ["Dificultad para caminar en TALONES -> L5.   Dificultad para caminar en PUNTAS -> S1.   "
           "Rotuliano abolido -> L3-L4.   Aquiliano abolido -> S1."], color=C_ACCENT)

d.h2("2.3 La marcha como tamizaje")
d.bullets([
    [B("Estepaje (pie caido): "), "lesion de L5 / ciatico popliteo externo."],
    [B("Espastica: "), "lesion piramidal."],
    [B("Ataxica: "), "compromiso cerebeloso o de la sensibilidad profunda."],
])
d.para(["Por eso se pide caminar normal, de puntas (S1) y de talones (L5)."])

d.pagebreak()

# =====================================================================
# PARTE 3 - SEMIOTECNIA PASO A PASO
# =====================================================================
d.h1("PARTE 3 - SEMIOTECNIA PASO A PASO (MANUAL)")

d.h2("3.1 Principios y preparacion")
d.bullets([
    ["Presentate, explica y obten colaboracion; lava tus manos antes y despues."],
    ["Ambiente tranquilo y comodo; el paciente RELAJADO (la tension voluntaria abole los reflejos)."],
    ["Exposicion adecuada del segmento y respeto por el pudor."],
    ["Compara siempre ambos lados (simetria)."],
    [B("Tecnica del martillo: "), "sujetalo del extremo del mango, deja caer la cabeza con el peso de la muneca "
     "(movimiento pendular), golpe seco, breve y unico."],
    [B("Refuerzo (facilitacion): "), "si un reflejo no aparece, antes de informarlo ausente usa la maniobra de "
     "Jendrassik (entrelazar los dedos y traccionar, para miembros inferiores) o apretar dientes/puno contralateral "
     "(para miembros superiores)."],
])

d.h2("3.2 Reflejos osteotendinosos, paso a paso")

d.h3("Bicipital (C5-C6)")
img(d, "bicipital", "Figura 5. Reflejo bicipital.")
d.steps([
    ["Sienta al paciente; antebrazo en semiflexion (90 grados) y semipronacion, relajado sobre sus muslos o tu antebrazo."],
    ["Localiza el tendon del biceps en el pliegue del codo y apoya alli tu pulgar."],
    ["Percute con el martillo sobre tu pulgar (no sobre la piel)."],
    ["Observa la flexion del antebrazo. Gradua y compara."],
])

d.h3("Tricipital (C7)")
img(d, "tricipital", "Figura 6. Reflejo tricipital.")
d.steps([
    ["Sosten el brazo con tu mano no dominante, dejando el antebrazo colgando en angulo recto y relajado."],
    ["Localiza el tendon del triceps justo por encima del olecranon."],
    ["Percute directamente sobre el tendon."],
    ["Observa la extension del antebrazo."],
])

d.h3("Estilorradial / supinador (C5-C6)")
img(d, "estilorradial", "Figura 7. Reflejo estilorradial.")
d.steps([
    ["Antebrazo en semipronacion, apoyado y relajado."],
    ["Percute sobre la apofisis estiloides del radio (borde externo distal)."],
    ["Observa la flexion y supinacion del antebrazo."],
])

d.h3("Flexor de los dedos (C8-T1)")
d.steps([
    ["Mano en supinacion, dedos ligeramente flexionados y relajados."],
    ["Coloca tus dedos cruzados sobre los pulpejos del paciente y percute sobre ellos."],
    ["Observa la flexion de los dedos."],
])

d.h3("Rotuliano / patelar (L2-L4)")
img(d, "rotuliano", "Figura 8. Reflejo rotuliano.")
d.steps([
    ["Paciente sentado con las piernas colgando relajadas (o, en cama, pasa tu antebrazo bajo las rodillas)."],
    ["Localiza el tendon rotuliano (entre rotula y tibia)."],
    ["Percute directamente; si no aparece, usa Jendrassik."],
    ["Observa la extension de la pierna."],
])

d.h3("Aquiliano (S1)")
img(d, "aquiliano", "Figura 9. Reflejo aquiliano.")
d.steps([
    ["Paciente acostado; cruza el tobillo sobre la pierna contraria."],
    ["Lleva el pie a leve dorsiflexion para tensar el tendon de Aquiles."],
    ["Percute el tendon de Aquiles."],
    ["Observa la flexion plantar del pie."],
])

d.h3("Maseterino (protuberancia)")
d.steps([
    ["Pide mantener la boca entreabierta y relajada."],
    ["Apoya tu dedo indice horizontalmente sobre el menton y percute sobre tu dedo."],
    ["Observa el cierre de la boca. Su exaltacion sugiere lesion suprabulbar."],
])

d.h2("3.3 Reflejos superficiales, paso a paso")
d.h3("Cutaneos abdominales")
d.steps([
    ["Paciente en supino, abdomen relajado y expuesto."],
    ["Con un objeto romo, roza de la periferia a la linea media en los 4 cuadrantes."],
    ["Observa la contraccion y la desviacion del ombligo hacia el lado estimulado."],
])
d.h3("Plantar y busqueda de Babinski")
d.steps([
    ["Sujeta el tobillo; roza el borde lateral de la planta del talon hacia los dedos y luego hacia el hallux."],
    [B("Normal: "), "flexion de los dedos. ", BR("Babinski (patologico): "), "extension del hallux con abanico."],
    ["Si la planta no es valorable, usa sucedaneos (Oppenheim, Chaddock, Gordon, Schaeffer)."],
])
d.h3("Cremasteriano / Corneano / Nauseoso")
d.bullets([
    [B("Cremasteriano: "), "rozar cara interna del muslo -> asciende el testiculo ipsilateral."],
    [B("Corneano: "), "tocar la cornea con algodon por el lado externo -> parpadeo bilateral."],
    [B("Nauseoso: "), "estimular la pared posterior de la faringe con bajalenguas -> contraccion y nausea."],
])

d.h2("3.4 Busqueda de CLONUS")
d.bullets([
    [B("De pie: "), "con la rodilla en leve flexion, dorsiflexion brusca y sostenida del pie -> sacudidas ritmicas."],
    [B("De rotula: "), "empujar la rotula bruscamente hacia abajo y mantener -> temblor repetido."],
    [B("De mano: "), "dorsiflexion brusca y sostenida de la muneca."],
])

d.h2("3.5 Signos radiculares, paso a paso")
d.h3("Cervicales")
d.steps([
    [B("Spurling: "), "extiende e inclina la cabeza al lado doloroso y aplica presion axial suave. Positivo si "
     "reproduce el dolor irradiado al brazo."],
    [B("Traccion/distraccion: "), "toma la cabeza (occipucio y menton) y tracciona hacia arriba. Positivo si alivia."],
])
d.h3("Lumbares")
d.steps([
    [B("Lasegue: "), "en supino, eleva el miembro extendido. Positivo si entre ~30 y 70 grados aparece dolor ciatico."],
    [B("Bragard: "), "baja un poco la pierna hasta que ceda y haz dorsiflexion forzada del pie; positivo si reaparece."],
    [B("Lasegue invertido/femoral: "), "en prono, extiende la cadera y flexiona la rodilla (dolor anterior del muslo, L2-L4)."],
    [B("Patrick (FABERE): "), "figura de '4' y presiona la rodilla hacia la camilla (orienta a sacroiliaca/cadera)."],
    [B("Naffziger: "), "comprime ambas yugulares unos segundos; positivo si aumenta el dolor radicular."],
])
d.callout("Exploracion complementaria obligada en todo signo radicular",
          ["1) Sensibilidad por dermatomas (tacto, dolor, temperatura).   2) Fuerza del miotoma (escala 0-5).   "
           "3) Reflejos del nivel.   4) Marcha: normal, de puntas (S1) y de talones (L5)."], color=C_ACCENT)

d.pagebreak()

# =====================================================================
# CHECKLIST + RESUMEN + GLOSARIO
# =====================================================================
d.h1("CHECKLIST Y RESUMEN RAPIDO")
d.para([B("Para llevar en la mano en la ronda:")])
d.bullets([
    [B("Arco reflejo: "), "receptor -> aferente -> centro integrador -> eferente -> efector."],
    [B("Graduacion: "), "0 ausente | + disminuido | ++ normal | +++ exaltado | ++++ con clonus."],
    [B("Niveles clave: "), "bicipital C5-C6 | estilorradial C5-C6 | tricipital C7 | flexor dedos C8-T1 | "
     "rotuliano L2-L4 | aquiliano S1."],
    [B("NMS (piramidal): "), "hiperreflexia + Babinski + clonus + espasticidad."],
    [B("NMI (periferica): "), "hiporreflexia/arreflexia + atrofia + fasciculaciones + hipotonia."],
    [B("Lasegue: "), "positivo 30-70 grados = compromiso L4-L5-S1 (ciatico)."],
    [B("Marcha: "), "en talones = L5 | en puntas = S1."],
    [B("Orden ROT: "), "maseterino -> bicipital -> tricipital -> estilorradial -> flexor dedos -> rotuliano -> aquiliano."],
], color_marker=C_PRIMARY)

d.h2("Glosario")
d.table(
    ["Termino", "Significado"],
    [
        ["Aferente", "Via sensitiva que lleva el impulso HACIA el centro nervioso."],
        ["Eferente", "Via motora que lleva la orden DESDE el centro al efector."],
        ["Miotoma", "Conjunto de musculos inervados por una misma raiz."],
        ["Dermatoma", "Area de piel inervada por una misma raiz sensitiva."],
        ["Clonus", "Contracciones ritmicas repetidas por hiperexcitabilidad piramidal."],
        ["Arreflexia / hiporreflexia", "Ausencia / disminucion de la respuesta refleja."],
        ["Hiperreflexia", "Respuesta refleja exaltada."],
        ["Sincinesia", "Movimiento involuntario que acompana a uno voluntario."],
        ["Sucedaneos de Babinski", "Oppenheim, Chaddock, Gordon, Schaeffer (buscan extension del hallux)."],
    ],
    widths=[1700, 3300],
)

d.spacer(160)
d.para([(("Material de estudio/consulta. Valida siempre la tecnica con tu docente o tutor clinico antes de aplicarla "
          "en el paciente. Fuentes: apuntes del estudiante (Cediel; Argente & Alvarez) complementados con DeJong, "
          "Bickerstaff y Bates. Diagramas esquematicos originales generados para esta guia."),
         {"italic": True, "color": C_GREY, "size": 9})], after=40)

d.save("Reflejos_y_Signos_Radiculares.docx")
print("OK: documento de reflejos generado")
