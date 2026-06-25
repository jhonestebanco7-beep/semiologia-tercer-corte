# -*- coding: utf-8 -*-
"""Parte II — Semiología de la cadera (articulación coxofemoral)."""
from docxgen import B, I, T


def build(d):
    d.page_break()
    d.h1("Parte II. Semiología de la cadera")
    d.p(segments=[T("La articulación coxofemoral es una enartrosis (cabeza femoral–acetábulo) "
                    "que combina gran estabilidad con amplia movilidad y soporta la transmisión "
                    "del peso corporal hacia el miembro inferior. El examen busca definir si la "
                    "articulación es funcional o presenta alteraciones estructurales (fracturas, "
                    "luxaciones, displasia, artrosis o procesos inflamatorios).")])

    # 1. Anamnesis y semiografía del dolor
    d.h2("1. Motivo de consulta y semiografía del dolor")
    d.box("teoria", [
        [B("Localización del dolor de cadera (orienta el origen):")],
        [B("Anterior (inguinal): "), T("muy sugestivo de patología articular coxofemoral "
          "verdadera (artrosis, sinovitis) o de estructuras inguinales.")],
        [B("Lateral (trocantérea): "), T("orienta a bursitis trocantérea o tendinopatía de los "
          "abductores (glúteo medio/menor).")],
        [B("Posterior (glúteo/sacro): "), T("sugiere origen sacroilíaco o lumbar referido.")],
    ])
    d.box("perla", [
        [T("Antes de atribuir el dolor a la cadera, descarta que sea DOLOR REFERIDO de la "
           "columna lumbar o de la rodilla (el dolor de cadera puede irradiarse a la cara "
           "anterior del muslo y la rodilla a través del nervio obturador). El examen debe "
           "diferenciar la articulación coxofemoral de las estructuras vecinas —abductores, "
           "cuádriceps, sacroilíaca—.")],
    ])
    d.box("semiotecnia", [
        [B("Observación de la marcha: "), T("se valora al paciente desde que entra a la consulta. "
          "Se analiza si la cojera es dolorosa (antálgica) o no, y si parece originarse en "
          "cadera, rodilla o pie.")],
    ])

    # 2. Patologías clave y diagnóstico precoz
    d.h2("2. Patologías relevantes y diagnóstico precoz")

    d.h3("Displasia del desarrollo de la cadera (luxación congénita)")
    d.box("ejemplo", [
        [B("Diagnóstico y cribado: "), T("es responsabilidad del médico explorar las caderas de "
          "TODO recién nacido y lactante. Ante limitación de la abducción o signos de "
          "inestabilidad, se solicita ecografía de caderas (de elección en los primeros 3 meses, "
          "porque la cabeza femoral aún es cartilaginosa) y, más adelante, radiografía.")],
        [B("Maniobras neonatales de cribado: "), T("Ortolani (reduce una cadera luxada: «clunk» "
          "de entrada al abducir) y Barlow (luxa una cadera luxable al aducir y empujar). "
          "Complementan los signos de Galeazzi y la asimetría de pliegues.")],
        [B("Impacto en el adulto: "), T("la falta de diagnóstico precoz deja secuelas: cojera "
          "marcada, desnivel pélvico y marcha «en balanceo» (de pato), con predominio en mujeres.")],
    ])

    d.h3("Artrosis (coxartrosis), fracturas y osteoporosis")
    d.box("teoria", [
        [B("Coxartrosis: "), T("limitación progresiva y dolorosa de la movilidad, relacionada "
          "con la edad o el desgaste por sobrecarga. La rotación interna suele ser el primer "
          "movimiento que se pierde y duele.")],
        [B("Fractura de cadera en el anciano: "), T("la osteoporosis puede debilitar tanto el "
          "cuello femoral que el hueso se fractura de forma casi espontánea y PRECEDE a la "
          "caída (la fractura provoca la caída, y no al revés).")],
    ])

    # 3. Inspección y simetría
    d.h2("3. Inspección y evaluación de la simetría")
    d.box("semiotecnia", [
        [B("Posiciones de examen: "), T("bipedestación, decúbito supino y durante la marcha.")],
        [B("En bipedestación: "), T("se evalúa la simetría de la pelvis observando la altura de "
          "las crestas ilíacas y la alineación de los pliegues inguinales y glúteos.")],
        [B("Detección de acortamiento: "), T("un desnivel de las espinas ilíacas sugiere "
          "acortamiento de un miembro inferior.")],
    ])
    d.box("ejemplo", [
        [B("Prueba de compensación con alza: "), T("se coloca una tabla o libro de grosor "
          "conocido bajo el pie del lado «bajo». Si al hacerlo la pelvis y la columna se "
          "horizontalizan/alinean, se confirma que el problema es un acortamiento del miembro "
          "(dismetría) y no una desviación primaria de la columna.")],
    ])

    # 4. Biometría
    d.h2("4. Biometría: medición de longitud de los miembros")
    d.p(segments=[T("La medición precisa es fundamental: una dismetría repercute en toda la "
                    "postura. Se distinguen la longitud real (anatómica) y la aparente (funcional).")])
    d.table(
        ["Medida", "Puntos de referencia", "Qué evalúa"],
        [
            ["Longitud REAL (anatómica)",
             "Espina ilíaca anterosuperior (EIAS) → maléolo interno del MISMO lado",
             "Longitud ósea verdadera del miembro (fémur + tibia)"],
            ["Longitud APARENTE (funcional)",
             "Ombligo (o apéndice xifoides) → maléolo interno",
             "Longitud funcional «saltando» la cadera; útil si hay patología intrínseca de la cadera"],
        ],
        widths=[2400, 3800, 2600],
        caption="Cuadro 4. Medición de la longitud de los miembros inferiores",
        first_col_bold=True,
    )
    d.box("teoria", [
        [B("Interpretación: "), T("la longitud REAL evalúa el hueso en sí. La APARENTE «abole» "
          "la cadera y resulta útil cuando una patología coxofemoral (luxación, deformidad del "
          "cuello, contractura en aducción/abducción) altera la posición del miembro sin que el "
          "hueso sea realmente más corto.")],
        [B("Umbral clínico: "), T("una diferencia de longitud real de hasta ≈ 1 cm se considera "
          "fisiológica y sin repercusión. Diferencias mayores requieren corrección.")],
    ])
    d.box("ejemplo", [
        [B("Combinación diagnóstica: "), T("si la longitud aparente está acortada pero la real "
          "es simétrica → el acortamiento es FUNCIONAL (por contractura/oblicuidad pélvica o "
          "patología articular). Si ambas están acortadas → dismetría ósea verdadera.")],
    ])

    # 5. Consecuencias del acortamiento
    d.h2("5. Implicaciones clínicas del acortamiento")
    d.box("patologico", [
        [B("Consecuencias de no corregir una dismetría: "), T("desequilibrio postural "
          "constante que provoca dolor y problemas crónicos de columna (por la oblicuidad "
          "pélvica y la escoliosis compensadora) y desgaste prematuro (artrosis) en la cadera "
          "y la rodilla del lado afectado.")],
    ])
    d.box("ejemplo", [
        [B("Manejo: "), T("plantillas/alzas internas para defectos pequeños (1-3 cm) y calzado "
          "ortopédico con plataforma para acortamientos mayores. Es una intervención sencilla y "
          "barata con alto valor PREVENTIVO: puede evitar futuras cirugías de reemplazo articular.")],
    ])

    # 6. Arcos de movilidad
    d.h2("6. Arcos de movilidad de la cadera")
    d.box("semiotecnia", [
        [B("Recomendación general: "), T("en pacientes con movilidad limitada, ancianos u "
          "hospitalizados, explorar en decúbito dorsal para asegurar estabilidad y precisión. "
          "Se valora la movilidad ACTIVA (el paciente) y PASIVA (el examinador), comparando "
          "siempre con el lado sano.")],
    ])
    d.table(
        ["Movimiento", "Rango normal aproximado", "Cómo se explora / nota"],
        [
            ["Flexión", "Hasta ~120° con la rodilla flexionada; ~90° con la rodilla extendida",
             "La rodilla flexionada relaja los isquiotibiales y aumenta el rango"],
            ["Extensión (hiperextensión)", "15°–30°",
             "En decúbito ventral o al borde de la camilla, fijando la pelvis"],
            ["Abducción", "~45°", "Separar de la línea media; clave en pediatría (displasia)"],
            ["Aducción", "~20°–30°", "Cruzar sobre la línea media"],
            ["Rotación interna", "~35°–45°", "El pie gira hacia adentro (fémur rota internamente)"],
            ["Rotación externa", "~45°", "El pie gira hacia afuera (fémur rota externamente)"],
        ],
        widths=[1900, 3200, 3700],
        caption="Cuadro 5. Arcos de movilidad fisiológicos de la cadera",
        first_col_bold=True,
    )
    d.box("recuerda", [
        [B("Regla de las rotaciones (por la posición del pie): "), T("si el PIE se dirige hacia "
          "AFUERA → rotación EXTERNA del fémur; si el pie se dirige hacia ADENTRO → rotación "
          "INTERNA. Con el paciente sentado al borde de la camilla y las piernas colgando, el "
          "movimiento del pie hacia los lados muestra directamente la rotación.")],
        [B("Hallazgo precoz en coxartrosis: "), T("la limitación dolorosa de la ROTACIÓN INTERNA "
          "es uno de los signos más tempranos y sensibles de patología articular de la cadera.")],
    ])
    d.box("semiotecnia", [
        [B("Hiperextensión — punto crítico: "), T("el examinador debe FIJAR la pelvis con una "
          "mano mientras extiende el muslo con la otra. Así evita que se bascule la pelvis o se "
          "arquee la columna lumbar, garantizando que el movimiento provenga solo de la "
          "articulación coxofemoral.")],
    ])

    # 7. Maniobras especiales
    d.h2("7. Maniobras especiales de la cadera")

    d.h3("A. Signo de Galeazzi (o de Allis)")
    d.box("semiotecnia", [
        [B("Objetivo: "), T("detectar dismetrías y, sobre todo, la luxación congénita de cadera.")],
        [B("Técnica: "), T("paciente en decúbito supino; se flexionan ambas caderas y rodillas "
          "apoyando los pies sobre la camilla, juntos y simétricos. Se observa la altura de las "
          "rodillas desde el frente y desde el lado.")],
    ])
    d.box("patologico", [
        [B("Vista frontal (de los pies): "), T("si una rodilla queda más BAJA que la otra, "
          "sugiere acortamiento de la TIBIA de ese lado.")],
        [B("Vista lateral: "), T("si una rodilla se proyecta más hacia adelante que la otra, el "
          "acortamiento está en el FÉMUR (o hay luxación posterior de cadera, que «retrasa» el "
          "fémur). Es el patrón típico de la luxación congénita, donde el fémur articula de "
          "forma anómala y parece más corto.")],
    ])

    d.h3("B. Signo de Trendelenburg")
    d.box("teoria", [
        [B("Fundamento (fisiología del glúteo medio): "), T("el glúteo medio (y menor), inervado "
          "por el nervio glúteo superior (L5-S1), es el principal estabilizador de la pelvis en "
          "el plano frontal. En apoyo monopodal, el glúteo medio del lado que APOYA se contrae "
          "para mantener horizontal la pelvis e impedir que caiga el lado que se eleva.")],
    ])
    d.box("semiotecnia", [
        [B("Técnica: "), T("el paciente, de pie, se sostiene sobre una sola pierna y eleva la "
          "otra (flexionando cadera y rodilla). El examinador observa la pelvis desde atrás.")],
    ])
    d.box("normal", [[T("La pelvis se mantiene horizontal o asciende ligeramente del lado de la "
                        "pierna elevada: el glúteo medio del lado de apoyo es competente "
                        "(Trendelenburg negativo).")]])
    d.box("patologico", [
        [T("Signo POSITIVO: la pelvis CAE (desciende) hacia el lado de la pierna que se eleva "
           "(lado oscilante/no apoyado). Indica insuficiencia o debilidad del glúteo medio del "
           "lado que está APOYADO (el lado explorado). Se asocia a la marcha «en balanceo» o de "
           "pato (bilateral) y a secuelas de patología de cadera, displasia o lesión del nervio "
           "glúteo superior.")],
    ])

    # 8. Diagnóstico diferencial trauma
    d.h2("8. Diagnóstico diferencial del trauma de cadera")
    d.p(segments=[T("Reconocer la POSTURA de la extremidad permite diferenciar con rapidez una "
                    "fractura de cuello femoral de una luxación, y el tipo de luxación.")])
    d.table(
        ["Hallazgo", "Fractura de cuello femoral", "Luxación anterior", "Luxación posterior"],
        [
            ["Longitud del miembro", "Acortamiento evidente", "Leve acortamiento o normal", "Acortamiento"],
            ["Rotación", "Externa (pie «caído» hacia afuera)", "Externa", "Interna"],
            ["Abducción / aducción", "Neutra", "Abducción (se aleja de la línea media)", "Aducción (cruza la línea media)"],
            ["Rasgos asociados", "Dolor inguinal; impotencia funcional", "Cabeza femoral palpable hacia adelante", "Postura «en defensa»; es la más frecuente"],
        ],
        widths=[1900, 2400, 2300, 2200],
        caption="Cuadro 6. Postura del miembro según el tipo de lesión traumática de cadera",
        first_col_bold=True,
    )
    d.box("recuerda", [
        [B("Mnemotecnia de las «bañistas»:")],
        [B("Bañista impúdica (luxación ANTERIOR): "), T("la pierna queda en ABDUCCIÓN y rotación "
          "EXTERNA («no se tapa nada»). El fémur se desplaza hacia adelante.")],
        [B("Bañista sorprendida (luxación POSTERIOR): "), T("postura instintiva de protección: "
          "ADUCCIÓN + rotación INTERNA («cierra las piernas»). Es la luxación más frecuente "
          "(p. ej., trauma de tablero en accidentes de tránsito).")],
    ])
    d.box("perla", [
        [B("Fractura en el anciano: "), T("el signo cardinal es el miembro ACORTADO y en "
           "ROTACIÓN EXTERNA, por pérdida de continuidad del cuello femoral. Recuerda que en el "
           "anciano osteoporótico la fractura suele PRECEDER a la caída.")],
    ])
