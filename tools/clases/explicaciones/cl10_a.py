E2 = {}
def e(i, b, precepto, j, ojo=None):
    E2[i] = dict(bloque=b, precepto=precepto, j=j, ojo=ojo)
SE = "sector"; IA = "interadministrativas"
L40 = " Ley 40/2015"
def q(i, b, precepto, k, reason, w, ojo=None):
    """k = índice (o lista de índices) de la correcta; w = las incorrectas en el orden en que aparecen."""
    ks = k if isinstance(k, list) else [k]
    n = len(w) + len(ks)
    j = []; it = iter(w)
    for x in range(n):
        if x in ks:
            r = reason[ks.index(x)] if isinstance(reason, list) else reason
            j.append(r if r.startswith("Esta es la") else "Es esta. " + r)
        else:
            j.append(next(it))
    e(i, b, precepto, j, ojo)

# ---------- Ejercicio 1 · Convenios entre Administraciones (Ley 40/2015, arts. 47 a 53) ----------
P = "c10-e1-"
q(P+"001", SE, "Art. 47.2"+L40, 1, "Esta es la incorrecta, y por eso es la que hay que marcar. Lo firmado entre **dos o más Administraciones distintas** es un convenio **interadministrativo**, no intradministrativo (**art. 47.2.a**).", [
 "No. Es correcta: son intradministrativos los de organismos y entidades de una misma Administración (**art. 47.2.b**)."],
 "**Inter** = entre **distintas** Administraciones. **Intra** = dentro de **la misma**.")
q(P+"002", SE, "Art. 47.1"+L40, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. Los convenios **no podrán** tener por objeto prestaciones propias de los contratos: si las tienen, se rigen por la **legislación de contratos** (**art. 47.1**).", [
 "No. Es correcta: los Protocolos Generales de Actuación no son convenios (**art. 47.1**)."])
q(P+"003", SE, "Art. 48.2"+L40, 1, "En una **entidad pública empresarial** celebra convenios su **presidente o director** (**art. 48.2**).", [
 "No. En un organismo autónomo firma su presidente o director, no el Ministro de adscripción (**art. 48.2**)."])
q(P+"004", SE, "Art. 48.8"+L40, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. Los convenios se **perfeccionan** por el **consentimiento de las partes**; la inscripción en el Registro los hace **eficaces** (**art. 48.8**).", [
 "No. Es correcta: los convenios de la AGE son eficaces una vez inscritos (**art. 48.8**)."],
 "**Perfeccionar** = consentimiento (la firma). **Eficaz** = inscripción en el Registro (AGE).")
q(P+"005", SE, "Art. 48.8"+L40, 1, "Inscripción en **5 días hábiles** desde la formalización (**art. 48.8**).", [
 "No. La publicación en el BOE no es facultativa: es **obligatoria**, en 10 días hábiles (**art. 48.8**)."],
 "AGE: **inscribir** en 5 días hábiles, **publicar** en el BOE en 10 días hábiles.")
q(P+"006", SE, "Art. 50.1"+L40, 0, "Es **preceptiva** una **memoria justificativa**: necesidad, oportunidad, impacto económico y carácter no contractual (**art. 50.1**).", [
 "No. La autorización previa de Hacienda no es solo para prorrogar: también para firmar, modificar y resolver por mutuo acuerdo (**art. 50.2.c**)."])
q(P+"007", SE, "Art. 50.2"+L40, 1, "Esta es la incorrecta, y por eso es la que hay que marcar. Además del informe jurídico se exige la **autorización previa del Ministerio de Hacienda** (**art. 50.2.c**), no del Ministerio de la Presidencia.", [
 "No. Es correcta: los informes preceptivos se emiten en siete días hábiles y antes del perfeccionamiento (**art. 50.2.b**)."])
q(P+"008", SE, "Art. 49.h"+L40, 1, "La **prórroga** debe **comunicarse al Registro Electrónico estatal** (**art. 49.h.2.º**).", [
 "No. La duración **no podrá ser superior a cuatro años**, salvo previsión normativa (**art. 49.h.1.º**)."])
q(P+"009", SE, "Art. 49.h"+L40, 0, "Esta es la incorrecta, y por eso es la que hay que marcar. La prórroga se acuerda **unánimemente**, no unilateralmente (**art. 49.h.2.º**).", [
 "No. Es correcta: se extinguen por cumplimiento o por causa de resolución (**art. 51.1**)."])
q(P+"010", SE, "Art. 51.2"+L40, 1, "Esta es la incorrecta, y por eso es la que hay que marcar. La causa es la decisión **judicial** declaratoria de **nulidad**, no una decisión administrativa de anulabilidad (**art. 51.2.d**).", [
 "No. Es correcta: el transcurso del plazo sin prórroga es causa de resolución (**art. 51.2.a**)."])
q(P+"011", SE, "Art. 53.1"+L40, 1, "Los convenios **sin compromisos económicos** no hay que remitirlos al Tribunal de Cuentas (**art. 53.1**).", [
 "No. Se remiten al **Tribunal de Cuentas**, no a la IGAE, los que superan 600.000 euros (**art. 53.1**)."],
 "Tribunal de Cuentas: más de **600.000 euros**, en **tres meses** desde la firma.")
q(P+"012", SE, "Disp. adic. 8.ª"+L40, 1, "El Registro depende de la **Secretaría de Estado de Administraciones Públicas** (hoy Política Territorial).", [
 "No. El plazo de comunicación es de **cinco días hábiles**, no diez (**art. 48.8**, **art. 49.h**)."])

# ---------- Ejercicio 2 · Sector público institucional: quién es quién ----------
P = "c10-e2-"
q(P+"001", SE, "Art. 88"+L40, 2, "Los **organismos públicos** (autónomos, entidades públicas empresariales y agencias): son los creados para realizar actividades administrativas, de fomento, prestación o gestión de servicios (**art. 88**).", [
 "No. Los organismos autónomos son solo un tipo de organismo público (**art. 98**).",
 "No. Las agencias estatales son solo un tipo de organismo público (**art. 108 bis**).",
 "No. La sociedad mercantil estatal no es entidad de derecho público."])
q(P+"002", SE, "Art. 109"+L40, 1, "Las **autoridades administrativas independientes**: regulan o supervisan sectores con independencia funcional (**art. 109.1**).", [
 "No. Las agencias estatales ejecutan programas públicos, no supervisan sectores con independencia.",
 "No. Las sociedades mercantiles son entidades privadas con control estatal.",
 "No. Los consorcios sirven para fines comunes de varias entidades."])
q(P+"003", SE, "Art. 103"+L40, 3, "La **entidad pública empresarial**: se financia con **ingresos de mercado** y combina potestades con actividades prestacionales (**art. 103.1**).", [
 "No. Los organismos autónomos no se definen por ingresos de mercado.",
 "No. Las agencias estatales no se definen por ingresos de mercado.",
 "No. Las autoridades administrativas independientes supervisan sectores, no se financian con mercado."])
q(P+"004", SE, "Art. 118"+L40, 3, "Los **consorcios**: entidades de derecho público creadas por varias Administraciones o entidades para fines de interés común (**art. 118**).", [
 "No. Las agencias estatales las crea el Gobierno para programas de políticas públicas.",
 "No. Las autoridades administrativas independientes supervisan sectores.",
 "No. Los organismos autónomos dependen de una sola Administración."])
q(P+"005", SE, "Art. 98.1"+L40, 2, "Los **organismos autónomos**: actividades propias de la Administración, de fomento, prestación, gestión de servicios o producción de bienes (**art. 98.1**).", [
 "No. Las agencias estatales ejercen potestades con autonomía para ejecutar programas públicos.",
 "No. Las autoridades administrativas independientes supervisan sectores.",
 "No. Los consorcios los forman varias entidades."])
q(P+"006", SE, "Art. 128.2"+L40, 3, "La **fundación estatal**: actividades **sin ánimo de lucro** de interés general (**art. 128.2**).", [
 "No. Las agencias estatales son entidades de derecho público con potestades.",
 "No. Las autoridades administrativas independientes supervisan sectores.",
 "No. Los fondos sin personalidad jurídica no desarrollan actividades, son masas de bienes."])
q(P+"007", SE, "Art. 136"+L40, 2, "Los **fondos sin personalidad jurídica**: masa de bienes creada por ley y adscrita a la AGE (**art. 137.1**).", [
 "No. Las agencias estatales sí tienen personalidad jurídica.",
 "No. Las autoridades administrativas independientes sí tienen personalidad jurídica.",
 "No. La fundación estatal sí tiene personalidad jurídica."])
q(P+"008", SE, "Art. 108 bis"+L40, 0, "Las **agencias estatales**: las crea el **Gobierno** para ejecutar programas de políticas públicas, con autonomía funcional y control de resultados (**art. 108 bis**).", [
 "No. Las autoridades administrativas independientes supervisan sectores, no ejecutan políticas del Gobierno.",
 "No. Los organismos autónomos no tienen el contrato de gestión de las agencias.",
 "No. La fundación estatal no ejerce potestades administrativas."])
q(P+"009", SE, "Art. 111"+L40, 2, "Las **sociedades mercantiles estatales**: sociedades en que la participación directa de la AGE o del sector público estatal es **superior al 50 %** (**art. 111.1**).", [
 "No. Las agencias estatales son entidades de derecho público.",
 "No. Las autoridades administrativas independientes son entidades de derecho público.",
 "No. Los consorcios son entidades de derecho público."])
q(P+"010", SE, "Art. 84.1.g"+L40, 2, "La **universidad pública no transferida**: depende directamente del Estado y forma parte del sector público estatal (**art. 84.1.g**).", [
 "No. Las autoridades administrativas independientes supervisan sectores económicos.",
 "No. Los fondos sin personalidad jurídica son masas de bienes.",
 "No. La fundación estatal no es una institución de educación superior."])

# ---------- Ejercicio 3 · Sector público institucional: ¿cómo se hace? ----------
P = "c10-e3-"
q(P+"001", SE, "Art. 114"+L40, 1, "**Acuerdo del Consejo de Ministros**, que autoriza la creación de la sociedad mercantil estatal (**art. 114.1**).", [
 "No. No hace falta una ley para crear una sociedad mercantil estatal.",
 "No. No hace falta un real decreto: basta el acuerdo del Consejo de Ministros.",
 "No. El convenio es la forma de crear consorcios, no sociedades."])
q(P+"002", SE, "Art. 87.3"+L40, 2, "**Real Decreto**: las transformaciones se hacen por real decreto, aunque modifiquen la ley de creación (**art. 87.3**).", [
 "No. La ley solo se exige si se transforma en **agencia estatal** (**art. 87.3**).",
 "No. Un acuerdo del Consejo de Ministros no basta para transformar.",
 "No. El convenio no sirve para transformar entidades."])
q(P+"003", SE, "Art. 123.1"+L40, 3, "**Convenio** entre las Administraciones u organismos participantes (**art. 123.1**), con autorización por ley si participa la AGE (**art. 123.2**).", [
 "No. La ley autoriza la participación de la AGE, pero el consorcio se crea por convenio.",
 "No. No basta un acuerdo del Consejo de Ministros.",
 "No. El real decreto no es la forma de creación de consorcios."])
q(P+"004", SE, "Art. 94.2"+L40, 2, "**Norma reglamentaria**: la fusión se hace por reglamento, aunque modifique la ley de creación (**art. 94.2**).", [
 "No. La fusión no exige ley.",
 "No. Basta una norma reglamentaria, no un acuerdo del Consejo de Ministros.",
 "No. El convenio no sirve para fusionar organismos."])
q(P+"005", SE, "Art. 91.1"+L40, 0, "**Ley**: la creación de los organismos públicos se efectúa por ley (**art. 91.1**).", [
 "No. El Consejo de Ministros aprueba el anteproyecto, pero la creación es por ley.",
 "No. Un real decreto no crea organismos públicos, aprueba sus estatutos.",
 "No. El convenio no crea organismos autónomos."])
q(P+"006", SE, "Art. 93.2"+L40, 2, "**Real Decreto** del Consejo de Ministros, a propuesta de Hacienda y del Ministerio de adscripción (**art. 93.2**).", [
 "No. Los estatutos no se aprueban por ley.",
 "No. No basta un acuerdo del Consejo de Ministros: es real decreto.",
 "No. Los estatutos no se aprueban por convenio."])
q(P+"007", SE, "Art. 87.3"+L40, 0, "**Ley**: la transformación **en agencia estatal** exige ley (**art. 87.3**).", [
 "No. Un acuerdo del Consejo de Ministros no basta para crear una agencia.",
 "No. El real decreto es la regla general, pero para agencias exige ley.",
 "No. El convenio no sirve para transformar."],
 "Transformar: **Real Decreto**. Excepción: transformar **en agencia estatal**, que exige **ley**.")
q(P+"008", SE, "Art. 133.1"+L40, 0, "**Ley**: la creación de las fundaciones del sector público estatal se realiza por ley (**art. 133.1**).", [
 "No. El acuerdo del Consejo de Ministros se usa para sociedades mercantiles.",
 "No. Un real decreto aprueba los estatutos, no crea la fundación (**art. 133.3**).",
 "No. El convenio es la forma de crear consorcios."])
q(P+"009", SE, "Art. 109"+L40, 0, "**Ley**: las autoridades administrativas independientes se crean por ley (**art. 109**).", [
 "No. El acuerdo del Consejo de Ministros no las crea.",
 "No. Un real decreto no las crea: aprueba su estatuto.",
 "No. El convenio no las crea."])
q(P+"010", SE, "Art. 87.3"+L40, 2, "**Real Decreto**: transformar una agencia en entidad pública empresarial se hace por real decreto, porque la excepción solo afecta a transformar en agencia (**art. 87.3**).", [
 "No. La ley no es necesaria cuando se transforma en una entidad pública empresarial.",
 "No. Un acuerdo del Consejo de Ministros no basta para transformar.",
 "No. El convenio no sirve para transformar."])

# ---------- Ejercicio 4 · Sector público institucional: verdadero o falso ----------
P = "c10-e4-"
q(P+"001", SE, "Art. 82.1"+L40, 1, "Falso. El Inventario depende de la **Intervención General de la Administración del Estado**, no del Ministerio de la Presidencia (**art. 82.1**).", [
 "No. Verdadero no es: la gestión del Inventario no es del Ministerio de la Presidencia."][:0] or [
 "No. No es verdadero: la gestión del Inventario no depende del Ministerio de la Presidencia."])
E2[P+"001"]["j"] = ["No. No es verdadero: la gestión del Inventario no depende del Ministerio de la Presidencia (**art. 82.1**).",
 "Es esta. Falso: el Inventario depende de la **Intervención General de la Administración del Estado** (IGAE), no del Ministerio de la Presidencia (**art. 82.1**)."]
def vf(i, b, prec, v, texto, ojo=None):
    """v = True si la afirmación es verdadera."""
    ok = "Es esta. " + ("Verdadero. " if v else "Falso. ") + texto
    ko = "No. " + ("No es falso: " if v else "No es verdadero: ") + texto
    if len(ko) < 25: ko += " (" + prec + ")"
    e(i, b, prec, [ok, ko] if v else [ko, ok], ojo)
vf(P+"002", SE, "Art. 84.1.g"+L40, True, "las **universidades públicas no transferidas** forman parte del sector público institucional estatal (**art. 84.1.g**).")
vf(P+"003", SE, "Art. 84.1"+L40, False, "las **autoridades administrativas independientes** no son organismos públicos: se enumeran aparte de ellos en el sector público institucional (**art. 84.1.b**).")
vf(P+"004", SE, "Art. 84.1.a"+L40, True, "los organismos públicos de la AGE son **organismos autónomos, entidades públicas empresariales y agencias estatales** (**art. 84.1.a**).")
vf(P+"005", SE, "Art. 85.2"+L40, True, "el **control de eficacia** lo ejerce el Departamento de adscripción, mediante las inspecciones de servicios (**art. 85.2**).",
 "**Control de eficacia**: el Departamento de adscripción. **Supervisión continua**: Hacienda, por la IGAE.")
vf(P+"006", SE, "Art. 85.3"+L40, False, "la **supervisión continua** corresponde al **Ministerio de Hacienda, a través de la IGAE**, no al Consejo de Ministros (**art. 85.3**).")
vf(P+"007", SE, "Art. 84.1"+L40, False, "las **mancomunidades** son entidades locales: no están en el sector público institucional estatal (**art. 84.1**).")
vf(P+"008", SE, "Art. 87.3"+L40, False, "transformar un organismo autónomo **en agencia estatal** exige **ley**, no real decreto (**art. 87.3**).")
vf(P+"009", SE, "Art. 91.1"+L40, False, "los organismos públicos se crean **por ley**, no por real decreto (**art. 91.1**).")
vf(P+"010", SE, "Art. 93.2"+L40, True, "los **estatutos** se aprueban por real decreto del Consejo de Ministros, a propuesta conjunta de Hacienda y el Ministerio de adscripción (**art. 93.2**).")
vf(P+"011", SE, "Arts. 98 y 103"+L40, False, "lo que describe es a los **organismos autónomos** (**art. 98.1**). Las entidades públicas empresariales se financian con ingresos de mercado (**art. 103.1**).")
vf(P+"012", SE, "Art. 100.1"+L40, True, "el personal de los organismos autónomos es **funcionario o laboral** (**art. 100.1**).")
vf(P+"013", SE, "Art. 103.1"+L40, False, "la financiación con **ingresos de mercado** es la nota propia de la **entidad pública empresarial** (**art. 103.1**); el organismo autónomo no se define así.")
vf(P+"014", SE, "Art. 108 bis"+L40, True, "las **agencias estatales** las crea el Gobierno para cumplir programas de políticas públicas de la AGE (**art. 108 bis**).")
vf(P+"015", SE, "Art. 109.2"+L40, False, "las autoridades administrativas independientes actúan con **independencia** de cualquier interés empresarial y del Ministerio, no de forma dependiente (**art. 109**).")
vf(P+"016", SE, "Art. 109"+L40, True, "las **autoridades administrativas independientes** se crean por ley.")
vf(P+"017", SE, "Art. 123"+L40, False, "los **consorcios** se crean por **convenio**, y si participa la AGE, la creación se autoriza por ley (**art. 123**).")
vf(P+"018", SE, "Art. 133.1"+L40, True, "las **fundaciones** del sector público estatal se crean por **ley** (**art. 133.1**).")
vf(P+"019", SE, "Art. 137.1"+L40, False, "los **fondos sin personalidad jurídica** se crean por **ley**, no por convenio (**art. 137.1**).")
vf(P+"020", SE, "Art. 123.2"+L40, True, "si participa la AGE en un **consorcio**, su creación debe autorizarse **por ley** (**art. 123.2.a**).")
