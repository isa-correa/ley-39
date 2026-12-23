from cl11_a import E2, e, q, vf, SO, LO3, LO1, L39, RDL, L15, L4, L3

# ---------- Ejercicio 11 · Igualdad en números: plazos, porcentajes y periodicidades ----------
import json as _json, os as _os
_AULA = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "aula", "pr-i5.json")))["qs"]
def nq(n, precepto, reason, notes=None, ojo=None):
    qq = _AULA[n-1]; k = qq["c"]; notes = notes or {}
    j = []
    for x, o in enumerate(qq["opts"]):
        o = o.strip()
        if x == k:
            j.append("Es esta. **" + o.rstrip(".") + "**: " + reason)
        else:
            j.append("No. " + notes.get(x, "\u00ab" + o.rstrip(".") + "\u00bb no es lo que fija la norma en este punto") + ".")
    e("c11-i5-%03d" % n, SO, precepto, j, ojo)
nq(1, "Art. 17"+LO3, "el Gobierno aprueba el Plan Estratégico de Igualdad de Oportunidades \"periódicamente\" (**art. 17**), sin fijar plazo", {0:"No es anual: la ley no fija esa periodicidad", 1:"No es cuatrienal: ese plazo es el de las estrategias de la Ley 15/2022 y de la Ley 4/2023", 2:"Al inicio de cada legislatura se aprueba el Plan de la AGE (**art. 64**), no este Plan Estratégico"}, "**Plan Estratégico** (art. 17): periódicamente. **Plan de la AGE** (art. 64): al inicio de cada legislatura.")
nq(2, "Art. 60.1"+LO3, "preferencia durante un año en los cursos de formación tras reincorporarse (**art. 60.1**)")
nq(3, "Art. 60.2"+LO3, "se reserva al menos un 40 % de las plazas a empleadas públicas para facilitar su acceso a puestos directivos (**art. 60.2**)")
nq(4, "Art. 64"+LO3, "el Plan de la AGE se aprueba al inicio de cada legislatura (**art. 64**)", {3:"\"Periódicamente\" es la fórmula del Plan Estratégico de Igualdad de Oportunidades (**art. 17**), no la del Plan de la AGE"})
nq(5, "Art. 64"+LO3, "el Consejo de Ministros evalúa el Plan de la AGE anualmente (**art. 64**)")
nq(6, "Art. 21.3"+LO1, "bonificación del 100 % de las cuotas empresariales a la Seguridad Social por contingencias comunes (**art. 21.3**)")
nq(7, "Macroencuesta"+LO1, "la Macroencuesta de violencia contra la mujer se realiza con periodicidad mínima trienal")
nq(8, "Art. 26.1.a"+L39, "en el Grado I (dependencia moderada) la ayuda se necesita al menos una vez al día (**art. 26.1.a**)", {0:"\"Varias\" veces al día es la gran dependencia (**art. 26.1.c**)", 1:"\"Dos o tres veces\" es la dependencia severa (**art. 26.1.b**)"})
nq(9, "Art. 26.1.b"+L39, "en el Grado II (dependencia severa) la ayuda se necesita dos o tres veces al día (**art. 26.1.b**)", {0:"\"Varias\" veces al día es la gran dependencia (**art. 26.1.c**)", 2:"\"Al menos una vez al día\" es la dependencia moderada (**art. 26.1.a**)"})
nq(10, "Art. 26.1.c"+L39, "en el Grado III (gran dependencia) la ayuda se necesita varias veces al día, con apoyo indispensable y continuo (**art. 26.1.c**)", {1:"\"Dos o tres veces\" es la dependencia severa (**art. 26.1.b**)", 2:"\"Al menos una vez al día\" es la dependencia moderada (**art. 26.1.a**)"}, "Grados: **I** = 1 vez al día · **II** = 2 o 3 veces · **III** = varias veces y apoyo continuo.")
nq(11, "Art. 4.2"+RDL, "tienen la consideración de personas con discapacidad quienes tengan reconocido un grado igual o superior al 33 % (**art. 4.2**)", {0:"El 75 % no es el umbral general", 1:"El 40 % no es el umbral general", 3:"El 40 % no es el umbral general"})
nq(12, "Art. 43.2"+RDL, "la plantilla de los centros especiales de empleo la forman al menos un 70 % de personas con discapacidad (**art. 43.2**)")
nq(13, "Art. 42.1"+RDL, "la cuota de reserva es del 2 % para empresas de 50 o más trabajadores (**art. 42.1**)", {2:"Sí existe obligación: la reserva del 2 % (**art. 42.1**)"})
nq(14, "Art. 35"+L15, "la Estrategia estatal tiene carácter cuatrienal (**Ley 15/2022**)")
nq(15, "Ley 4/2023", "el Consejo presenta una memoria semestral (cada seis meses) sobre su actividad")
nq(16, "Ley 4/2023", "la Estrategia estatal LGTBI tiene carácter cuatrienal (**Ley 4/2023**)")
nq(17, "Art. 43"+L4, "desde los 16 años la persona puede pedir por sí misma la rectificación (**art. 43.1**)", None, "De **14 a 16**: con sus representantes legales. **Desde 16**: por sí misma.")
nq(18, "Art. 44.8"+L4, "la persona encargada del Registro cita a la segunda comparecencia en el plazo máximo de tres meses desde la primera (**art. 44.8**)", {0:"Sí viene establecido: tres meses (**art. 44.8**)", 1:"Un mes es el plazo para resolver tras la segunda comparecencia (**art. 44.9**), no para citarla"})
nq(19, "Art. 44.9"+L4, "se resuelve en el plazo de un mes desde la fecha de la segunda comparecencia (**art. 44.9**)", {1:"Tres meses es el plazo para citar a la segunda comparecencia, no para resolver", 2:"Tres meses desde la primera comparecencia es el plazo para la segunda cita (**art. 44.8**), no para resolver"})
nq(20, "Art. 78"+L4, "el plazo máximo para notificar la resolución del procedimiento sancionador es de seis meses (**art. 78**)")
nq(21, L3, "el procedimiento de urgencia de revisión del grado de discapacidad en ELA y similares se resuelve en tres meses (**Ley 3/2024**)")
nq(22, L3, "la calificación y revisión del grado de dependencia y de las prestaciones en ELA y similares se resuelve en tres meses (**Ley 3/2024**)")

# ---------- Supuesto 15 · Igualdad de trato en una Subdirección General ----------
P = "c11-sup15-"
q(P+"001", "Art. 3"+LO3, 1, "**Ausencia de toda discriminación directa o indirecta** por razón de sexo (**art. 3**).", [
 "No. La igualdad no es tratar siempre de forma idéntica: permite acciones positivas.",
 "No. La ley permite las acciones positivas (**art. 11**).",
 "No. No se limita a la igualdad formal: busca la igualdad real y efectiva."])
q(P+"002", "Art. 8"+LO3, 2, "**Discriminación directa**: todo trato desfavorable a las mujeres relacionado con el embarazo o la maternidad lo es (**art. 8**).", [
 "No. El acoso por razón de sexo es un comportamiento que ataca la dignidad (**art. 7.2**).",
 "No. La indirecta exige una disposición aparentemente neutra (**art. 6.2**).",
 "No. \"Acoso\" a secas no es el concepto de esta ley para el trato por maternidad."])
q(P+"003", "Art. 7.1"+LO3, 1, "**Acoso sexual**: comentarios de naturaleza sexual que crean un entorno intimidatorio y ofensivo (**art. 7.1**).", [
 "No. El acoso por razón de sexo no es de naturaleza sexual, sino por el sexo (**art. 7.2**).",
 "No. La discriminación indirecta es una disposición neutra que perjudica.",
 "No. La acción positiva es una medida a favor de un colectivo, no una conducta ofensiva."])
q(P+"004", "Disp. adic. 1.ª"+LO3, 1, "**6 mujeres y 4 hombres**: composición equilibrada es que cada sexo no pase del **60 %** ni baje del **40 %**.", [
 "No. 8 y 2 es un 80 % de un sexo.",
 "No. 7 y 3 es un 70 % de un sexo, por encima del 60 %.",
 "No. 9 y 1 es un 90 % de un sexo."],
 "Presencia equilibrada: **entre el 40 % y el 60 %** de cada sexo.")
q(P+"005", "Art. 19"+LO3, 2, "Debe incorporarse el **informe de impacto de género** en los proyectos de disposiciones generales que van al Consejo de Ministros (**art. 19**).", [
 "No. Sí debe analizarse el impacto de género.",
 "No. No es solo para leyes orgánicas: abarca proyectos de disposiciones generales y planes relevantes.",
 "No. No depende de que afecte solo a mujeres."])
q(P+"006", "LO 3/2007", 2, "Las **Unidades de Igualdad** de cada Ministerio: recaban estadísticas y asesoran a los órganos del departamento.", [
 "No. No son los Observatorios.",
 "No. La Comisión Interministerial coordina entre ministerios, no dentro de cada uno.",
 "No. El Consejo de Participación de la Mujer es un órgano de asesoramiento y participación."][:0] or [
 "No. Un Observatorio no recaba las estadísticas internas de un Ministerio.",
 "No. La Comisión Interministerial coordina entre ministerios, no dentro de cada uno.",
 "No. El Consejo de Participación de la Mujer es un órgano de asesoramiento y participación."])
q(P+"007", "Art. 24"+LO1, 1, "Tiene derecho a la **reducción o reordenación de su tiempo de trabajo**, movilidad y excedencia (**art. 24**).", [
 "No. Sí tiene derechos específicos como funcionaria.",
 "No. No solo la excedencia: también reducción, reordenación y movilidad.",
 "No. No solo la movilidad: también reducción, reordenación y excedencia."])
q(P+"008", "Art. 25"+LO1, 2, "Se consideran **justificadas** en los términos que fije la legislación específica (**art. 25**).", [
 "No. No son faltas injustificadas.",
 "No. No hace falta sentencia condenatoria.",
 "No. No suponen la suspensión automática de funciones."])
q(P+"009", "Art. 23"+LO1, 1, "La **orden de protección** o una resolución judicial que acuerde una medida cautelar a favor de la víctima (**art. 23**).", [
 "No. No hace falta una sentencia firme: bastan la orden de protección o el informe del Ministerio Fiscal.",
 "No. El informe médico por sí solo no es el título de acreditación.",
 "No. La denuncia por sí sola no basta para acreditar."])
q(P+"010", "Ley 15/2022", 2, "**Discriminación múltiple**: la persona es discriminada de manera simultánea o consecutiva por dos o más causas de la ley (**art. 6.3.a**).", [
 "No. La discriminación por asociación es por la relación con otra persona.",
 "No. La indirecta es una disposición aparentemente neutra que perjudica.",
 "No. La discriminación por error es una apreciación equivocada de una característica."])
q(P+"011", "Art. 6"+L15, 1, "En la **interseccional**, varias causas concurren o **interactúan** y generan una forma específica de discriminación (**art. 6.3.b**).", [
 "No. La interseccional también concurre con varias causas, no una sola.",
 "No. La múltiple no exige tres causas: bastan dos.",
 "No. No son idénticas: en la múltiple las causas se suman (simultáneas o consecutivas), en la interseccional interactúan y crean una forma específica de discriminación."][:0] or [
 "No. La interseccional tampoco tiene una sola causa: concurren o interactúan varias (**art. 6.3.b**).",
 "No. La múltiple no exige tres causas: bastan dos o más (**art. 6.3.a**).",
 "No. No son idénticas: en la múltiple las causas se suman (simultáneas o consecutivas), en la interseccional interactúan y crean una forma específica de discriminación."])
q(P+"012", "Art. 2.l"+RDL, 1, "**Diseño universal**: concebir los entornos desde el origen para que los usen todas las personas, sin adaptaciones ni diseño especializado (**art. 2.l**).", [
 "No. La normalización es poder acceder a los mismos lugares y servicios que cualquier persona.",
 "No. La accesibilidad universal es la condición que deben cumplir los entornos, no la forma de concebirlos desde el origen.",
 "No. La acción positiva es una medida para compensar desventajas."],
 "**Diseño universal** = se piensa para todos **desde el principio**. **Accesibilidad universal** = la **condición** que debe cumplirse.")
q(P+"013", "Art. 26.1.a"+L39, 0, "**Grado I, dependencia moderada**: ayuda para varias actividades básicas **al menos una vez al día** (**art. 26.1.a**).", [
 "No. El Grado II es dos o tres veces al día.",
 "No. El Grado III es varias veces al día con apoyo continuo.",
 "No. El Grado III+ es dependencia extrema, de la Ley 3/2024."])
q(P+"014", "Art. 22"+L39, 1, "El **servicio de teleasistencia** (**art. 22**) forma parte del catálogo de servicios.", [
 "No. La asistencia jurídica gratuita no es un servicio del catálogo de dependencia.",
 "No. El empleo protegido es de la normativa de discapacidad.",
 "No. La mediación familiar no es un servicio del catálogo de dependencia."])
q(P+"015", L3, 1, "Con carácter general, **tres meses** desde la solicitud (**Ley 3/2024**).", [
 "No. El plazo máximo no es de seis meses, sino de tres.",
 "No. No solo se inicia de oficio: también a solicitud.",
 "No. Sí establece especialidades: reduce los plazos."])

# ---------- Supuesto 16 · Igualdad de oportunidades en la Subdelegación de Zamora ----------
P = "c11-sup16-"
q(P+"001", "Art. 51"+LO3, 3, "Esta es la que NO constituye un criterio de actuación, y por eso es la que hay que marcar. La ley pide **presencia equilibrada** (entre el 40 % y el 60 %), no una representación del 50 % de cada sexo en todos los órganos (**art. 51.d**).", [
 "No. Sí es criterio: facilitar la conciliación de la vida personal, familiar y laboral (**art. 51.b**).",
 "No. Sí es criterio: fomentar la formación en igualdad (**art. 51.c**).",
 "No. Sí es criterio: promover la presencia equilibrada en los órganos de selección y valoración (**art. 51.d**)."])
q(P+"002", "Art. 53"+LO3, 0, "La LO 3/2007 exige composición equilibrada en la **representación de la AGE en las comisiones de valoración de méritos** (**art. 53**).", [
 "No. No se limita a los tribunales de oposiciones: alcanza a las comisiones de valoración.",
 "No. No solo a los órganos colegiados.",
 "No. Sí es aplicable a los organismos públicos vinculados o dependientes de la AGE."])
q(P+"003", "Art. 11"+LO3, 1, "Puede constituir una **medida de acción positiva**: corregir desigualdades de hecho es lo que permite el **art. 11**.", [
 "No. No está prohibida: no es discriminación directa si es razonable y proporcionada.",
 "No. No exige ley orgánica.",
 "No. No exige acuerdo del Consejo de Ministros."])
q(P+"004", "Art. 17"+LO1, 1, "Tienen garantizados los derechos de la ley **sin discriminación**, con independencia de su origen, religión o cualquier otra condición (**art. 17.1**).", [
 "No. No hace falta sentencia condenatoria.",
 "No. No depende de la falta de ingresos.",
 "No. No exige residencia previa de cinco años."])
q(P+"005", "Art. 24"+LO1, 0, "La **excedencia** por razón de violencia de género, junto con la reducción o reordenación del tiempo de trabajo y la movilidad (**art. 24**).", [
 "No. No se pierde la condición de funcionaria.",
 "No. La jubilación anticipada no es un derecho de esta ley.",
 "No. La suspensión del contrato es de las trabajadoras, no de las funcionarias."])
q(P+"006", "Art. 20"+LO1, 0, "**Asistencia jurídica gratuita** para las víctimas que acrediten insuficiencia de recursos para litigar, según la Ley 1/1996 (**art. 20**).", [
 "No. No es solo asesoramiento privado.",
 "No. No se limita a la violencia física.",
 "No. No exige discapacidad reconocida."])
q(P+"007", "Art. 2"+L15, 0, "La denegación injustificada de **ajustes razonables** es **discriminación directa**.", [
 "No. No es indirecta: aquí se niega expresamente el ajuste.",
 "No. Sí se considera discriminatorio.",
 "No. No es acoso: es la propia negativa a hacer el ajuste razonable."])
q(P+"008", "Art. 6"+L15, 0, "**Discriminación por error**: se atribuye erróneamente una característica que la persona no tiene.", [
 "No. La múltiple concurre por varias causas.",
 "No. La indirecta es una disposición neutra que perjudica.",
 "No. La acción positiva es una medida a favor de un colectivo."][:0] or [
 "No. La múltiple concurre por varias causas a la vez.",
 "No. La indirecta es una disposición aparentemente neutra que perjudica.",
 "No. La acción positiva es una medida a favor de un colectivo."])
q(P+"009", "Art. 2.k"+RDL, 1, "**Accesibilidad universal**: entornos, procesos, bienes y servicios comprensibles y utilizables por todas las personas, de forma autónoma y natural (**art. 2.k**).", [
 "No. No se limita a barreras arquitectónicas.",
 "No. No se aplica solo a edificios públicos.",
 "No. No afecta solo a personas con discapacidad reconocida."])
q(P+"010", "Ley 15/2022", 1, "**Proteger y promover la igualdad de trato y la no discriminación**: es la función de la Autoridad Independiente.", [
 "No. La formación en igualdad de género es de otros organismos.",
 "No. La atención a víctimas de LGTBIfobia es de otros servicios.",
 "No. El impulso de las políticas LGTBI es de otros órganos."][:0] or [
 "No. Informar y sensibilizar en igualdad de género es de otros organismos.",
 "No. La atención a víctimas de violencia por LGTBIfobia es de otros servicios.",
 "No. El impulso de las políticas para el colectivo LGTBI es de otros órganos."])
q(P+"011", "Art. 44"+L4, 2, "La resolución la dicta la **persona encargada de la Oficina del Registro Civil** en la que se presentó la solicitud (**art. 44**).", [
 "No. No resuelve el Ministerio de Igualdad.",
 "No. No resuelve la Autoridad Independiente.",
 "No. No resuelve la Secretaría de Estado de Justicia."][:0] or [
 "No. El Ministerio de Igualdad no resuelve el procedimiento.",
 "No. La Autoridad Independiente no resuelve el procedimiento.",
 "No. La Secretaría de Estado de Justicia no resuelve en primera instancia."])
q(P+"012", "Ley 4/2023", 1, "La rectificación permite **ejercer los derechos inherentes a la nueva condición**.", [
 "No. No solo permite cambiar el nombre: afecta a la mención del sexo.",
 "No. Sí tiene efectos constitutivos: la persona pasa a la nueva condición.",
 "No. No solo tiene efectos frente a la Administración."][:0] or [
 "No. No solo permite cambiar el nombre: modifica la mención registral del sexo.",
 "No. Sí tiene efectos constitutivos: la persona ejerce los derechos de su nueva condición.",
 "No. No solo tiene efectos ante la Administración, sino en general."])
q(P+"013", "Ley 4/2023", 2, "Desde la **inscripción de la rectificación en el Registro Civil**.", [
 "No. No desde que presenta la solicitud.",
 "No. No basta la resolución: hace falta inscribirla.",
 "No. No hay que esperar seis meses."])
q(P+"014", L3, 1, "La revisión del grado de discapacidad solicitada por una persona incluida en la ley debe resolverse en **tres meses**.", [
 "No. Sí puede solicitarse a instancia de la persona interesada.",
 "No. El procedimiento de dependencia no tiene un plazo de un año: son tres meses.",
 "No. La ley no se aplica solo a quien ya tiene Grado III."])
q(P+"015", L3, 3, "Puede dar lugar al **Grado III+ de dependencia extrema** (**Ley 3/2024**).", [
 "No. El Grado I no encaja con una dependencia completa.",
 "No. El Grado II tampoco encaja con una dependencia completa.",
 "No. El Grado III ya lo tiene reconocido: lo nuevo es el III+."])
