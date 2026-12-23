from cl10_a import E2, e, q, SE, IA, L40

# ---------- Ejercicio 5 · Colaboración o cooperación ----------
P = "c10-e5-"
def cc(i, prec, colab, texto, ojo=None):
    """colab=True: es técnica de colaboración (opción b); False: cooperación (opción a)."""
    nom = "colaboración" if colab else "cooperación"
    otro = "cooperación" if colab else "colaboración"
    ok = "Es esta. Es **técnica de %s**: %s (**%s**)." % (nom, texto, prec)
    ko = "No. No es técnica de %s: %s es de %s (**%s**)." % (otro, texto, nom, prec)
    e(i, IA, prec + L40, [ko, ok] if colab else [ok, ko], ojo)
cc(P+"001", "art. 142.c", True, "la Plataforma Digital de Colaboración entre las Administraciones")
cc(P+"002", "art. 144.1.d", False, "prestar medios materiales, económicos o personales a otra Administración")
cc(P+"003", "art. 144.1.f", False, "emitir informes **no preceptivos** para que otra Administración exprese su criterio")
cc(P+"004", "art. 142.e", True, "el deber de asistencia y auxilio para atender solicitudes de otras Administraciones")
cc(P+"005", "art. 144.1.b", False, "participar en órganos consultivos de otras Administraciones")
cc(P+"006", "art. 142.a", True, "suministrar información, datos o documentos que otra Administración necesita")
cc(P+"007", "art. 142.b", True, "incluir en un sistema integrado las carpetas ciudadanas")
cc(P+"008", "art. 144.1.c", False, "participar en organismos públicos dependientes de otra Administración")
cc(P+"009", "art. 144.1.e", False, "la cooperación para aplicar de forma coordinada la normativa de una materia")
cc(P+"010", "art. 142.d", True, "crear y mantener sistemas integrados de información administrativa",
 "**Colaboración** (art. 142) = **deber**: dar información, auxilio, plataformas y sistemas comunes. **Cooperación** (art. 144) = **voluntaria**: medios, órganos, informes no preceptivos.")

# ---------- Ejercicio 6 · Órganos de cooperación (respuesta múltiple) ----------
P = "c10-e6-"
q(P+"001", IA, "Art. 146"+L40, [0, 2], ["Es multilateral: reúne al Presidente del Gobierno con los de todas las Comunidades Autónomas (**art. 146.1**).", "Es de ámbito general: no se limita a una materia (**art. 146.1**)."], [
 "No. No es bilateral, porque participan todas las Comunidades Autónomas.",
 "No. No es de ámbito sectorial: no se limita a una materia."],
 "**Conferencia de Presidentes**: multilateral y de ámbito **general**.")
q(P+"002", IA, "Art. 147"+L40, [0, 3], ["Es multilateral: reúne a la AGE y a las Comunidades Autónomas (**art. 147.1**).", "Es de ámbito sectorial determinado: se ocupa de una materia concreta (**art. 147.1**)."], [
 "No. No es bilateral: participan la AGE y todas las Comunidades Autónomas.",
 "No. No es de ámbito general: cada Conferencia Sectorial es de una materia."],
 "**Conferencia Sectorial**: multilateral y de ámbito **sectorial**.")
q(P+"003", IA, "Art. 153"+L40, [1, 2], ["Es bilateral: reúne a la AGE y a una sola Comunidad Autónoma, con igual número de representantes (**art. 153.1**).", "Es de ámbito general: trata los asuntos entre ambas Administraciones (**art. 153**)."], [
 "No. No es multilateral: solo participan dos Administraciones.",
 "No. No es sectorial: no se limita a una materia."],
 "**Comisión Bilateral de Cooperación**: bilateral (AGE y una Comunidad).")
q(P+"004", IA, "Art. 154"+L40, [0, 2], ["Es multilateral: reúne a Administraciones de territorios coincidentes o limítrofes (**art. 154.1**).", "Es de ámbito general: mejora la coordinación de la prestación de servicios en un territorio (**art. 154.1**)."], [
 "No. No es bilateral: participan varias Administraciones.",
 "No. No es de ámbito sectorial: no se limita a una materia."])

# ---------- Supuesto 13 · Acuerdo entre el INAP y la OEPM: convenio intradministrativo ----------
P = "c10-sup13-"
q(P+"001", SE, "Art. 47.1"+L40, 1, "Un **convenio**: acuerdo con efectos jurídicos entre organismos públicos para un fin común (**art. 47.1**).", [
 "No. Un Protocolo General de Actuación solo recoge declaraciones de intención, no efectos jurídicos.",
 "No. No es un contrato: no hay prestación a cambio de precio, sino un fin común.",
 "No. Crear una entidad de derecho público no es lo que se pide."])
q(P+"002", SE, "Art. 47.2.b"+L40, 2, "**Intradministrativo**: lo firman dos organismos de **una misma Administración** (la AGE) (**art. 47.2.b**).", [
 "No. Interadministrativo es entre Administraciones distintas.",
 "No. La ley no tiene la categoría de convenio privado: privado es el firmado con un sujeto privado.",
 "No. El convenio subadministrativo no existe en la ley."])
q(P+"003", SE, "Art. 48.2"+L40, 3, "Sí: en la AGE los convenios los celebran los **Ministros**, y los **presidentes o directores** de los organismos públicos (**art. 48.2**).", [
 "No. También son competentes los presidentes o directores de los organismos.",
 "No. No solo Ministros y Secretarios de Estado.",
 "No. No hace falta autorización del Consejo de Ministros para firmar."])
q(P+"004", SE, "Art. 48.8"+L40, 2, "El **6 de mayo**: los convenios se **perfeccionan** por el consentimiento de las partes (**art. 48.8**).", [
 "No. La inscripción da eficacia, no perfecciona.",
 "No. La publicación no perfecciona el convenio.",
 "No. El día siguiente a la publicación no marca el perfeccionamiento."])
q(P+"005", SE, "Art. 48.8"+L40, 0, "El **13 de mayo**: en la AGE son **eficaces una vez inscritos** en el Registro (**art. 48.8**).", [
 "No. La publicación en el BOE no es la que da eficacia.",
 "No. La firma perfecciona, pero la eficacia llega con la inscripción.",
 "No. No son eficaces en el momento de formalizarse."])
q(P+"006", SE, "Art. 48.8"+L40, 3, "Sí, está dentro de los **5 días hábiles** desde la formalización (**art. 48.8**).", [
 "No. La inscripción sí es necesaria: da eficacia.",
 "No. El plazo es de cinco días hábiles, no tres.",
 "No. El plazo no es de diez días hábiles, es de cinco."])
q(P+"007", SE, "Art. 48.8"+L40, 3, "Sí: se publica en el BOE en **10 días hábiles** desde la formalización (**art. 48.8**).", [
 "No. Sí es obligatoria la publicación en el BOE.",
 "No. El plazo de publicación es de diez días hábiles, no cinco.",
 "No. El plazo no es de tres meses."])
q(P+"008", SE, "Art. 50.1"+L40, 2, "Una **memoria justificativa**: necesidad, oportunidad, impacto económico y carácter no contractual (**art. 50.1**).", [
 "No. No hay audiencia pública previa a la firma.",
 "No. La autorización previa que se exige es la del Ministerio de Hacienda, no la de la IGAE.",
 "No. El Punto de Acceso General no es un trámite previo de los convenios."])
q(P+"009", SE, "Art. 49.h.1.º"+L40, 0, "Sí: **no más de cuatro años**, salvo que una norma prevea un plazo superior (**art. 49.h.1.º**).", [
 "No. La duración sí puede ser superior si la norma lo prevé, así que \"en ningún caso\" es incorrecto.",
 "No. El límite no es de cinco años.",
 "No. El límite no es de dos años."])
q(P+"010", SE, "Art. 49.h.2.º"+L40, 0, "No: la prórroga se acuerda **antes de la finalización** del plazo, y ya habría terminado (**art. 49.h.2.º**).", [
 "No. Una vez finalizado el plazo, ya no se puede prorrogar.",
 "No. Tampoco de tres años: la prórroga máxima es de cuatro, y solo antes de que acabe.",
 "No. No se prorroga salvo oposición: exige acuerdo unánime y antes de acabar."])
q(P+"011", SE, "Art. 53.1"+L40, 2, "No, porque los compromisos (550.000 euros) **no superan 600.000** (**art. 53.1**).", [
 "No. No todos los convenios deben remitirse.",
 "No. El límite no son 300.000 euros, son 600.000.",
 "No. Sí se remiten los que superan 600.000 euros."])
q(P+"012", SE, "Art. 53.1"+L40, 2, "**Tres meses** desde la suscripción (**art. 53.1**).", [
 "No. El plazo no son seis meses.",
 "No. Diez días hábiles es el plazo de otros trámites, no este.",
 "No. Cinco días hábiles es el plazo de inscripción, no el del Tribunal de Cuentas."])
q(P+"013", SE, "Art. 51.2.a"+L40, 1, "Se **extingue**, si no se había prorrogado: es causa de resolución (**art. 51.2.a**).", [
 "No. No hay prórroga automática.",
 "No. No hay prórroga automática de dos años.",
 "No. No hay obligación de publicar la finalización en diez días."])
q(P+"014", SE, "Art. 51.2"+L40, 0, "Esta es la que NO es causa de resolución, y por eso es la que hay que marcar. El acuerdo debe ser **unánime de todos los firmantes**, no unilateral (**art. 51.2.b**).", [
 "No. Sí es causa de resolución: el transcurso del plazo sin prórroga (**art. 51.2.a**).",
 "No. Sí es causa de resolución: el incumplimiento de obligaciones (**art. 51.2.c**).",
 "No. Sí es causa de resolución: la decisión judicial de nulidad (**art. 51.2.d**)."])
q(P+"015", SE, "Disp. adic. 8.ª"+L40, 2, "Se comunica al Registro por el órgano que suscribió el convenio, en **cinco días** desde que ocurra el hecho inscribible (**disp. adic. 8.ª**).", [
 "No. El plazo no es de siete días.",
 "No. No se publica en el BOE una modificación en cinco días.",
 "No. No se publica en el BOE en diez días."][:0] or [
 "No. El plazo de comunicación no es de siete días, es de cinco.",
 "No. La modificación se comunica al Registro, no se publica en el BOE en cinco días.",
 "No. La modificación se comunica al Registro, no se publica en el BOE en diez días."])

# ---------- Supuesto 14 · Coordinación digital: sector público institucional y relaciones interadministrativas ----------
P = "c10-sup14-"
q(P+"001", SE, "Art. 87.3"+L40, 0, "Por **ley**: transformar en **agencia estatal** exige ley (**art. 87.3**).", [
 "No. El real decreto vale en general, pero no si se transforma en agencia.",
 "No. Una orden ministerial no basta para transformar.",
 "No. La IGAE no resuelve transformaciones."])
q(P+"002", SE, "Art. 84.1"+L40, 1, "Las **sociedades mercantiles estatales** (**art. 84.1.c**).", [
 "No. Las universidades públicas transferidas dependen de las Comunidades Autónomas; solo las no transferidas están incluidas.",
 "No. Los órganos constitucionales no son sector público institucional.",
 "No. Los partidos políticos no forman parte del sector público."])
q(P+"003", SE, "Art. 88"+L40, 1, "Están **adscritas a la AGE**, directamente o a través de otro organismo público (**art. 88**).", [
 "No. No todas están adscritas a Hacienda.",
 "No. No solo a una Secretaría de Estado.",
 "No. La adscripción sí afecta al control de eficacia (**art. 85.2**)."])
q(P+"004", SE, "Art. 103.1"+L40, 1, "Se financia **mayoritariamente con ingresos de mercado** (**art. 103.1**).", [
 "No. No se financia solo con transferencias de los Presupuestos.",
 "No. Tiene personalidad jurídica propia.",
 "No. Además de actividades administrativas, ejerce actividades prestacionales o de producción de bienes."])
q(P+"005", SE, "Art. 104"+L40, 1, "Se rigen por el **Derecho privado**, salvo en la formación de la voluntad de sus órganos, el ejercicio de potestades administrativas y lo que la Ley 40 regula para ellas (**art. 104**).", [
 "No. No se rigen siempre exclusivamente por el Derecho administrativo.",
 "No. Cuando ejercen potestades administrativas se aplica el Derecho administrativo.",
 "No. Son entidades con personalidad jurídica propia, no órganos sin ella."])
q(P+"006", SE, "Art. 84.1.e"+L40, 2, "Se integra en el **sector público institucional estatal** (**art. 84.1.e**).", [
 "No. No ejerce potestades públicas con carácter general.",
 "No. No es un organismo autónomo.",
 "No. No es Administración Pública a todos los efectos."])
q(P+"007", SE, "Art. 123.1"+L40, 1, "Mediante **convenio**, publicado en el BOE junto con los estatutos (**art. 123**).", [
 "No. No se crea solo por ley: se crea por convenio, con autorización por ley si participa la AGE.",
 "No. No se crea por orden ministerial.",
 "No. No basta el acuerdo de la Conferencia Sectorial: hace falta convenio."])
q(P+"008", SE, "Art. 85.3"+L40, 1, "Por el **Ministerio de Hacienda, a través de la IGAE** (**art. 85.3**).", [
 "No. El Tribunal de Cuentas fiscaliza externamente, no es la supervisión continua.",
 "No. El Consejo de Estado no supervisa estas entidades.",
 "No. El Ministerio de adscripción ejerce el control de eficacia, no la supervisión continua."])
q(P+"009", SE, "Art. 85.3"+L40, 1, "Comprueba que **subsisten las circunstancias** que justificaron su creación y su **sostenibilidad financiera** (**art. 85.3**).", [
 "No. No se limita a la legalidad de los contratos.",
 "No. No se limita al cumplimiento de objetivos presupuestarios.",
 "No. No se trata de ajustarse a las decisiones de las Conferencias Sectoriales."])
q(P+"010", SE, "Art. 87.2"+L40, 2, "La transformación se hace **conservando su personalidad jurídica** (**art. 87.2**).", [
 "No. No supone la extinción de su personalidad.",
 "No. No altera las condiciones financieras de las obligaciones asumidas (**art. 87.2**).",
 "No. No exige ley orgánica."])
q(P+"011", IA, "Art. 142.a"+L40, 0, "El **suministro de información** es una técnica de **colaboración** (**art. 142.a**).", [
 "No. Participar en órganos consultivos de otra Administración es técnica de cooperación (**art. 144.1.b**).",
 "No. La delegación no es técnica de colaboración ni es obligatoria.",
 "No. Los informes no preceptivos son técnica de cooperación (**art. 144.1.f**)."])
q(P+"012", IA, "Art. 140.1"+L40, 1, "**Lealtad institucional** (**art. 140.1.a**).", [
 "No. Supremacía de la AGE no es un principio: la ley habla de coordinación.",
 "No. La dependencia jerárquica no rige entre Administraciones distintas.",
 "No. La unidad orgánica no es un principio del art. 140."])
q(P+"013", IA, "Art. 141.2"+L40, 3, "Debe facilitarla, salvo que **no esté facultada**, no tenga medios o cause **perjuicio grave** a sus intereses (**art. 141.2**).", [
 "No. No puede negarse siempre.",
 "No. No hace falta una ley para proporcionar información.",
 "No. No se dirige al Consejo de Ministros."])
q(P+"014", IA, "Art. 147.1"+L40, 0, "Es un órgano de **cooperación multilateral** y de **ámbito sectorial** (**art. 147.1**).", [
 "No. No es una entidad con personalidad jurídica propia.",
 "No. No depende jerárquicamente del Ministerio: la preside el Ministro, pero reúne a las Comunidades.",
 "No. No es solo consultiva: puede adoptar acuerdos."])
q(P+"015", IA, "Art. 151.2"+L40, 1, "**Acuerdos**: expresan un compromiso de actuación y son de **obligado cumplimiento** (**art. 151.2.a**).", [
 "No. Las recomendaciones no son obligatorias.",
 "No. Los dictámenes no son una forma de decisión de la Conferencia Sectorial.",
 "No. Las instrucciones no son una forma de decisión de la Conferencia Sectorial."][:0] or [
 "No. Las recomendaciones expresan una opinión y no obligan (**art. 151.2.b**).",
 "No. Los dictámenes no son una forma de decisión de la Conferencia Sectorial.",
 "No. Las instrucciones no son una forma de decisión de la Conferencia Sectorial."])
