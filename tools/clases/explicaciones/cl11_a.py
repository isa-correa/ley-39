E2 = {}
def e(i, b, precepto, j, ojo=None):
    E2[i] = dict(bloque=b, precepto=precepto, j=j, ojo=ojo)
SO = "social"
def q(i, precepto, k, reason, w, ojo=None, b=SO):
    """k = índice de la correcta; w = las incorrectas en el orden en que aparecen."""
    n = len(w) + 1
    j = []; it = iter(w)
    for x in range(n):
        if x == k:
            j.append(reason if reason.startswith("Esta es la") else "Es esta. " + reason)
        else:
            j.append(next(it))
    e(i, b, precepto, j, ojo)
def vf(i, precepto, v, texto, ojo=None):
    """v = True si la afirmación es verdadera."""
    ok = "Es esta. " + ("Verdadero. " if v else "Falso. ") + texto
    ko = "No. " + ("No es falso: " if v else "No es verdadero: ") + texto
    e(i, SO, precepto, [ok, ko] if v else [ko, ok], ojo)
LO3 = " LO 3/2007"; LO1 = " LO 1/2004"; L39 = " Ley 39/2006"; RDL = " RDL 1/2013"; L15 = " Ley 15/2022"; L4 = " Ley 4/2023"; L3 = "Ley 3/2024"

# ---------- Ejercicio 7 · Igualdad, violencia de género, dependencia y discapacidad: correcta o incorrecta ----------
P = "c11-i1-"
q(P+"001", "Art. 9.2 CE", 1, "Esta es la incorrecta, y por eso es la que hay que marcar. Lo que obliga a promover la igualdad **real y efectiva** es el **art. 9.2** de la Constitución, no el art. 14 (que proclama la igualdad ante la ley).", [
 "No. Es correcta: el art. 9.2 CE manda promover las condiciones para una igualdad real y efectiva."],
 "**Art. 14 CE**: igualdad ante la ley. **Art. 9.2 CE**: igualdad real y efectiva (obligación de los poderes públicos).")
q(P+"002", "Art. 50"+LO3, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. El distintivo lo crea el Ministerio de **Trabajo** (hoy, el competente en la materia), no el de Hacienda (**art. 50.1**).", [
 "No. Es correcta: las Administraciones deben evaluar periódicamente la efectividad de la igualdad (**art. 51.g**)."])
q(P+"003", "Art. 46"+LO3, 0, "Los planes de igualdad son un **conjunto ordenado de medidas evaluables** para remover obstáculos a la igualdad efectiva (**art. 46.1**).", [
 "No. No todas las empresas están obligadas: solo las que fija la ley o el convenio (**art. 45**)."])
q(P+"004", "Art. 11.2"+LO3, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. Las acciones positivas **sí pueden** adoptarlas también las personas privadas (**art. 11.2**).", [
 "No. Es correcta: los actos y cláusulas discriminatorias son nulos y generan responsabilidad."])
q(P+"005", "Arts. 18 y 31"+LO3, 1, "Las **Entidades Locales** integran el derecho de igualdad en sus competencias y colaboran con las demás Administraciones.", [
 "No. El informe periódico del Gobierno se da a **las Cortes Generales**, no al Ministerio de Igualdad (**art. 18**)."])
q(P+"006", "Arts. 64 y 73"+LO3, 1, "Las empresas pueden asumir **voluntariamente** acciones de responsabilidad social para promover la igualdad (**art. 73**).", [
 "No. El Plan de la AGE se aprueba al inicio de cada legislatura y se evalúa **anualmente**, no cada semestre (**art. 64**)."])
q(P+"007", "Art. 1.1"+LO1, 1, "Esta es la incorrecta, y por eso es la que hay que marcar. La ley protege a las mujeres frente a su pareja o expareja **aunque no hayan convivido** (**art. 1.1**): la frase añade un requisito de convivencia que no existe.", [
 "No. Es correcta: la violencia de género también alcanza a la ejercida para causar daño sobre familiares o allegados menores."])
q(P+"008", "Art. 3"+LO1, 1, "La **Delegación del Gobierno contra la Violencia de Género** elabora el informe anual de evaluación y lo remite a las Cortes Generales.", [
 "No. La publicidad vejatoria es **publicidad ilícita**, no \"acoso\" (**LO 1/2004, arts. 10 y 12**)."])
q(P+"009", "Art. 12"+LO1, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. La acción de cesación la ejercen la **Delegación Especial del Gobierno**, el Instituto de la Mujer, el **Ministerio Fiscal** y las asociaciones de mujeres, no la Comisión interministerial (**art. 12**).", [
 "No. Es correcta: las Administraciones educativas eliminan los estereotipos sexistas de los materiales educativos."])
q(P+"010", "Art. 21.4"+LO1, 1, "Esta es la incorrecta, y por eso es la que hay que marcar. Las ausencias se consideran **justificadas** cuando así lo determinen los servicios sociales de atención o de salud, y la ley no dice que no se remuneren (**art. 21.4**).", [
 "No. Es correcta: se incluye un programa específico de empleo para las víctimas inscritas como demandantes (**art. 22**)."])
q(P+"011", "Art. 9"+L39, 1, "La **AGE garantiza un contenido mínimo común** de derechos para todo el territorio (**arts. 7 y 9**).", [
 "No. No participan solo la AGE y las Comunidades: también las **Entidades Locales** (**art. 11**)."])
q(P+"012", "Art. 32.2"+L39, 0, "La AGE **asume íntegramente** el coste del nivel mínimo y fija anualmente los recursos en los Presupuestos (**art. 32**).", [
 "No. El nivel mínimo lo determina el Gobierno, pero oído el **Consejo Territorial**, no el Ministerio de Igualdad (**art. 9.1**)."])
q(P+"013", "Arts. 8.2 y 10.3"+L39, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. Las prestaciones económicas son incompatibles con los servicios, pero la excepción que menciona (el centro de día) no es la que establece la norma: la excepción compatible es la **teleasistencia** con otros servicios.", [
 "No. Es correcta: los servicios son incompatibles entre sí, salvo la teleasistencia, que es compatible con prevención, ayuda a domicilio y centro de día y de noche."],
 "No memorices la lista de excepciones. Fíjate en quién la fija: **Consejo Territorial** y real decreto.")
q(P+"014", L3 + " (Grado III+)", 0, "Quien tiene reconocido el **Grado III+ (dependencia extrema)** accede a una prestación económica vinculada al servicio (solo ayuda a domicilio) o a la de **asistencia personal** (**Ley 3/2024**).", [
 "No. No se crea un Grado IV: el nuevo escalón es el **Grado III+**, dentro de la gran dependencia."],
 "Ley 3/2024 (ELA): no hay \"Grado IV\". Lo nuevo es el **Grado III+**.")
q(P+"015", "Arts. 4.3 y 37"+RDL, 1, "Los **servicios públicos de empleo** orientan y colocan a las personas con discapacidad que buscan empleo, en igualdad de condiciones.", [
 "No. La acreditación del grado de discapacidad tiene validez en **todo el territorio nacional** (**art. 4.3**)."])
q(P+"016", "Art. 9"+L15, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. Quien debe velar particularmente por la igualdad de trato en el acceso al empleo y en las condiciones de trabajo es la **Inspección de Trabajo y Seguridad Social**, no el Ministerio de Empleo (**art. 9.4**).", [
 "No. Es correcta: el empleador no puede preguntar por las condiciones de salud del aspirante."])
q(P+"017", "Arts. 27 y 30"+L15, 1, "Quien causa discriminación **repara el daño**: indemniza y restituye a la víctima a la situación anterior si es posible (**art. 27**).", [
 "No. La inversión de la carga de la prueba **no se aplica a los procesos penales** (**art. 30.3**)."])
q(P+"018", "Ley 4/2023", 1, "Esta es la incorrecta, y por eso es la que hay que marcar. Los poderes públicos **evitan** la segregación de las víctimas del colectivo LGTBI: no fomentan que se las diferencie.", [
 "No. Es correcta: se promueven campañas de sensibilización y respeto a la diversidad."])
q(P+"019", "Art. 43"+L4, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. La persona mayor de dieciséis años puede pedir la rectificación **por sí misma**, pero **sin necesidad de informes médicos** que justifiquen el cambio (**art. 43**).", [
 "No. Es correcta: se expide un nuevo DNI ajustado a la inscripción, con el mismo número."])
q(P+"020", L3, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. La Ley 3/2024 alcanza a enfermedades o procesos neurológicos **irreversibles** y de alta complejidad, no \"reversibles\".", [
 "No. Es correcta: el Gobierno crea y regula el Registro Estatal de Enfermedades Neurodegenerativas."])

# ---------- Ejercicio 8 · Definiciones de dependencia, discapacidad, discriminación y diversidad sexual ----------
P = "c11-i2-"
q(P+"001", "Art. 2.2"+L39, 2, "**Dependencia**: estado permanente de quien necesita atención de otras personas o ayudas importantes para las actividades básicas de la vida diaria (**art. 2.2**).", [
 "No. La discapacidad es una situación de interacción entre deficiencias y barreras (RDL 1/2013).",
 "No. La autonomía es la capacidad de decidir y controlar la propia vida (**art. 2.1**).",
 "No. La asistencia personal es un servicio prestado por un asistente (**art. 2.7**)."])
q(P+"002", "Art. 7.1"+LO3, 1, "**Acoso sexual**: comportamiento de naturaleza **sexual** que ataca la dignidad y crea un entorno intimidatorio, degradante u ofensivo (**art. 7.1**).", [
 "No. El acoso por razón de sexo es en función del sexo, sin naturaleza sexual (**art. 7.2**).",
 "No. La discriminación directa es un trato menos favorable por razón de sexo (**art. 6.1**).",
 "No. La indirecta es una disposición aparentemente neutra que perjudica (**art. 6.2**)."])
q(P+"003", "Art. 2.6"+L39, 1, "**Cuidados profesionales**: los presta una institución, entidad o profesional autónomo en el hogar o en un centro (**art. 2.6**).", [
 "No. La asistencia personal la presta un asistente que colabora en la vida cotidiana (**art. 2.7**).",
 "No. Los cuidados no profesionales los da la familia o el entorno (**art. 2.5**).",
 "No. Las necesidades de apoyo son las de personas con discapacidad intelectual o mental (**art. 2.4**)."])
q(P+"004", "Art. 26.1.b"+L39, 2, "**Grado II. Dependencia severa**: ayuda **dos o tres veces al día** sin necesitar apoyo permanente de un cuidador (**art. 26.1.b**).", [
 "No. Dependencia leve no es un grado de la ley.",
 "No. El Grado I (moderada) es ayuda al menos una vez al día (**art. 26.1.a**).",
 "No. El Grado III (gran dependencia) es varias veces al día con apoyo continuo (**art. 26.1.c**)."],
 "**Grado I** moderada: **1 vez** al día. **Grado II** severa: **2 o 3 veces**. **Grado III** gran dependencia: **varias** veces y apoyo continuo.")
q(P+"005", "Art. 2.e"+RDL, 2, "**Discriminación por asociación**: se discrimina a alguien por su **relación con otra persona** con discapacidad (**art. 2.e**).", [
 "No. La directa es tratar peor a la propia persona con discapacidad.",
 "No. La indirecta es una disposición aparentemente neutra que perjudica.",
 "No. El acoso es una conducta no deseada relacionada con la discapacidad."])
q(P+"006", "Art. 2.k"+RDL, 3, "**Accesibilidad universal**: entornos, productos y servicios comprensibles y utilizables por todas las personas, de forma autónoma y natural (**art. 2.k**).", [
 "No. La vida independiente es ejercer el poder de decisión sobre la propia existencia (**art. 2.h**).",
 "No. La normalización es poder llevar una vida en igualdad de condiciones (**art. 2.i**).",
 "No. La inclusión social es el principio de cohesión y oportunidades (**art. 2.j**)."])
q(P+"007", "Art. 2"+RDL, 2, "**Diálogo civil**: las organizaciones representativas de las personas con discapacidad y de sus familias participan en las políticas oficiales.", [
 "No. El diseño universal es concebir entornos utilizables por todos desde el origen (**art. 2.l**).",
 "No. Los ajustes razonables son adaptaciones concretas en un caso.",
 "No. La transversalidad es incluir la discapacidad en todas las políticas."])
q(P+"008", "Art. 6.2"+L15, 0, "**Discriminación por error**: se funda en una apreciación incorrecta de las características de la persona (**art. 6**).", [
 "No. La múltiple es por varias causas a la vez.",
 "No. El acoso discriminatorio es una conducta que ataca la dignidad.",
 "No. La interseccional es cuando varias causas interactúan y generan una discriminación específica."])
q(P+"009", "Art. 6"+L15, 2, "**Acoso**: conducta por una causa de discriminación que ataca la dignidad y crea un entorno intimidatorio, hostil, degradante, humillante u ofensivo (**art. 6**).", [
 "No. La indirecta es una disposición aparentemente neutra que perjudica.",
 "No. La discriminación por asociación es por la relación con otra persona.",
 "No. La múltiple es por varias causas a la vez."])
q(P+"010", "Art. 6.1.b"+L15, 1, "**Discriminación indirecta**: disposición, criterio o práctica aparentemente neutros que causan una desventaja particular (**art. 6**).", [
 "No. La directa es un trato menos favorable por una causa.",
 "No. La discriminación por asociación es por la relación con otra persona.",
 "No. El acoso es una conducta que ataca la dignidad."])
q(P+"011", "Art. 6"+L15, 2, "**Medidas de acción positiva**: diferencias de trato para prevenir o compensar la discriminación, razonables, proporcionadas y mientras dure la desventaja.", [
 "No. La inducción a discriminar es ordenar o instigar a discriminar.",
 "No. Las represalias son un trato adverso por haber reclamado.",
 "No. La segregación escolar es separar al alumnado por una causa de discriminación."])
q(P+"012", "Art. 3"+L4, 0, "**Intersexualidad**: nacer con características biológicas, anatómicas o fisiológicas que no encajan con las nociones sociales de cuerpo masculino o femenino.", [
 "No. La orientación sexual es la atracción hacia otras personas.",
 "No. La identidad sexual es la vivencia interna del sexo.",
 "No. La expresión de género es la manifestación externa de la identidad."])
q(P+"013", "Art. 3"+L4, 2, "**Identidad sexual**: vivencia interna e individual del sexo tal como cada persona lo siente, haya o no coincidencia con el sexo asignado al nacer.", [
 "No. La intersexualidad es una condición biológica.",
 "No. La orientación sexual es la atracción hacia otras personas.",
 "No. La expresión de género es la manifestación externa."],
 "**Identidad** = lo que siento por dentro. **Expresión** = lo que muestro por fuera.")
q(P+"014", "Art. 3"+L4, 3, "**Expresión de género**: manifestación que cada persona hace de su identidad sexual.", [
 "No. La intersexualidad es una condición biológica.",
 "No. La orientación sexual es la atracción hacia otras personas.",
 "No. La identidad sexual es la vivencia interna."])
q(P+"015", "Art. 3"+L4, 0, "**LGTBIfobia**: toda actitud o conducta de rechazo, prejuicio o discriminación hacia las personas LGTBI por serlo o ser percibidas como tales.", [
 "No. La homofobia es el rechazo solo a personas homosexuales.",
 "No. El acoso discriminatorio es una conducta concreta que ataca la dignidad.",
 "No. La transfobia es el rechazo solo a personas trans."])

# ---------- Ejercicio 9 · Igualdad: verdadero o falso ----------
P = "c11-i3-"
vf(P+"001", "Agenda 2030", False, "la igualdad de género es el **ODS 5**, no el ODS 11 (que trata de ciudades sostenibles).")
vf(P+"002", "Art. 2.2"+LO3, True, "las obligaciones de la ley alcanzan a toda persona, física o jurídica, que esté o actúe en territorio español (**art. 2.2**).")
vf(P+"003", "Art. 3"+LO3, False, "la ley dice \"especialmente las derivadas de la **maternidad, la asunción de obligaciones familiares y el estado civil**\" (**art. 3**), no de \"desigualdad laboral\".")
vf(P+"004", "Art. 17"+LO3, True, "el Gobierno aprueba **periódicamente** un Plan Estratégico de Igualdad de Oportunidades (**art. 17**).")
vf(P+"005", "Art. 60.1"+LO3, True, "se da **preferencia durante un año** en los cursos de formación a quien se reincorpora de permisos o excedencias de cuidado (**art. 60.1**).")
vf(P+"006", "Art. 12.1"+LO3, False, "**cualquier persona** puede pedir la tutela judicial de la igualdad, no solo los españoles (**art. 12.1**).")
vf(P+"007", "Art. 3"+LO1, False, "el Plan Nacional de Sensibilización y Prevención se pone en marcha, pero la ley no dice que se apruebe \"periódicamente\" (**art. 3.1**).")
vf(P+"008", "Art. 21.2"+LO1, False, "la ley da situación legal de desempleo en la **suspensión y la extinción** del contrato de trabajo, en los términos de la Seguridad Social, no \"automáticamente\" por la excedencia (**art. 21.2**).")
vf(P+"009", "Art. 1"+LO1, True, "la Ley 1/2004 aborda la violencia de género de forma **integral y multidisciplinar** (medidas educativas, sanitarias, laborales, penales, asistenciales).")
vf(P+"010", "LO 1/2004", True, "las Administraciones promueven homenajes y acciones de difusión del compromiso colectivo frente a la violencia contra las mujeres y del respeto a las víctimas.")
vf(P+"011", "Art. 8"+L39, True, "se crea el **Consejo Territorial** como instrumento de cooperación del Sistema (**art. 8.1**).")
vf(P+"012", "Arts. 14.4, 17 y 18"+L39, False, "lo **excepcional**, con condiciones de convivencia y habitabilidad, es la **prestación para cuidados en el entorno familiar** (**arts. 14.4 y 18**). La vinculada al servicio se reconoce solo si no hay servicio público o concertado accesible (**art. 17**).")
vf(P+"013", "Art. 8.2.c"+L39, True, "el **Consejo Territorial** acuerda las condiciones y cuantía de las prestaciones económicas y el Gobierno las aprueba por real decreto (**art. 8.2.c**).")
vf(P+"014", "Art. 33"+L39, False, "para fijar la cuantía de las **prestaciones económicas** sí se tiene en cuenta la capacidad económica del beneficiario (**art. 33**).")
vf(P+"015", "Art. 42.2"+RDL, True, "en las ofertas de empleo público se **reserva un cupo** para personas con discapacidad (**art. 42.2**).")
vf(P+"016", RDL, False, "la norma de discapacidad busca garantizar el acceso y la participación en igualdad, no prohibir a las personas con discapacidad asistir a espectáculos o actividades recreativas.")
vf(P+"017", "Art. 5"+L15, False, "el asesoramiento jurídico gratuito es en el momento **inmediatamente previo** a la denuncia, no posterior (**art. 5.4**).")
vf(P+"018", "Art. 27"+L15, True, "las personas empleadoras responden también cuando la discriminación, incluido el acoso, se produce en su ámbito y no cumplieron sus obligaciones.")
vf(P+"019", "Ley 4/2023", True, "la estrategia LGTBI la elabora el **Ministerio de Igualdad** y la aprueba el **Consejo de Ministros** por acuerdo.")
vf(P+"020", "Art. 15"+L4, False, "el plan de medidas y el protocolo contra el acoso LGTBI se exigen a las empresas de **más de cincuenta personas trabajadoras**, no a todas.")
vf(P+"021", "Art. 44.10"+L4, False, "la resolución se recurre en alzada ante la **Dirección General de Seguridad Jurídica y Fe Pública**, no ante el Ministro de Igualdad (**art. 44.10**).")
vf(P+"022", "Ley 4/2023", True, "las víctimas de violencia del colectivo LGTBI pueden pedir a su empleador reordenar el tiempo de trabajo, movilidad y cambio de centro, que atiende según sus posibilidades organizativas.")
vf(P+"023", "RD 1026/2024", True, "el protocolo frente al acoso y la violencia LGTBI se aplica a toda persona que trabaje en la empresa, sea cual sea su vínculo, dentro de su ámbito organizativo.")
vf(P+"024", L3, True, "las personas incluidas en la Ley 3/2024 con dependencia reconocida en **cualquier grado** se consideran con discapacidad igual o superior al **33 %**.")
vf(P+"025", L3, False, "la Ley 3/2024 incluye a las personas con **ELA** y a quienes padezcan **otras enfermedades neurológicas irreversibles de alta complejidad**, sin exigir un 85 % de discapacidad.")

# ---------- Ejercicio 10 · Órganos e instrumentos de igualdad, discapacidad y dependencia ----------
P = "c11-i4-"
q(P+"001", "LO 3/2007", 1, "**Comisión Interministerial de Igualdad entre mujeres y hombres**: coordina las políticas de los departamentos ministeriales para garantizar la igualdad.", [
 "No. El Consejo de Participación de la Mujer es un órgano de asesoramiento y participación.",
 "No. Las Unidades de igualdad actúan dentro de cada Ministerio.",
 "No. El Observatorio Estatal de Violencia sobre la Mujer analiza y asesora en violencia de género."])
q(P+"002", "LO 3/2007", 0, "**Consejo de Participación de la Mujer**: órgano de asesoramiento y cauce de participación de las mujeres en la igualdad efectiva.", [
 "No. La Comisión Interministerial coordina las políticas de los ministerios.",
 "No. Las Unidades de igualdad son internas de cada Ministerio.",
 "No. El Observatorio Estatal se ocupa de la violencia sobre la mujer."])
q(P+"003", "LO 1/2004", 2, "**Delegación del Gobierno contra la Violencia de Género**: formula las políticas públicas contra la violencia de género y elabora la Macroencuesta.", [
 "No. El Consejo de Participación de la Mujer asesora y canaliza la participación.",
 "No. El Observatorio Estatal asesora, evalúa y colabora, pero no formula las políticas del Gobierno.",
 "No. La Comisión Interministerial coordina políticas de igualdad, no de violencia de género."])
q(P+"004", "Art. 8"+L39, 1, "**Consejo Territorial de Servicios Sociales y del Sistema para la Autonomía y Atención a la Dependencia**: instrumento de cooperación (**art. 8.1**).", [
 "No. El Observatorio Estatal de la Discapacidad recoge y difunde información sobre discapacidad.",
 "No. El Consejo Nacional de la Discapacidad es consultivo y de colaboración con el movimiento asociativo.",
 "No. El Consejo Estatal de ONG de Acción Social es órgano de participación del tercer sector."])
q(P+"005", "Art. 55"+RDL, 2, "**Consejo Nacional de la Discapacidad**: órgano colegiado interministerial, consultivo, que institucionaliza la colaboración del movimiento asociativo (**art. 55**).", [
 "No. El Observatorio Estatal de la Discapacidad es un instrumento técnico de información.",
 "No. El Consejo Estatal de Personas Mayores es de otro ámbito.",
 "No. El Consejo Estatal de ONG de Acción Social es del tercer sector."])
q(P+"006", "Art. 54"+RDL, 0, "**Observatorio Estatal de la Discapacidad**: instrumento técnico de la AGE que recoge, sistematiza y difunde información sobre discapacidad.", [
 "No. El Consejo Estatal de Personas Mayores es de otro ámbito.",
 "No. El Consejo Nacional de la Discapacidad es un órgano consultivo, no el instrumento técnico de información.",
 "No. El Consejo Territorial es de cooperación en dependencia."])
q(P+"007", "Ley 15/2022", 2, "**Estrategia estatal para la igualdad de trato y la no discriminación**: instrumento principal de colaboración territorial de la AGE para la Ley 15/2022.", [
 "No. La estrategia para las personas trans es de la Ley 4/2023.",
 "No. El Comité consultivo es del sistema de dependencia.",
 "No. La Autoridad Independiente es la que protege y promueve la igualdad de trato."])
q(P+"008", "Ley 15/2022", 3, "**Autoridad Independiente para la Igualdad de Trato y la No Discriminación**: protege y promueve la igualdad de trato por las causas de la ley.", [
 "No. La estrategia para las personas trans es un instrumento de política, no una autoridad.",
 "No. El Comité consultivo es del sistema de dependencia.",
 "No. La estrategia estatal es un instrumento de colaboración, no una autoridad."])
q(P+"009", "Ley 4/2023", 1, "**Consejo de participación de las personas LGTBI**: órgano de participación ciudadana en derechos y libertades del colectivo.", [
 "No. La estrategia para las personas trans es un instrumento de inclusión.",
 "No. La estrategia estatal de igualdad de trato es de la Ley 15/2022.",
 "No. La Autoridad Independiente protege la igualdad de trato en general."])
q(P+"010", "Ley 4/2023", 0, "**Estrategia estatal para la igualdad de trato y no discriminación de las personas LGTBI**: instrumento principal de colaboración territorial de la Ley 4/2023.", [
 "No. La estrategia de inclusión social de personas trans tiene un objeto más concreto.",
 "No. La estrategia general de igualdad de trato es de la Ley 15/2022.",
 "No. El Consejo de participación es un órgano de participación, no una estrategia."])
