# -*- coding: utf-8 -*-
from docx_builder import Doc, C_PRIMARY, C_ACCENT, C_GREEN, C_RED, C_GREY

d = Doc()

B = lambda t: (t, {"bold": True})
I = lambda t: (t, {"italic": True})

# ===================== PORTADA =====================
d.title("PLANTILLA DE HISTORIA CLINICA",
        "Anamnesis y examen neurologico  -  para llenar a mano en la ronda")

# Encabezado academico
d.two_col_fields([
    ("Estudiante:", 40), ("Fecha:", 22),
    ("Docente:", 40), ("Rotacion / servicio:", 22),
])

d.callout("Como usar esta plantilla",
          [("Imprime y llena "), B("solo lo pertinente"),
           (": lo que el paciente refiera, lo que observes y lo que halles al examinar. "
            "Las "), B("cajitas azules"),
           (" traen una instruccion breve de como hacer la maniobra y lineas para anotar el hallazgo. "
            "Anota siempre comparando "), B("lado derecho vs. izquierdo"), (".")],
          color=C_ACCENT)

# =====================================================================
# 1. DATOS DE IDENTIFICACION
# =====================================================================
d.h1("1. Datos de identificacion")
d.two_col_fields([
    ("Nombre:", 40), ("Edad:", 12),
    ("Sexo:", 12), ("Estado civil:", 22),
    ("Religion:", 24), ("Escolaridad:", 24),
    ("Documento:", 24), ("N. de cama:", 16),
    ("Ocupacion / profesion:", 26), ("Origen:", 26),
    ("Procedencia y direccion:", 30), ("Fecha de ingreso:", 18),
    ("Fecha de examen:", 18), ("Hospital:", 30),
    ("Informante:", 24), ("Confiabilidad:", 22),
])

# =====================================================================
# 2. MOTIVO DE CONSULTA
# =====================================================================
d.h1("2. Motivo de consulta")
d.field("Motivo:", "Frase corta en palabras del paciente + tiempo de evolucion.", lines=2)

# =====================================================================
# 3. ENFERMEDAD ACTUAL
# =====================================================================
d.h1("3. Enfermedad actual")
d.field("Relato cronologico:",
        "Inicio y forma de aparicion. Para el sintoma usa ALICIA: Aparicion, Localizacion, Intensidad "
        "(escala 0-10), Caracter, Irradiacion, Atenuantes/Agravantes y sintomas Asociados. Evolucion hasta hoy.",
        lines=9)

# =====================================================================
# 4. ANTECEDENTES PERSONALES
# =====================================================================
d.h1("4. Antecedentes personales")
d.field("Patologicos:", "Enfermedad, ano de diagnostico, tratamiento y complicaciones.", lines=3)
d.field("Quirurgicos y traumatismos:", "Cirugia/trauma, fecha y complicaciones.", lines=2)
d.field("Genitourinarios:", "Inicio vida sexual, n. de parejas, uso de preservativo, ETS, examen de prostata.", lines=2)
d.field("Toxico-alergicos:", "Exposicion a toxicos y alergias a medicamentos u otras sustancias.", lines=2)
d.field("Transfusiones:", "Antecedente de transfusiones y reacciones.", lines=1)

# =====================================================================
# 5. REVISION POR SISTEMAS
# =====================================================================
d.h1("5. Revision por sistemas")
d.para([I("Anote solo lo positivo o pertinente que el paciente refiera en cada sistema.")])
for sistema, hint in [
    ("Piel y anexos:", "lesiones, prurito, cambios de color, unas, vello, sudoracion."),
    ("Sangre y linfaticos:", "palidez, hemorragias, hematomas, adenomegalias."),
    ("Cabeza y cara:", "cefalea, dolor facial, trauma, asimetria."),
    ("Ojos:", "vision, dolor, secrecion, diplopia, escotomas, lentes."),
    ("Oidos:", "audicion, tinnitus, vertigo, otalgia, secrecion."),
    ("Nariz:", "epistaxis, obstruccion, olfacion, secrecion."),
    ("Boca:", "lesiones, gusto, odinofagia, dientes, higiene."),
    ("Cuello:", "dolor/limitacion, voz, masas, disfagia."),
    ("Respiratorio y cardiovascular:", "tos, disnea, dolor toracico, palpitaciones, claudicacion, varices."),
    ("Gastrointestinal:", "apetito, nauseas, vomito, dolor, habito intestinal, sangrado."),
    ("Urinario:", "aspecto y frecuencia, disuria, nicturia, chorro, incontinencia."),
    ("Genital:", "funcion, dolor, masas, ETS."),
    ("Neurologico:", "estado mental, paresia, equilibrio, coordinacion, sensibilidad."),
    ("Cambios de peso:", "ganancia/perdida, tiempo y posible causa."),
]:
    d.field(sistema, hint, lines=1)

# =====================================================================
# 6. HISTORIA SOCIAL
# =====================================================================
d.h1("6. Historia social y habitos")
for label, hint in [
    ("Alimentacion:", "n. de comidas, tipo de dieta, fibra/grasas, intolerancias."),
    ("Actividad fisica:", "tipo, frecuencia, cambios recientes, ayudas para caminar."),
    ("Tabaquismo:", "consumo actual/previo, exposicion pasiva."),
    ("Alcohol:", "consumo y frecuencia."),
    ("Farmacodependencia / medicamentos:", "medicamentos de uso diario y dosis; otras sustancias."),
    ("Ocupacion:", "actual/previa y exposiciones de riesgo."),
    ("Vivienda:", "servicios publicos, agua, alcantarillado, hacinamiento."),
]:
    d.field(label, hint, lines=1)

# =====================================================================
# 7. HISTORIA FAMILIAR
# =====================================================================
d.h1("7. Historia familiar")
d.field("Nucleo familiar:", "con quien vive, apoyo emocional y economico.", lines=1)
d.field("Enfermedades de tendencia familiar:", "DM, HTA, cancer, cardiovascular, mentales, etc. (parentesco).", lines=2)
d.field("Infectocontagiosas:", "tosedores cronicos o contactos recientes.", lines=1)

d.pagebreak()

# =====================================================================
# 8. EXAMEN FISICO GENERAL
# =====================================================================
d.h1("8. Examen fisico general")
d.h3("Signos vitales")
d.para([I("Registra con tecnica correcta e indica el sitio de medicion cuando aplique.")])
d.two_col_fields([
    ("TA (mmHg):", 16), ("FC (lpm):", 16),
    ("Pulso (x'):", 18), ("FR (rpm):", 16),
    ("Temperatura (C):", 14), ("SatO2 (%):", 14),
])
d.fill_box("Apariencia general",
           "Edad aparente, biotipo/constitucion, estado nutricional, hidratacion, coloracion de piel, facies, "
           "actitud y postura, estado de conciencia y orientacion (tiempo/espacio/persona), olores, marcha.",
           lines=3)
d.h3("Antropometria")
d.two_col_fields([
    ("Peso (kg):", 14), ("Talla (m):", 14),
    ("IMC (kg/m2):", 16), ("Perimetro abdominal:", 14),
])

# =====================================================================
# 9. EXAMEN MENTAL
# =====================================================================
d.h1("9. Sistema nervioso - Examen mental")
d.fill_box("Examen mental",
           "Estado de conciencia, orientacion en tiempo/espacio/persona, atencion, memoria (inmediata, reciente, "
           "remota), lenguaje, afecto. Busca afasia, agnosia y apraxia.",
           lines=2)

# =====================================================================
# 10. PARES CRANEALES
# =====================================================================
d.h1("10. Pares craneales")
d.para([I("Una cajita por par. Lee la instruccion, realiza la maniobra y anota el hallazgo (compara lados).")])

d.fill_box("NC I - Olfatorio",
           "Verifica permeabilidad nasal; con ojos cerrados, presenta un olor NO irritante (cafe, vainilla) en cada "
           "fosa por separado. Pregunta si lo percibe y si lo identifica.", lines=2)
d.fill_box("NC II - Optico",
           "Agudeza visual (Snellen / contar dedos), campos por confrontacion en 4 cuadrantes, y fondo de ojo si hay "
           "oftalmoscopio. Anota DPAR (Marcus Gunn) si lo buscas.", lines=3)
d.fill_box("NC III - IV - VI - Oculomotores",
           "Hendidura palpebral (ptosis), posicion del globo (Hirschberg), pupilas: tamano/isocoria/forma, fotomotor "
           "directo y consensual, acomodacion; movimientos oculares en las 8 direcciones (H) y cover test.", lines=3)
d.fill_box("NC V - Trigemino",
           "Sensibilidad (tacto, dolor, temperatura) en V1-V2-V3 comparando lados; fuerza de maseteros y temporales; "
           "reflejos maseterino y corneal; puntos de Valleix.", lines=3)
d.fill_box("NC VII - Facial",
           "Simetria en reposo; pide arrugar la frente, cerrar los ojos con fuerza, sonreir/mostrar dientes, inflar "
           "cachetes; gusto 2/3 anteriores. Distingue central (solo cara inferior) vs. periferica (toda la hemicara).",
           lines=3)
d.fill_box("NC VIII - Vestibulococlear",
           "Audicion: voz susurrada a 60 cm; Weber, Rinne y Schwabach con diapason. Vestibular: nistagmo y "
           "(si hay vertigo) Dix-Hallpike.", lines=3)
d.fill_box("NC IX - X - Glosofaringeo y Vago",
           "Pide decir 'AAAH' y observa uvula (central?) y velo (simetrico?); reflejo nauseoso; calidad de la voz "
           "(disfonia) y degluci con un sorbo de agua (tos/regurgitacion).", lines=2)
d.fill_box("NC XI - Espinal",
           "Fuerza del esternocleidomastoideo (rotar la cabeza contra resistencia) y del trapecio (elevar los hombros "
           "contra resistencia). Compara lados.", lines=2)
d.fill_box("NC XII - Hipogloso",
           "Lengua en reposo (atrofia/fasciculaciones), protrusion (se desvia?), fuerza contra la mejilla y "
           "articulacion (la-la, ta-ta, ra-ra).", lines=2)

d.pagebreak()

# =====================================================================
# 11. SISTEMA SENSITIVO
# =====================================================================
d.h1("11. Sistema sensitivo")
d.para([I("Siempre con el paciente con los ojos cerrados y comparando zonas simetricas.")])
d.fill_box("Sensibilidad superficial",
           "Tacto (algodon), dolor (punta/roma) y temperatura (tubos frio/caliente), comparando hemicuerpos y "
           "siguiendo dermatomas.", lines=2)
d.fill_box("Sensibilidad profunda",
           "Batiestesia (mover el dedo arriba/abajo, que diga la direccion), palestesia (diapason 128 Hz en "
           "prominencias oseas), barognosia y kinestesia.", lines=2)
d.fill_box("Sensibilidad cortical",
           "Estereognosia (reconocer un objeto al tacto), grafestesia (numero en la piel), tacto discriminativo y "
           "estimulacion doble simultanea (extincion).", lines=2)

# =====================================================================
# 12. SISTEMA MOTOR
# =====================================================================
d.h1("12. Sistema motor")
d.fill_box("Inspeccion y trofismo",
           "Relieves musculares, simetria, atrofia/hipertrofia y movimientos involuntarios (temblor, fasciculaciones).",
           lines=2)
d.fill_box("Tono muscular",
           "Moviliza pasivamente las articulaciones a distintas velocidades; busca espasticidad, rigidez "
           "(rueda dentada) o hipotonia.", lines=2)
d.fill_box("Fuerza muscular (escala MRC 0-5)",
           "Gradua por grupos musculares, de proximal a distal, comparando lados. Usa Barre (MMSS) y Mingazzini "
           "(MMII) para paresia sutil. Anota fuerza D / I.", lines=2)
d.fill_box("Marcha",
           "Observa marcha normal, en puntas (S1) y en talones (L5). Prueba de Romberg (ojos abiertos vs. cerrados).",
           lines=2)

# =====================================================================
# 13. SISTEMA CEREBELOSO / COORDINACION
# =====================================================================
d.h1("13. Sistema cerebeloso (coordinacion)")
d.h3("Coordinacion equilibratoria")
d.fill_box("Estacion de pie y Romberg",
           "De pie, pies juntos, brazos al frente; observa 30-60 s con ojos abiertos y luego cerrados. Inestable solo "
           "al cerrar = Romberg + (propioceptivo); inestable en ambos = cerebeloso. Tambien pies en tandem (uno "
           "delante del otro).", lines=2)
d.fill_box("Marcha cerebelosa",
           "Marcha normal, en tandem (talon-punta) y en circulo. Busca aumento de la base, zigzagueo, "
           "lateropulsion o caidas hacia el lado de la lesion.", lines=2)
d.h3("Coordinacion no equilibratoria")
d.fill_box("Indice-nariz y talon-rodilla",
           "Pide tocar tu dedo y luego su nariz (MMSS) y deslizar el talon por la espinilla contraria (MMII). Busca "
           "dismetria (hipermetria), descomposicion del movimiento y temblor intencional.", lines=2)
d.fill_box("Diadococinesia y prueba de rebote",
           "Movimientos alternos rapidos (pronacion-supinacion, oposicion de dedos): lentitud/torpeza = "
           "adiadococinesia. Rebote (Holmes): al soltar bruscamente la flexion contra resistencia, el brazo no frena.",
           lines=2)
d.fill_box("Lenguaje y otros",
           "Palabra escandida o explosiva (disartria cerebelosa); evalua tambien dismetria ocular, pulsiones y "
           "discronometria.", lines=2)

# =====================================================================
# 14. REFLEJOS
# =====================================================================
d.h1("14. Reflejos")
d.callout("Graduacion (anota en cada reflejo)",
          [B("0"), (" ausente  |  "), B("+"), (" disminuido  |  "), B("++"), (" normal  |  "),
           B("+++"), (" exaltado  |  "), B("++++"), (" con clonus.   Registra siempre D / I.")],
          color=C_ACCENT)
d.h3("Osteotendinosos (profundos)")
d.fill_box("Bicipital (C5-C6)",
           "Antebrazo en semiflexion y semipronacion; tu pulgar sobre el tendon en el pliegue del codo; percute sobre "
           "tu pulgar. Respuesta: flexion del antebrazo. Graduacion D/I:", lines=1)
d.fill_box("Tricipital (C7)",
           "Antebrazo colgando en angulo recto; percute el tendon justo encima del olecranon. Respuesta: extension. "
           "Graduacion D/I:", lines=1)
d.fill_box("Estilorradial / supinador (C5-C6)",
           "Antebrazo en semipronacion y relajado; percute la apofisis estiloides del radio. Respuesta: flexion y "
           "supinacion. Graduacion D/I:", lines=1)
d.fill_box("Flexor de los dedos (C8-T1)",
           "Tus dedos sobre los pulpejos del paciente; percute sobre ellos. Respuesta: flexion de los dedos. "
           "Graduacion D/I:", lines=1)
d.fill_box("Rotuliano / patelar (L2-L4)",
           "Piernas colgando relajadas; percute el tendon rotuliano. Respuesta: extension de la pierna. Si no aparece, "
           "usa Jendrassik. Graduacion D/I:", lines=1)
d.fill_box("Aquiliano (S1)",
           "Pie en ligera dorsiflexion; percute el tendon de Aquiles. Respuesta: flexion plantar. Graduacion D/I:",
           lines=1)
d.h3("Superficiales y patologicos")
d.fill_box("Superficiales",
           "Cutaneos abdominales (roza de la periferia a la linea media), cremasteriano y plantar (normal: flexion de "
           "los dedos).", lines=2)
d.fill_box("Patologicos",
           "Babinski (extension del hallux + abanico = patologico) y sucedaneos (Oppenheim, Chaddock, Gordon, "
           "Schaeffer); Hoffmann/Trommer; busca clonus (pie, rotula).", lines=2)

# =====================================================================
# 15. SIGNOS RADICULARES
# =====================================================================
d.h1("15. Signos radiculares")
d.fill_box("Cervicales",
           "Spurling (extiende/inclina la cabeza al lado doloroso + compresion axial) y traccion/distraccion (alivia). "
           "Explora dermatoma, miotoma y reflejo de C5 a C8.", lines=2)
d.fill_box("Lumbares",
           "Lasegue (eleva la pierna extendida; positivo 30-70 grados), Bragard, Lasegue invertido/femoral, Patrick "
           "(FABERE) y Naffziger. Explora L1 a S1. Marcha en talones (L5) y puntas (S1).", lines=2)

# =====================================================================
# Nota final
# =====================================================================
d.spacer(120)
d.callout("Nota sobre el alcance de esta plantilla",
          ["Incluye: anamnesis completa, examen fisico general, examen mental, pares craneales, sistema sensitivo, "
           "sistema motor, sistema cerebeloso/coordinacion, reflejos y signos radiculares. ",
           B("Se omitio a proposito el examen osteoarticular detallado"),
           " (columna, rangos articulares y maniobras ortopedicas), por no estar en el material visto. "
           "Si ya lo vieron, avisame y lo agrego."],
          color=C_GREY, fill="F0F0F2")
d.para([(("Material de estudio para uso en la ronda; valida la tecnica con tu docente o tutor clinico. "
          "Estructura basada en una historia clinica modelo y en las guias de pares craneales y reflejos."),
         {"italic": True, "color": C_GREY, "size": 9})], after=40)

d.save("Plantilla_Historia_Clinica.docx")
print("OK: plantilla generada")
