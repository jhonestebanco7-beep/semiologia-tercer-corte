# -*- coding: utf-8 -*-
from docx_builder import Doc, C_PRIMARY, C_ACCENT, C_GREEN, C_RED, C_GREY

d = Doc()
B = lambda t: (t, {"bold": True})
I = lambda t: (t, {"italic": True})
RED = lambda t: (t, {"bold": True, "color": C_RED})

# ===================== PORTADA =====================
d.title("HISTORIA CLINICA INTEGRADA",
        "Practica de semiologia  -  examen neurologico")
d.two_col_fields([
    ("Estudiante:", 40), ("Fecha:", 22),
    ("Docente:", 40), ("Servicio:", 22),
])
d.callout("Nota sobre este documento",
          [("Historia integrada de "), B("dos pacientes"),
           (". La primera parte corresponde a "), B("Maria Gerardina (Paciente 1)"),
           ("; el examen se interrumpio porque la llevaron a un electrocardiograma y se continuo con "),
           B("Don Jose (Paciente 2)"),
           (". Solo contiene informacion obtenida en los audios de la practica; lo no mencionado se marca como "),
           B("\u201cNo referido\u201d"), (" o "), B("\u201cNo evaluado\u201d"), (".")],
          color=C_ACCENT)

# =====================================================================
# 1. IDENTIFICACION
# =====================================================================
d.h1("1. Datos de identificacion")
d.h3("Paciente 1 - Maria Gerardina")
d.bullets([
    [B("Edad: "), "84 anos."],
    [B("Origen: "), "nacida en un lugar no especificado; vive en una zona que describe como donde \u201cesta saliendo la ropa\u201d."],
    [B("Fecha de ingreso: "), "reciente; el 11 de junio por la tarde o el 12 de junio por la manana (la paciente y el acompanante dudan de la fecha exacta)."],
    [B("Apellidos y documento: "), "no referidos."],
])
d.h3("Paciente 2 - Don Jose")
d.bullets([
    [B("Escolaridad: "), "no pudo ir a la escuela ni \u201cpagar primero\u201d; refiere que no sabe leer."],
    [B("Otros datos: "), "no referidos / no consignados."],
])

# =====================================================================
# 2. MOTIVO DE CONSULTA
# =====================================================================
d.h1("2. Motivo de consulta")
d.bullets([
    [B("Maria Gerardina: "), ("\u201cMe cai... me dio una borrachera\u201d.", {"italic": True})],
    [B("Don Jose: "), "no referido / no consignado en el fragmento del examen."],
])

# =====================================================================
# 3. ENFERMEDAD ACTUAL (breve)
# =====================================================================
d.h1("3. Enfermedad actual")
d.para([B("Maria Gerardina (84 anos): "),
        "mientras caminaba en terreno plano presento un episodio subito de \u201cborrachera\u201d (mareo/desorientacion). "
        "Se enredo con sus propios pies (\u201cse le enredaron los piecitos\u201d) y sufrio una caida desde su propia "
        "altura, golpeandose contra el pavimento, con un hematoma grande en la cabeza. Fue llevada para tomografia; "
        "al no haber disponibilidad inmediata, queda en espera de valoracion por internista."])
d.para([B("Don Jose: "), "no referido / no consignado."])

# =====================================================================
# 4. ANTECEDENTES PERSONALES
# =====================================================================
d.h1("4. Antecedentes personales")
d.h3("Maria Gerardina")
d.bullets([
    [B("Patologicos - Aneurisma: "), "diagnosticado previamente; refiere que los medicos le dicen que \u201cno le esta tocando el cerebro para nada\u201d."],
    [B("Patologicos - Tumor en la cabeza: "), "le causa cefalea recurrente; refiere que no es operable por su edad avanzada (\u201cpor vieja ya\u201d)."],
    [B("Patologicos - Mareos: "), "episodios de \u201cborracheras\u201d desde hace mucho tiempo."],
    [B("Quirurgicos / traumatismos: "), "trauma craneoencefalico reciente secundario a la caida descrita."],
    [B("Genitourinarios, toxico-alergicos y transfusiones: "), "no referidos."],
])

# Transicion de paciente
d.spacer(40)
d.callout("Cambio de paciente",
          [RED("A partir de aqui el examen continua con el Paciente 2 (DON JOSE), "),
           "porque a Maria Gerardina la llevaron a un electrocardiograma."],
          color=C_RED, fill="FBEAEA")

# =====================================================================
# 5. REVISION POR SISTEMAS
# =====================================================================
d.h1("5. Revision por sistemas")
d.para([I("Solo se consigna lo positivo o pertinente referido durante la practica.")])
d.bullets([
    [B("Cabeza y cara: "), "cefalea frecuente (referida por Maria Gerardina antes de la interrupcion)."],
    [B("Ojos: "), "refiere no saber leer, aunque una \u201csenora le enseno un poquito\u201d."],
    [B("Neurologico: "), "episodios de sincope/mareo (\u201cborracheras\u201d) reportados por Maria Gerardina."],
    [B("Resto de sistemas "), ("(piel, sangre, cuello, respiratorio, gastrointestinal, urinario, genital, cambios "
     "de peso): no referidos o evaluados como negativos durante la practica.")],
])

# =====================================================================
# 6. EXAMEN MENTAL
# =====================================================================
d.h1("6. Examen mental  (Don Jose)")
d.bullets([
    [B("Conciencia: "), "alerta y vigilante durante todo el examen."],
    [B("Orientacion: "), "responde coherentemente a las preguntas de los examinadores."],
    [B("Atencion: "), "sigue instrucciones complejas para las pruebas de coordinacion y sensibilidad sin distraerse."],
    [B("Memoria: "), "no evaluada formalmente con test especificos."],
    [B("Lenguaje: "), "fluido y articulado; identifica correctamente sabores y objetos de forma verbal."],
    [B("Afecto: "), "colaborador, bromista y de buen humor; los examinadores comentan que \u201cva ganando el examen\u201d."],
])

# =====================================================================
# 7. PARES CRANEALES
# =====================================================================
d.h1("7. Pares craneales  (Don Jose)")
d.table(
    ["Par", "Hallazgo"],
    [
        [("I Olfatorio", {"bold": True}),
         "Percibe y reconoce el olor a cafe en ambas fosas. Permeabilidad nasal conservada."],
        [("II Optico", {"bold": True}),
         "Agudeza visual limitada por analfabetismo; no logra leer textos. Campos y fondo de ojo: no consignados."],
        [("III-IV-VI Oculomotores", {"bold": True}),
         "No evaluados / no consignados (movimientos oculares ni pupilas)."],
        [("V Trigemino", {"bold": True}),
         "Sensitivo: identifica tacto (algodon), dolor (puntiagudo) y temperatura en las 3 ramas, simetrico. "
         "Motor: fuerza de maseteros conservada al apretar los dientes."],
        [("VII Facial", {"bold": True}),
         "Motor: simetria facial al mostrar los dientes con fuerza. Gusto (2/3 ant.): identifica salado, amargo "
         "y cafe (describe el amargo como \u201craradita\u201d)."],
        [("VIII Vestibulococlear", {"bold": True}),
         "No se realiza susurro ni diapason. Funcion vestibular evaluada indirectamente con Romberg (ver cerebeloso)."],
        [("IX-X Glosofaringeo-Vago", {"bold": True}),
         "Abre la boca y saca la lengua para el gusto; sin desviacion de uvula ni alteraciones de la voz."],
        [("XI Espinal", {"bold": True}),
         "No evaluado (fuerza de trapecio / ECM)."],
        [("XII Hipogloso", {"bold": True}),
         "Protrusion simetrica, sin atrofia ni fasciculaciones en reposo. Fuerza contra la mejilla satisfactoria."],
    ],
    widths=[1300, 3700],
)

# =====================================================================
# 8. SISTEMA SENSITIVO
# =====================================================================
d.h1("8. Sistema sensitivo  (Don Jose)")
d.h3("Superficial")
d.bullets([
    [B("Tacto: "), "reporta sentir \u201ccosquillitas\u201d ante el roce del algodon en rostro, brazos y manos."],
    [B("Dolor: "), "diferencia claramente \u201ctocar\u201d (romo) de \u201cpicar\u201d (puntiagudo)."],
    [B("Temperatura: "), "identifica correctamente estimulos frios y calientes."],
])
d.h3("Profunda")
d.bullets([[B("Batiestesia / palestesia: "), "no evaluadas en este audio."]])
d.h3("Cortical")
d.bullets([
    [B("Estereognosia: "), "con ojos cerrados, identifica por tacto una \u201ctapita\u201d y una \u201cmonedita\u201d."],
    [B("Grafestesia: "), "identifica correctamente un numero dibujado en la palma de su mano."],
    [B("Discriminacion de dos puntos: "), "identifica correctamente uno o dos estimulos simultaneos."],
])

# =====================================================================
# 9. SISTEMA MOTOR
# =====================================================================
d.h1("9. Sistema motor  (Don Jose)")
d.bullets([
    [B("Inspeccion y trofismo: "), "no consignado."],
    [B("Tono: "), "evaluado durante la toma de reflejos; requiere pedirle relajacion repetidamente, pero se logra "
     "un tono adecuado para la percusion."],
    [B("Fuerza - miembros superiores: "), "vence resistencia al elevar los brazos, de forma simetrica."],
    [B("Fuerza - miembros inferiores: "), "no evaluada de forma aislada, pero funcional para la marcha."],
    [B("Marcha: "), "normal, en talones y en puntas sin dificultad. Tambien marcha hacia atras y siguiendo el borde "
     "de una hoja de papel (en circulo)."],
])

# =====================================================================
# 10. SISTEMA CEREBELOSO
# =====================================================================
d.h1("10. Sistema cerebeloso / coordinacion  (Don Jose)")
d.h3("Coordinacion equilibratoria")
d.bullets([
    [B("Romberg: "), "negativo. Estable con pies juntos, brazos a los lados y ojos cerrados durante 40 segundos cronometrados."],
    [B("Marcha en tandem: "), "realiza la marcha punta-talon de forma exitosa."],
])
d.h3("Coordinacion no equilibratoria")
d.bullets([
    [B("Indice-nariz: "), "correcta con ojos abiertos y cerrados, manteniendo la metria."],
    [B("Diadococinesia: "), "movimientos rapidos y alternantes de los dedos (oposicion) fluidos, incluso al aumentar la velocidad."],
    [B("Rebote (Holmes): "), "no evaluado."],
])
d.bullets([[B("Lenguaje: "), "sin disartria evidente durante la entrevista."]])

# =====================================================================
# 11. REFLEJOS
# =====================================================================
d.h1("11. Reflejos  (Don Jose)")
d.table(
    ["Reflejo", "Derecho (D)", "Izquierdo (I)", "Notas"],
    [
        [("Bicipital", {"bold": True}), ("++", {"bold": True}), ("++", {"bold": True}),
         "Movimiento visible tras pedirle relajar el brazo."],
        [("Tricipital", {"bold": True}), "NE", "NE", "No evaluado."],
        [("Rotuliano", {"bold": True}), ("++", {"bold": True}), ("++", {"bold": True}),
         "Presente (\u201csirve\u201d); obtenido cruzando la pierna."],
        [("Aquiliano", {"bold": True}), "NE", "NE", "No evaluado."],
    ],
    widths=[1200, 1000, 1000, 1800],
)
d.para([I("Graduacion estimada como normal \u201c++\u201d segun el comentario \u201cese si sirve\u201d de los examinadores. "
          "NE = no evaluado.")])
d.bullets([
    [B("Superficiales: "), "no evaluados."],
    [B("Patologicos: "), "no se reporta signo de Babinski ni clonus."],
])

# =====================================================================
# 12. SIGNOS RADICULARES
# =====================================================================
d.h1("12. Signos radiculares  (Don Jose)")
d.bullets([
    [B("Cervicales (Spurling / traccion): "), "no evaluados."],
    [B("Lumbares (Lasegue / Bragard / Patrick): "), "no evaluados."],
])

# =====================================================================
# DATOS FALTANTES
# =====================================================================
d.h1("Datos faltantes o dudosos en el audio")
d.bullets([
    [B("Identificacion: "), "faltan los apellidos de ambos pacientes y el numero de documento."],
    [B("Farmacologicos: "), "Maria Gerardina menciona que el neurologo le manda \u201calgunos farmacos\u201d, sin nombre ni dosis."],
    [B("Pares craneales: "), "falto NC II (campos visuales), NC III-IV-VI (pupilas y movimientos), NC VIII "
     "(audicion/Weber/Rinne) y NC XI (espinal)."],
    [B("Motor: "), "no se midieron perimetros musculares, pese a que el docente lo menciono como necesario si hay asimetria."],
    [B("Reflejos: "), "faltaron el tricipital, aquiliano y supinador."],
])

d.spacer(120)
d.para([(("Documento elaborado a partir de la transcripcion de los audios de la practica; no contiene informacion "
          "anadida. Material academico; validar con el docente."),
         {"italic": True, "color": C_GREY, "size": 9})], after=40)

d.save("Historia_Clinica_Integrada.docx")
print("OK: historia clinica integrada generada")
