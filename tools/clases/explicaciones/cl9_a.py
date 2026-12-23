import json, os
E2 = {}
def e(i, b, precepto, j, ojo=None):
    E2[i] = dict(bloque=b, precepto=precepto, j=j, ojo=ojo)
def q(i, b, precepto, k, reason, w, ojo=None):
    """k = índice de la correcta (0 a 3); w = las 3 incorrectas en el orden en que aparecen."""
    assert len(w) == 3, i
    j = []; it = iter(w)
    for n in range(4):
        if n == k:
            j.append(reason if reason.startswith("Esta es la") else "Es esta. " + reason)
        else:
            j.append(next(it))
    e(i, b, precepto, j, ojo)
AM = "jca-ambito"; OR = "jca-organos"; PA = "jca-partes"; PR = "jca-proceso"
L39 = " Ley 39/2015"; L40 = " Ley 40/2015"

# ---------- Examen 11 · LJCA: ámbito, partes, proceso y ejecución ----------
P = "c09-jcateo-"
q(P+"001", AM, "Art. 1 y art. 3 LJCA", 2, "Los decretos-leyes no los controla este orden: los controla el **Tribunal Constitucional**. Los decretos legislativos sí, en los límites de la delegación (**art. 1.1**).", [
 "No. La actuación de las Administraciones sujeta a Derecho administrativo es justo lo que sí conoce este orden.",
 "No. Las disposiciones generales de rango inferior a la ley sí las conoce este orden.",
 "No. Los decretos legislativos que excedan la delegación sí se pueden impugnar aquí."][:3] if False else [
 "No. La actuación de las Administraciones sujeta a Derecho administrativo es lo que sí conoce este orden.",
 "No. Las disposiciones generales de rango inferior a la ley sí las conoce este orden.",
 "No. Los decretos legislativos que exceden la delegación sí se pueden impugnar aquí."],
 "El **decreto-ley** va al **TC**. El **decreto legislativo** que se pasa de la delegación, al orden contencioso.")
q(P+"002", AM, "Art. 2 LJCA", 1, "Los **elementos reglados** de los actos del Gobierno, sea cual sea su naturaleza (**art. 2.a**).", [
 "No. Del Congreso solo conoce los actos en materia de personal, administración y gestión patrimonial (**art. 1.3**).",
 "No. Los contratos privados se rigen por la jurisdicción civil en sus efectos y extinción (**art. 2.b**).",
 "No. Si en el daño concurren particulares, la competencia no es de este orden (**art. 2.e**)."])
q(P+"003", AM, "Art. 3 LJCA", 0, "Los actos de las **Corporaciones de Derecho público** en ejercicio de funciones públicas sí los conoce este orden (**art. 3**).", [
 "No. Los conflictos de jurisdicción están excluidos (**art. 3.a**).",
 "No. Los conflictos de atribuciones entre órganos de una misma Administración están excluidos (**art. 3.b**).",
 "No. El recurso contencioso-disciplinario militar está excluido (**art. 3.c**)."])
q(P+"004", AM, "Art. 4 LJCA", 0, "Quedan excluidas las cuestiones **constitucionales y penales** (**art. 4.1**). Las civiles y las sociales sí se resuelven aquí.", [
 "No. Las civiles no están excluidas: se pueden resolver a efectos prejudiciales.",
 "No. No están excluidas las civiles, y falta la penal.",
 "No. Ni las civiles están excluidas ni todas las demás: solo constitucionales y penales."],
 "Prejudiciales: **constitucional y penal fuera**; civil, social y administrativa dentro.")
q(P+"005", AM, "Art. 5.3 LJCA", 1, "A las **partes y al Ministerio Fiscal**, por plazo común de **diez días** (**art. 5.3**).", [
 "No. No se da audiencia por separado, sino a la vez, y el plazo es de diez días.",
 "No. El plazo es de diez días, no de cinco.",
 "No. No se da audiencia por separado: es plazo común."])
q(P+"006", PA, "Art. 19.1 LJCA", 2, "**Personas físicas o jurídicas** que ostenten un **derecho o interés legítimo** (**art. 19.1.a**).", [
 "No. Los sindicatos actúan en defensa de intereses colectivos, no en nombre de cada afiliado sin su autorización.",
 "No. Esa autoridad tiene legitimación solo en lo que prevé su propia ley, no es la regla general.",
 "No. La acción popular solo cabe en los casos que expresamente prevea la ley, no en todo proceso."])
q(P+"007", PA, "Art. 19.2 LJCA", 3, "Sí, pero **previa declaración de lesividad** para el interés público (**art. 19.2**).", [
 "No. Sí puede impugnar los actos de otras Administraciones, pero también los suyos con lesividad.",
 "No. La revisión de oficio es una vía distinta, no excluye la lesividad.",
 "No. Los actos nulos de pleno derecho se revisan de oficio, no con lesividad (**art. 106 Ley 39**)."],
 "Lesividad: se usa para **actos anulables favorables** al interesado. Los **nulos** se revisan de oficio.")
q(P+"008", PA, "Art. 20 LJCA", 1, "Los **funcionarios** pueden recurrir cuando actúen en defensa de un **derecho o interés legítimo propio** (**art. 20.a** contrario sensu).", [
 "No. Los órganos de la Administración y sus miembros no pueden impugnar la actividad de su propia Administración (**art. 20.a**).",
 "No. Las entidades de Derecho público no pueden recurrir la actividad de la Administración de la que dependen (**art. 20.c**).",
 "No. Los particulares que obran por delegación o como meros agentes de la Administración no están legitimados (**art. 20.b**)."])
q(P+"009", PA, "Art. 21.1.b LJCA", 2, "Tanto la **Junta** como la **AGE**: es demandada la Administración que dictó el acto y la que aprobó la disposición cuya ilegalidad se alega (**art. 21.1.b**).", [
 "No. No es solo la Junta: la disposición general la aprobó el Gobierno.",
 "No. No es solo la AGE: la Junta dictó el acto impugnado.",
 "No. La ley las considera demandadas a ambas, no a elección del demandante."])
q(P+"010", PA, "Art. 23.1 LJCA", 1, "En **órganos unipersonales** (Juzgados), **podrán** conferir representación a procurador, y la defensa por **abogado** es obligatoria (**art. 23.1**).", [
 "No. El procurador es facultativo en órganos unipersonales, no obligatorio.",
 "No. Es el abogado el obligatorio, no el procurador.",
 "No. La asistencia de abogado es obligatoria, no meramente posible."])
q(P+"011", PA, "Art. 23.1 LJCA", 0, "En **órganos colegiados**, **deberán** conferir representación a procurador y serán asistidas por **abogado** (**art. 23.1**).", [
 "No. Aquí el procurador es obligatorio, no solo posible.",
 "No. El procurador es el obligatorio, y el abogado también.",
 "No. Ambos son obligatorios en órganos colegiados."],
 "**Juzgado** (unipersonal): abogado obligatorio, procurador voluntario. **Sala** (colegiado): los dos obligatorios.")
q(P+"012", PA, "Art. 23.3 LJCA", 3, "Sí, salvo cuando se trate de cuestiones que impliquen **separación de empleados públicos inamovibles** (**art. 23.3**).", [
 "No. Los funcionarios sí pueden comparecer por sí mismos en cuestiones de personal.",
 "No. La excepción no es disciplinaria en general: es la **separación de inamovibles**.",
 "No. La excepción no incluye la adquisición de la condición, solo la separación."],
 "Funcionarios **por sí mismos** en cuestiones de personal, **salvo separación de inamovibles**.")
q(P+"013", PR, "Art. 25.1 LJCA", 1, "Esta es la que NO es recurrible, y por eso es la que hay que marcar. Un acto que **no ha puesto fin a la vía administrativa** no se puede recurrir aún en lo contencioso (**art. 25.1**), salvo que sea de trámite cualificado (**art. 25.1**).", [
 "No. Las disposiciones de carácter general son recurribles (**art. 25.1**).",
 "No. La inactividad de la Administración es recurrible (**art. 25.2**).",
 "No. La vía de hecho es recurrible (**art. 25.2**)."][:0] or [
 "No. Las disposiciones de carácter general son recurribles (**art. 25.1**).",
 "No. La inactividad de la Administración es recurrible (**art. 25.2**).",
 "No. La vía de hecho es recurrible (**art. 25.2**)."])
q(P+"014", PR, "Art. 26.1 LJCA", 0, "Puede impugnar el acto **fundándose en que la disposición general aplicada es ilegal**: es el **recurso indirecto** (**art. 26.1**).", [
 "No. No es obligatorio ir contra la disposición general.",
 "No. No importa que se hubiera desestimado un recurso previo contra la disposición.",
 "No. No es necesario haber recurrido antes la disposición general."])
q(P+"015", PR, "Art. 44.3 LJCA", 1, "**Dos meses** desde que la Junta tuvo conocimiento de la licencia (**art. 44.3**), para requerir al Ayuntamiento.", [
 "No. Un mes es el plazo que tiene el requerido para contestar, no el requirente.",
 "No. Tres meses no es el plazo del requerimiento previo.",
 "No. No es en cualquier momento: el plazo es de dos meses."])
q(P+"016", PR, "Art. 44.2 LJCA", 0, "**Un mes**, y si no contesta, se **entiende rechazado** (**art. 44.2**).", [
 "No. El plazo es de un mes, no de dos.",
 "No. El silencio es de rechazo, no de aceptación.",
 "No. Ni dos meses ni aceptación: es un mes y rechazo."])
q(P+"017", PR, "Art. 45.3 LJCA", 2, "Sí, **salvo que existan terceros interesados** (**art. 45.3**): si no los hay, el actor puede iniciar directamente por demanda.", [
 "No. Sí puede, si no hay terceros interesados.",
 "No. No basta pretender: depende de que no existan terceros interesados.",
 "No. Es al revés: puede iniciar por demanda cuando **no** hay terceros interesados."],
 "**Escrito de interposición** como regla. **Demanda directa** si el acto es presunto o hay recurso de **lesividad** o no hay terceros interesados (art. 45.3).")
q(P+"018", PR, "Art. 45.4 LJCA", 1, "El recurso de **lesividad** se inicia por **demanda** (**art. 45.4**).", [
 "No. La lesividad no se inicia por escrito reducido.",
 "No. No depende de los terceros interesados: siempre es por demanda.",
 "No. La lesividad siempre se inicia por demanda, existan o no terceros."])
q(P+"019", PR, "Art. 46.1 LJCA", 3, "**Dos meses** si el acto es expreso y **seis meses** si es presunto (**art. 46.1**).", [
 "No. El plazo del acto expreso es de dos meses, no uno.",
 "No. Ni un mes ni seis: el expreso es de dos meses.",
 "No. El presunto es de seis meses, no tres."])
q(P+"020", PR, "Art. 46.3 LJCA", 1, "**Veinte días** desde que se inició la actuación en **vía de hecho**, si no hubo requerimiento (**art. 46.3**).", [
 "No. Diez días es el plazo cuando hubo requerimiento previo.",
 "No. No es el plazo general de dos meses.",
 "No. Sí puede interponerlo sin requerimiento previo."])
q(P+"021", PR, "Arts. 30 y 46.3 LJCA", 0, "**Diez días** para atender el requerimiento y **diez días** para recurrir (**arts. 30 y 46.3**).", [
 "No. El plazo para recurrir es de diez días, no de dos meses.",
 "No. La Administración tiene diez días, no veinte.",
 "No. Ni veinte días para atender ni dos meses para recurrir."])
q(P+"022", PR, "Art. 48.3 LJCA", 0, "**Veinte días improrrogables** (**art. 48.3**).", [
 "No. El plazo no es prorrogable.",
 "No. El plazo es de veinte días, no diez.",
 "No. No es de diez días prorrogable."])
q(P+"023", PR, "Art. 50.1 LJCA", 1, "Cuando **remita el expediente** al órgano judicial (**art. 50.1**).", [
 "No. Reclamar el expediente es el **emplazamiento**, no la personación.",
 "No. El traslado de la demanda es posterior.",
 "No. Contestar a la demanda es posterior."],
 "**Reclamar** el expediente = emplazamiento. **Remitirlo** = personación.")
q(P+"024", PR, "Arts. 52 y 54 LJCA", 3, "**Veinte días** para formalizar la demanda y **veinte días** para contestarla (**arts. 52.1 y 54.1**).", [
 "No. La demanda no son quince días, son veinte.",
 "No. Los dos plazos son iguales: veinte.",
 "No. Ambos son de veinte días, no de quince."])
q(P+"025", PR, "Art. 60 LJCA", 3, "El **escrito de interposición** solo cita el acto y pide que se tenga por interpuesto, no se solicita prueba en él (**art. 60.1**).", [
 "No. En la demanda sí se puede solicitar el recibimiento a prueba (**art. 60.1**).",
 "No. En la contestación sí se puede solicitar (**art. 60.1**).",
 "No. En las alegaciones complementarias sí se puede solicitar."])
q(P+"026", PR, "Arts. 74 a 77 LJCA", 3, "El **silencio procesal** no existe como forma de terminación. Sí: **desistimiento, allanamiento, satisfacción extraprocesal, caducidad y conciliación**.", [
 "No. El desistimiento es forma de terminación (**art. 74**).",
 "No. El allanamiento es forma de terminación (**art. 75**).",
 "No. La satisfacción extraprocesal es forma de terminación (**art. 76**)."])
q(P+"027", PR, "Art. 78 y art. 8.2.c LJCA", 3, "La **responsabilidad patrimonial** va por abreviado solo si la cuantía **no excede de 30.050 euros**, no \"cualquiera que sea\" (**arts. 8.2.c y 78.1**).", [
 "No. Las cuestiones de personal van por abreviado (**art. 78.1**).",
 "No. La inadmisión de asilo va por abreviado (**art. 78.1**).",
 "No. El dopaje va por abreviado (**art. 78.1**)."][:0] or [
 "No. Las cuestiones de personal sí se tramitan por abreviado (**art. 78.1.a**).",
 "No. La inadmisión de asilo sí se tramita por abreviado (**art. 78.1.b**).",
 "No. La disciplina deportiva en dopaje sí se tramita por abreviado (**art. 78.1.c**)."])
q(P+"028", PR, "Art. 103.1 LJCA", 0, "Al **Juzgado o Tribunal que conoció en primera o única instancia** (**art. 103.1**).", [
 "No. No es el de recurso, sino el de primera o única instancia.",
 "No. No es el último que conoció el asunto.",
 "No. No corresponde al superior jerárquico."])
q(P+"029", PR, "Art. 104.2 LJCA", 2, "**Dos meses** desde la comunicación de la sentencia al órgano responsable (**art. 104.2**), para instar ejecución forzosa.", [
 "No. Diez días son el plazo para ejecutar sin pago, no para instar la forzosa.",
 "No. Un mes no es el plazo.",
 "No. Tres meses es el plazo cuando se condena al pago de cantidad, no a una obligación de hacer."][:0] or [
 "No. Diez días es el plazo para el cumplimiento voluntario de otras obligaciones, no este.",
 "No. Un mes no es el plazo que fija la ley.",
 "No. Tres meses es el plazo para el pago de cantidad líquida, no para reconocer un grado."],
 "**Pago de cantidad**: tres meses (art. 106). **Hacer algo** (reconocer un grado): dos meses (art. 104.2).")
q(P+"030", PR, "Art. 115.1 LJCA", 0, "**Diez días** (**art. 115.1**) en el procedimiento especial de **derechos fundamentales**.", [
 "No. Quince días no es el plazo.",
 "No. Veinte días no es el plazo.",
 "No. Dos meses es el plazo general, no el de derechos fundamentales."])

# ---------- Exámenes 12 a 14 · Competencias de la jurisdicción (LJCA, arts. 8 a 14) ----------
TXT = {}
def _opt(name):
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'aula', 'pr-%s.json' % name)))
    return {x['n']: x for x in d['qs']}
def cp(name, pref, n, art, razon, ojo=None):
    global TXT
    if name not in TXT: TXT[name] = _opt(name)
    x = TXT[name][n]
    c = x['c']
    nombres = [o.strip().rstrip('.').strip() for o in x['opts']]
    j = []
    for k, o in enumerate(nombres):
        if k == c:
            j.append("Es esta. %s (**%s**)." % (razon.rstrip('.'), art))
        else:
            j.append("No. %s no es el competente aquí: corresponde a %s (**%s**)." % (o[0].upper() + o[1:], nombres[c][0].lower() + nombres[c][1:], art))
    e("c09-%s-%03d" % (name, n), OR, "%s LJCA" % art.replace("art.", "Art.").replace("arts.", "Arts."), j, ojo)

# comp1 · Examen 12
cp("comp1", "", 1, "art. 8.1", "Los **Juzgados** conocen de los actos de las **entidades locales**")
cp("comp1", "", 2, "art. 11.1.a", "La **Audiencia Nacional** conoce de disposiciones y actos de **Ministros y Secretarios de Estado**, y de personal si afecta al nacimiento o extinción de la relación de servicio de funcionarios de carrera")
cp("comp1", "", 3, "art. 10.1.b", "El **TSJ** conoce de las disposiciones generales de **CCAA y entidades locales**")
cp("comp1", "", 4, "art. 11.1.c", "La **Audiencia Nacional** conoce de los convenios entre Administraciones no atribuidos a los TSJ")
cp("comp1", "", 5, "art. 10.1.d", "El **TSJ** conoce de las resoluciones de los **TEAR y TEAL** que ponen fin a la vía económico-administrativa")
cp("comp1", "", 6, "art. 8.6", "Los **Juzgados** autorizan o ratifican medidas sanitarias urgentes que restringen derechos fundamentales")
cp("comp1", "", 7, "art. 12.1.a", "El **Supremo** conoce de actos y disposiciones del **Consejo de Ministros** y Comisiones Delegadas")
cp("comp1", "", 8, "art. 10.1.g", "El **TSJ** conoce de los convenios entre Administraciones cuyas competencias se ejercen en el ámbito de la CA")
cp("comp1", "", 9, "art. 12.1.c", "El **Supremo** conoce de personal, administración y gestión patrimonial del Congreso, Senado, TC, Defensor del Pueblo y Tribunal de Cuentas")
cp("comp1", "", 10, "art. 12.2.b", "El **Supremo** conoce de casación y revisión contra resoluciones del Tribunal de Cuentas")
cp("comp1", "", 11, "art. 9.1.e", "Los **Juzgados Centrales** conocen en primera instancia de la inadmisión de asilo político")
cp("comp1", "", 12, "art. 10.1.l", "El **TSJ** conoce de las resoluciones de los Tribunales Administrativos **Territoriales** de Recursos Contractuales")
cp("comp1", "", 13, "art. 8.4", "Los **Juzgados** conocen de resoluciones en materia de **extranjería** de la Administración periférica del Estado")
cp("comp1", "", 14, "art. 10.1.c", "El **TSJ** conoce de personal, administración y gestión patrimonial de las **Asambleas Legislativas autonómicas** e instituciones análogas")
cp("comp1", "", 15, "art. 8.6", "Los **Juzgados** autorizan la entrada en domicilios cuyo acceso requiera consentimiento del titular")
# comp2 · Examen 13
cp("comp2", "", 1, "art. 11.1.f", "La **Audiencia Nacional** conoce de las resoluciones del **Tribunal Administrativo Central de Recursos Contractuales**")
cp("comp2", "", 2, "art. 10.1.f", "El **TSJ** conoce de actos de **Juntas Electorales Provinciales y de CCAA**")
cp("comp2", "", 3, "art. 10.1.j", "El **TSJ** conoce de actos de los órganos autonómicos de **defensa de la competencia**")
cp("comp2", "", 4, "art. 8.6", "Los **Juzgados** autorizan la entrada e inspección acordada por la CNMC")
cp("comp2", "", 5, "art. 9.1.d", "Los **Juzgados Centrales** conocen de responsabilidad patrimonial de Ministros y Secretarios de Estado hasta **30.050 euros**")
cp("comp2", "", 6, "art. 10.1.a", "El **TSJ** conoce de actos de Entidades locales y CCAA no atribuidos a los Juzgados")
cp("comp2", "", 7, "art. 8.3", "Los **Juzgados** conocen de disposiciones y actos de la **Administración periférica** del Estado y de las CCAA")
cp("comp2", "", 8, "art. 11.1.b", "La **Audiencia Nacional** conoce de actos de Ministros y Secretarios de Estado que **rectifican en vía de recurso** los de otros órganos con competencia nacional")
cp("comp2", "", 9, "art. 8.5", "Los **Juzgados** conocen de actos de las **Juntas Electorales de Zona**")
cp("comp2", "", 10, "art. 11.1.e", "La **Audiencia Nacional** conoce de actos de la Comisión de Vigilancia de Actividades de Financiación del Terrorismo")
cp("comp2", "", 11, "art. 10.1.e", "El **TSJ** conoce de las resoluciones del **TEAC** en tributos cedidos")
cp("comp2", "", 12, "art. 10.1.h", "El **TSJ** conoce de la prohibición o propuesta de modificación de **reuniones**")
cp("comp2", "", 13, "art. 12.1.b", "El **Supremo** conoce de actos del **Consejo General del Poder Judicial**")
cp("comp2", "", 14, "art. 9.1.c", "Los **Juzgados Centrales** conocen de organismos públicos y entidades estatales con competencia en todo el territorio nacional")
cp("comp2", "", 15, "art. 12.2.a", "El **Supremo** conoce del recurso de **casación** y de queja")
# comp3 · Examen 14
cp("comp3", "", 1, "art. 8.6", "Los **Juzgados** autorizan la entrada en domicilios acordada por la **Administración Tributaria**")
cp("comp3", "", 2, "art. 12.3.a", "El **Supremo** conoce de actos de la **Junta Electoral Central**")
cp("comp3", "", 3, "art. 10.1.n", "El **TSJ** conoce de cualquier actuación administrativa no atribuida a otros órganos (cláusula residual)")
cp("comp3", "", 4, "art. 9.1.f", "Los **Juzgados Centrales** conocen de resoluciones en vía de fiscalización del **Tribunal Administrativo del Deporte**")
cp("comp3", "", 5, "art. 11.1.a", "La **Audiencia Nacional** conoce de responsabilidad patrimonial de Ministros y Secretarios de Estado si **excede de 30.050 euros**")
cp("comp3", "", 6, "art. 11.1.a", "La **Audiencia Nacional** conoce de actos de Ministros en personal sobre nacimiento o extinción de la relación de servicio")
cp("comp3", "", 7, "art. 10.1.b", "El **TSJ** conoce de instrumentos de **planeamiento urbanístico** locales (son disposiciones generales)")
cp("comp3", "", 8, "art. 11.1.g", "La **Audiencia Nacional** conoce de actos del **Banco de España, CNMV y FROB**")
cp("comp3", "", 9, "art. 12.1.a", "El **Supremo** conoce de las **Comisiones Delegadas del Gobierno**")
cp("comp3", "", 10, "art. 11.1.f", "La **Audiencia Nacional** conoce del TACRC, salvo contratos de CCAA o entidades locales")
cp("comp3", "", 11, "art. 10.1.d", "El **TSJ** conoce de los **TEAR y TEAL** que ponen fin a la vía económico-administrativa")
cp("comp3", "", 12, "art. 9.1.a", "Los **Juzgados Centrales** conocen de **personal** de Ministros y Secretarios de Estado, salvo nacimiento o extinción de la relación de servicio de carrera")
cp("comp3", "", 13, "art. 10.1.b", "El **TSJ** conoce de las disposiciones generales de las **CCAA**")
cp("comp3", "", 14, "art. 9.1.b y 8.2.b", "Los **Juzgados Centrales** conocen de sanciones de órganos centrales: multa de hasta **60.000 euros** o cese de hasta **seis meses**")
cp("comp3", "", 15, "art. 12.1.b", "El **Supremo** conoce de actos del **Fiscal General del Estado**")
