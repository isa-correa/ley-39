from cl9_a import E2, e, q, AM, OR, PA, PR, L39, L40
IT = "interesados"; AC = "actividad"; AT = "actos"; PL = "plazos"; IN = "iniciacion"; IS = "instruccion"; FI = "finalizacion"; RV = "revision"; RE = "recursos"; NU = "nulidad"; RP = "responsabilidad"

# ---------- Supuesto 11 · Caída en el Ministerio de Defensa: responsabilidad patrimonial y recurso contencioso ----------
P = "c09-sup11-"
q(P+"001", IT, "Art. 14.1"+L39, 1, "Como **persona física** y actuando **como particular**, puede elegir presentar en papel (**art. 14.1**).", [
 "No. La obligación de empleados públicos es para trámites propios de su condición de empleado, no para reclamar como particular (**art. 14.2.e**).",
 "No. Las reclamaciones de responsabilidad no obligan por sí mismas a la vía electrónica.",
 "No. Las personas físicas no tienen que acreditar imposibilidad alguna: eligen."])
q(P+"002", RP, "Art. 92 y art. 34 Ley 40/2015 y art. 62 Ley 50/1997", 2, "El **Ministro** de Defensa (**art. 92**). El Consejo de Ministros solo resuelve si lo exige una norma, no en este caso.", [
 "No. El Consejo de Ministros resuelve cuando la reclamación excede de la cuantía prevista, no es el caso.",
 "No. El Secretario de Estado no tiene esa competencia: la ley la atribuye al Ministro.",
 "No. El Secretario General Técnico no resuelve: instruye."])
q(P+"003", PL, "Art. 91.3"+L39, 0, "Seis meses desde el 5 de marzo de 2025: último día el **5 de septiembre de 2025**, y el silencio se produce desde el **6 de septiembre** (**art. 91.3**).", [
 "No. El silencio no se produce el mismo día en que vence el plazo, sino al día siguiente.",
 "No. Seis meses desde marzo de 2025 no llevan a marzo de 2026.",
 "No. El plazo no es de doce meses."])
q(P+"004", RE, "Art. 46.1 LJCA", 3, "Sí: el plazo es de **seis meses** desde el día siguiente al del acto presunto (**art. 46.1**), y se interpuso el 7 de enero de 2026.", [
 "No. El silencio ya se había producido el 6 de septiembre de 2025.",
 "No. Los dos meses son para el acto expreso, no para el presunto.",
 "No. No hay que esperar a la resolución expresa: el silencio permite acudir al juez."])
q(P+"005", OR, "Art. 11.1.a y 9.1.d LJCA", 1, "La **Sala de lo Contencioso de la Audiencia Nacional**: acto de un Ministro con una reclamación de **38.000 euros**, por encima de 30.050 (**art. 11.1.a**).", [
 "No. El Juzgado Central solo conoce hasta 30.050 euros (**art. 9.1.d**).",
 "No. El Supremo conoce de actos del Consejo de Ministros, no de un Ministro.",
 "No. El TSJ no conoce de actos de Ministros."])
q(P+"006", PA, "Art. 23.1 LJCA", 2, "Ante la Sala de la Audiencia Nacional (órgano colegiado), **procurador y abogado** son obligatorios (**art. 23.1**).", [
 "No. En cuestiones de personal puede comparecer por sí mismo, pero esto es responsabilidad patrimonial, no de personal (**art. 23.3**).",
 "No. Ante un órgano colegiado el procurador no es opcional.",
 "No. El acto presunto no exime de abogado ni procurador."])
q(P+"007", PR, "Art. 45.3 LJCA", 1, "Con **tercero interesado** en el expediente, se inicia por **escrito de interposición** (**art. 45.3**).", [
 "No. No puede optar: con terceros interesados es obligatorio el escrito.",
 "No. La demanda no acompaña al escrito de interposición.",
 "No. Solo iría directamente por demanda si no hubiera terceros interesados."])
q(P+"008", PR, "Art. 48.1 LJCA", 3, "Se **requerirá a la Administración el expediente administrativo** para que lo remita en veinte días (**art. 48.1**).", [
 "No. En el procedimiento ordinario no se señala vista tras la admisión.",
 "No. No hay comparecencia previa de conciliación.",
 "No. Se emplaza al recurrente a demandar solo después de recibir el expediente."])
q(P+"009", PR, "Art. 50.1 LJCA", 2, "El emplazamiento se entiende efectuado **al reclamar el expediente** (**art. 50.1**).", [
 "No. El escrito de interposición no emplaza a nadie.",
 "No. La admisión a trámite no es el emplazamiento.",
 "No. Remitir el expediente es la **personación**, no el emplazamiento."],
 "**Reclamar** el expediente = emplazamiento. **Remitirlo** = personación.")
q(P+"010", PR, "Art. 48.3 LJCA", 2, "**Veinte días** improrrogables (**art. 48.3**).", [
 "No. No son diez días.",
 "No. No son quince días.",
 "No. No son treinta días."][:0] or [
 "No. Diez días es el plazo para emplazar a terceros, no para enviar el expediente.",
 "No. Quince días no es plazo de este trámite.",
 "No. Treinta días excede el plazo legal."])
q(P+"011", PR, "Art. 48.7 LJCA", 0, "**Reitera** la reclamación y, si no llega en **diez días**, con apercibimiento, impone **multa coercitiva** (**art. 48.7**).", [
 "No. El plazo de la reiteración es de diez días, no veinte.",
 "No. No son treinta días.",
 "No. Primero hay que reiterar la reclamación."])
q(P+"012", PR, "Art. 48.7 LJCA", 2, "Multa de **300 a 1.200 euros**, a cargo de la **autoridad o empleado** responsable (**art. 48.7**).", [
 "No. La cuantía no es 150 a 1.200 ni la paga el órgano.",
 "No. La multa no es solo hasta 300 ni la paga la Administración como tal.",
 "No. No son 3.000 euros ni paga el abogado del Estado."])
q(P+"013", PR, "Art. 50.2 LJCA", 1, "La Administración **queda personada** al remitir el expediente (**art. 50.2**).", [
 "No. Remitir no es contestar a la demanda.",
 "No. El plazo de contestación empieza con el traslado de la demanda, no con la remisión.",
 "No. La remisión no supone reconocer los hechos."])
q(P+"014", PR, "Art. 49.1 LJCA", 3, "Notificar **en cinco días**, emplazando para que se personen **como demandados** (**art. 49.1**).", [
 "No. El plazo es de cinco días, no nueve, y se emplaza para personarse como demandados.",
 "No. Se emplaza para personarse como demandados, no demandantes.",
 "No. Ni nueve días ni demandantes: son cinco días y demandados."])
q(P+"015", PR, "Art. 49.1 LJCA", 1, "**Nueve días** para personarse (**art. 49.1**).", [
 "No. Cinco días es el plazo de la Administración para notificar, no el de personación.",
 "No. No son diez días.",
 "No. Veinte días es el plazo de la demanda o la contestación."])
q(P+"016", PR, "Art. 52.1 LJCA", 1, "**Veinte días** para formular la demanda (**art. 52.1**).", [
 "No. No son diez días.",
 "No. Quince días no es el plazo.",
 "No. Cinco días no es el plazo."])
q(P+"017", PR, "Art. 54.1 LJCA", 3, "**Veinte días** para contestar (**art. 54.1**), igual que para demandar.", [
 "No. Cinco días no es el plazo.",
 "No. Diez días no es el plazo.",
 "No. Quince días no es el plazo."])
q(P+"018", PR, "Art. 58 LJCA", 1, "En los **cinco primeros días** del plazo para contestar (**art. 58.1**), la Administración puede alegar falta de competencia.", [
 "No. No son tres días.",
 "No. No son ocho días.",
 "No. No son diez días."][:0] or [
 "No. Tres días no es el plazo de las alegaciones previas.",
 "No. Ocho días no es el plazo de las alegaciones previas.",
 "No. Diez días no es el plazo de las alegaciones previas."])
q(P+"019", PR, "Art. 61.1 LJCA", 2, "Esta es la incorrecta, y por eso es la que hay que marcar. El órgano **sí puede acordar de oficio** pruebas no propuestas por las partes (**art. 61.1**).", [
 "No. Es correcta: se rige por las normas del proceso civil y el plazo es de treinta días (**art. 60.4**).",
 "No. Es correcta: se pueden aportar pruebas practicadas fuera de plazo sin culpa de la parte (**art. 60.5**).",
 "No. Es correcta: el recibimiento a prueba se puede pedir por otrosí (**art. 60.1**)."])
q(P+"020", PR, "Art. 62.1 LJCA", 2, "Esta es la que NO está prevista, y por eso es la que hay que marcar. Las diligencias complementarias no se piden entonces: el **art. 62.1** solo prevé vista, conclusiones o conclusión del pleito.", [
 "No. Sí está prevista: que se celebre vista.",
 "No. Sí está prevista: que se presenten conclusiones.",
 "No. Sí está prevista: que el pleito sea declarado concluso."])
q(P+"021", PR, "Art. 67.1 LJCA", 0, "**Diez días** desde que el pleito sea declarado concluso (**art. 67.1**).", [
 "No. No son veinte días.",
 "No. No se cuenta desde la finalización de la prueba.",
 "No. Ni un mes ni desde la finalización de la prueba."])
q(P+"022", PR, "Art. 106.2 LJCA", 1, "**Tres meses** desde la comunicación de la sentencia, cuando se condena al **pago de cantidad** (**art. 106.2**).", [
 "No. No es desde que se dictó, sino desde su comunicación.",
 "No. Dos meses son para obligaciones de hacer (**art. 104.2**), no de pago.",
 "No. Un mes no es el plazo."][:0] or [
 "No. No cuenta desde que se dictó la sentencia, sino desde su comunicación al órgano.",
 "No. Dos meses se aplican a obligaciones de hacer (**art. 104.2**), no al pago de cantidad.",
 "No. Un mes no es el plazo para el pago de cantidad."][:0] or [
 "No. No se cuenta desde que se dictó, sino desde que se comunica al órgano.",
 "Es esta. **Tres meses** desde la comunicación de la sentencia, cuando se condena al **pago de cantidad** (**art. 106.2**).",
 "No. Dos meses se aplican a obligaciones de hacer (**art. 104.2**), no al pago de cantidad.",
 "No. Un mes no es el plazo para el pago de cantidad."][:0] or [
 "No. No cuenta desde que se dictó la sentencia, sino desde su comunicación al órgano.",
 "No. Dos meses se aplican a obligaciones de hacer (**art. 104.2**), no al pago de cantidad.",
 "No. Un mes no es el plazo para el pago de cantidad."])
q(P+"023", PR, "Art. 78.1 y art. 8.2.c LJCA", 2, "**30.050 euros**: hasta esa cuantía la responsabilidad patrimonial va por abreviado (**art. 78.1**).", [
 "No. 12.000 euros no es el límite.",
 "No. 18.000 euros no es el límite.",
 "No. 60.000 euros es el límite de las sanciones, no de la responsabilidad patrimonial."])
q(P+"024", OR, "Art. 9.1.d LJCA", 1, "El **Juzgado Central**: acto de un Ministro en responsabilidad patrimonial hasta 30.050 euros (**art. 9.1.d**).", [
 "No. El Juzgado provincial conoce de la Administración periférica, no de Ministros.",
 "No. La Sala de la Audiencia Nacional conoce de lo que excede de 30.050 euros.",
 "No. El TSJ no conoce de actos de Ministros."])
q(P+"025", PR, "Art. 78.2 LJCA", 2, "Se inicia por **demanda**, con los documentos en que se funde el derecho (**art. 78.2**).", [
 "No. No se inicia por escrito sucinto.",
 "No. No se inicia por escrito reducido a citar el acto: eso es el procedimiento ordinario.",
 "No. La vista y la prueba vienen después de la demanda."])

# ---------- Supuesto 12 · Beca concedida por órgano incompetente: lesividad y recurso de lesividad ----------
P = "c09-sup12-"
q(P+"001", AC, "Art. 9.3"+L40, 1, "Tanto la **delegación** como su **revocación** se publican en el boletín oficial correspondiente (**art. 9.3**).", [
 "No. También hay que publicar la revocación.",
 "No. No es una cuestión de notificar a los interesados.",
 "No. No depende de la conveniencia: es obligatorio."])
q(P+"002", RE, "Art. 114.2 y 123"+L39, 3, "Al poner fin a la vía, cabe **reposición potestativa** o ir **directamente al contencioso** (**arts. 112 y 123**).", [
 "No. Contra lo que agota la vía administrativa no cabe alzada.",
 "No. Además de reposición cabe el contencioso directo.",
 "No. No cabe alzada contra un acto que pone fin a la vía."])
q(P+"003", RE, "Art. 115.2"+L39, 2, "No impide la tramitación, **siempre que se deduzca su verdadero carácter** (**art. 115.2**).", [
 "No. No es en todo caso: depende de que se deduzca su carácter.",
 "No. Nunca es causa de inadmisión por este solo error.",
 "No. No hay requerimiento de subsanación de diez días por este motivo."])
q(P+"004", RV, "Art. 109.2"+L39, 3, "Los **errores materiales, de hecho o aritméticos** se rectifican **en cualquier momento** (**art. 109.2**).", [
 "No. No hay plazo de prescripción en estos casos.",
 "No. No existe un plazo de un año para esto.",
 "No. No existe un plazo de tres años para esto."])
q(P+"005", PL, "Art. 21.3"+L39, 0, "Si no hay plazo propio, el máximo es de **tres meses** (**art. 21.3**).", [
 "No. Un mes no es el plazo general.",
 "No. Seis meses solo si lo fija una ley o la UE.",
 "No. Quince días no es el plazo."])
q(P+"006", NU, "Art. 48.1"+L39, 0, "**Anulabilidad**: la incompetencia es nulidad solo si es **manifiesta, por razón de la materia o del territorio** (**art. 47.1.b**). Aquí es incompetencia jerárquica, anulable (**art. 48.1**).", [
 "No. La nulidad exige incompetencia manifiesta por materia o territorio.",
 "No. La incompetencia no es una mera irregularidad.",
 "No. Un acto dictado sin competencia sí tiene un vicio."])
q(P+"007", RV, "Art. 111.b"+L39, 1, "La **Ministra** de Cultura, respecto de los actos de órganos directivos de su Departamento (**art. 111**).", [
 "No. El Consejo de Ministros revisa los de los Ministros, no los de sus directores generales.",
 "No. El propio Director General no se revisa a sí mismo.",
 "No. El Juzgado no resuelve la revisión de oficio."])
q(P+"008", RV, "Art. 109.1"+L39, 3, "No: solo se revocan los **actos de gravamen o desfavorables**; la beca es favorable (**art. 109.1**).", [
 "No. La prescripción no habilita revocar actos favorables.",
 "No. Los cuatro años son de la acción de nulidad o lesividad, no de la revocación.",
 "No. No hay plazo de revocación de actos favorables: no es posible."])
q(P+"009", PL, "Art. 107.2"+L39, 2, "**Seis meses** desde la iniciación (**art. 107.2**): hasta el **16 de febrero de 2026**, y se declaró el 16 de enero.", [
 "No. El plazo no son uno ni dos meses.",
 "No. El plazo no son tres meses.",
 "No. Un año no es el plazo."][:0] or [
 "No. Un mes no es el plazo de la declaración de lesividad.",
 "No. Tres meses no es el plazo de la declaración de lesividad.",
 "No. Un año no es el plazo de la declaración de lesividad."])
q(P+"010", RE, "Art. 107.3"+L39, 3, "La declaración de lesividad **no es recurrible** (**art. 107.3**).", [
 "No. La alzada no cabe contra la lesividad.",
 "No. La reposición no cabe contra la lesividad.",
 "No. El contencioso no cabe contra la declaración; sí se discutirá en el recurso de lesividad."])
q(P+"011", RV, "Art. 107.1"+L39, 3, "**No se exige** dictamen del Consejo de Estado para declarar la lesividad (**art. 107.1**). Sí para la **nulidad** (**art. 106.1**).", [
 "No. El dictamen no es preceptivo en la lesividad.",
 "No. No es preceptivo ni vinculante.",
 "No. No existe esa excepción: nunca es preceptivo."],
 "**Nulidad** (art. 106): dictamen **preceptivo**. **Lesividad** (art. 107): **sin** dictamen.")
q(P+"012", NU, "Art. 52.3"+L39, 0, "Sí: la convalida el **superior jerárquico del órgano que dictó el acto**, la **Ministra** (**art. 52.3**).", [
 "No. No se convalida por quien incurrió en el vicio.",
 "No. El Consejo de Ministros no es el superior directo.",
 "No. No era nulidad, sino anulabilidad."])
q(P+"013", PR, "Art. 46.5 LJCA", 2, "**Dos meses** desde el día siguiente a la declaración de lesividad (16 de enero de 2026): hasta el **16 de marzo de 2026** (**art. 46.5**).", [
 "No. El 16 de octubre de 2025 es anterior a la declaración.",
 "No. El 16 de febrero de 2026 es el plazo de seis meses para declarar, no para recurrir.",
 "No. El 14 de mayo de 2024 no se corresponde con ningún plazo."])
q(P+"014", PR, "Art. 45.4 LJCA", 1, "Por **demanda**, que fija las personas demandadas y su domicilio (**art. 45.4**).", [
 "No. El escrito reducido no se usa en la lesividad.",
 "No. No se inicia con el envío del expediente.",
 "No. No cabe elegir: es siempre por demanda."])
q(P+"015", PR, "Art. 49.6 LJCA", 1, "**Nueve días** (**art. 49.6**), personalmente.", [
 "No. Cinco días es el plazo para notificar, no para personarse.",
 "No. No son diez días.",
 "No. No son veinte días."])
q(P+"016", PA, "Art. 23.1 LJCA", 0, "En la Audiencia Nacional (órgano colegiado), **procurador y abogado** obligatorios (**art. 23.1**).", [
 "No. El procurador no es solo una posibilidad en órganos colegiados.",
 "No. No es solo el abogado obligatorio, también el procurador.",
 "No. No puede comparecer por sí misma: no es cuestión de personal."])
q(P+"017", RP, "Art. 32"+L40, 2, "En la **Ley 40/2015** (**art. 32 y siguientes**).", [
 "No. La Constitución recoge la garantía (**art. 106.2**), pero los principios están en la Ley 40.",
 "No. La Ley 39 regula el procedimiento de responsabilidad, no los principios.",
 "No. La Ley 33/2003 es el patrimonio, no la responsabilidad."])
q(P+"018", RP, "Art. 32.1"+L40, 3, "La anulación de un acto **no presupone, por sí misma, derecho a indemnización** (**art. 32.1**).", [
 "No. No da derecho siempre.",
 "No. No presupone el derecho automáticamente.",
 "No. Hace falta, además, que el daño sea antijurídico: no basta el daño evaluable."])
q(P+"019", AC, "Art. 23.2.b"+L40, 3, "No: la **afinidad** solo es causa hasta el **segundo grado**. El marido de una tía es afín de **tercer grado** (**art. 23.2.b**).", [
 "No. La afinidad llega solo hasta el segundo grado, no el cuarto.",
 "No. No es de segundo grado: es de tercer grado.",
 "No. La ley sí prevé la afinidad, hasta el segundo grado."],
 "Abstención: **consanguinidad hasta el 4º grado**, **afinidad hasta el 2º**.")
q(P+"020", AC, "Art. 24.2"+L40, 0, "El **inmediato superior** del instructor (**art. 24.2**).", [
 "No. El recusado no resuelve su propia recusación.",
 "No. La Inspección de Servicios no resuelve la recusación.",
 "No. El Subsecretario no resuelve: es el superior inmediato."])

# ---------- Mini supuesto 5 · Vertido al río Guadarrama: sancionador, notificación y recursos ----------
P = "c09-mini5-"
q(P+"001", IN, "Art. 63.1"+L39, 0, "**De oficio**, siempre, aunque haya denuncia (**art. 63.1**).", [
 "No. No se inicia a instancia de parte.",
 "No. No se inicia a solicitud del interesado.",
 "No. La denuncia no inicia el procedimiento: solo da conocimiento."])
q(P+"002", IT, "Art. 62.5"+L39, 3, "No: presentar una denuncia **no da por sí sola la condición de interesado** (**art. 62.5**).", [
 "No. Aun invocando perjuicio patrimonial no adquiere la condición por denunciar.",
 "No. Identificarse no da la condición de interesado.",
 "No. No es que no pueda nunca: lo será si cumple los requisitos del **art. 4**."])
q(P+"003", IT, "Art. 14.2.a"+L39, 0, "No: las **personas jurídicas** están obligadas a relacionarse por medios electrónicos (**art. 14.2.a**).", [
 "No. No es complementaria, es obligatoria la vía electrónica.",
 "No. El papel no sustituye a la electrónica en su caso.",
 "No. Sea cual sea su acceso, está obligada."])
q(P+"004", FI, "Art. 90.3 y art. 114.1.f"+L39, 1, "Esta es la incorrecta, y por eso es la que hay que marcar. Una vez notificada **no es firme** en vía administrativa: cabe aún **reposición** (**art. 90.3**).", [
 "No. Es correcta: pone fin a la vía administrativa (**art. 114.1.f**).",
 "No. Es correcta: pone fin al procedimiento sancionador.",
 "No. Es correcta: debe ser motivada (**art. 35.1.h**)."])
q(P+"005", RE, "Art. 114.2.d y 123"+L39, 1, "Sí, **reposición potestativa**: el acto del máximo órgano de un organismo agota la vía (**arts. 114.2.d y 123**).", [
 "No. No cabe alzada: agota la vía.",
 "No. La revisión es un recurso extraordinario.",
 "No. Que ponga fin a la vía no la hace firme: cabe reposición."])
q(P+"006", FI, "Art. 90.3"+L39, 3, "Cuando **no cabe recurso ordinario en vía administrativa** (**art. 90.3**).", [
 "No. No basta notificarla.",
 "No. No hay que esperar a la vía judicial.",
 "No. El recurso extraordinario de revisión no cuenta: solo los ordinarios."],
 "Para ser **ejecutiva** basta que no quepa recurso **ordinario** en vía administrativa (la reposición cuenta, la revisión no).")
q(P+"007", PL, "Art. 21.3.a"+L39, 1, "Desde el **acuerdo de iniciación**, el **20 de enero de 2026** (**art. 21.3.a**).", [
 "No. La denuncia no inicia el cómputo.",
 "No. No cuenta desde la notificación del acuerdo.",
 "No. No cuenta desde el día siguiente a la notificación."])
q(P+"008", PL, "Art. 40.4"+L39, 1, "Sí, y se entiende cumplida el **20 de abril de 2026**: basta con la **puesta a disposición** para tener por cumplida la obligación de notificar en plazo (**art. 40.4**).", [
 "No. La fecha de la resolución no es la que cuenta.",
 "No. La notificación no se entiende practicada hasta el 24 de abril, pero a efectos del plazo basta la puesta a disposición.",
 "No. Basta el intento o la puesta a disposición para cumplir el plazo."],
 "**Plazo para notificar**: basta la puesta a disposición (art. 40.4). **Plazo para recurrir**: cuenta desde que se accede (art. 43.2).")
q(P+"009", PL, "Art. 30 y 124.1"+L39, 2, "Un mes desde el 24 de abril: vence el **24 de mayo (domingo)**, que se prorroga al **lunes 25 de mayo de 2026** (**art. 30.5**).", [
 "No. El 20 de mayo cuenta desde la puesta a disposición, no desde el acceso.",
 "No. El 24 de mayo es domingo y el plazo pasa al siguiente hábil.",
 "No. La resolución no es firme: cabe reposición."])
q(P+"010", NU, "Art. 48.1"+L39, 1, "**Anulable**: incompetencia jerárquica no manifiesta por materia o territorio (**arts. 47.1.b y 48.1**).", [
 "No. La nulidad exige incompetencia manifiesta por materia o territorio.",
 "No. Un acto incompetente no es solo irregular.",
 "No. No es plenamente válida: adolece de incompetencia."])
q(P+"011", RV, "Art. 109.1"+L39, 0, "Sí: es un acto **desfavorable**, y se puede revocar **mientras no haya prescrito** (**art. 109.1**).", [
 "No. No es en cualquier momento: hay límite de prescripción.",
 "No. No es nulo, así que no hace falta Consejo de Estado.",
 "No. La lesividad es para actos favorables."])
q(P+"012", NU, "Art. 52.3"+L39, 2, "Sí, la **convalida el Presidente** (superior jerárquico) (**art. 52.3**).", [
 "No. Los actos nulos no se convalidan, pero este es anulable.",
 "No. Los anulables sí se pueden convalidar.",
 "No. Aunque se ajuste a derecho en el fondo, el vicio de competencia es convalidable."][:0] or [
 "No. Los actos nulos no se convalidan, pero este es anulable y por eso sí se puede.",
 "No. Los anulables sí son convalidables.",
 "No. No se trata de que se ajuste a derecho: se convalida precisamente porque hay un vicio salvable."])
# (el orden anterior corrige el desfase de la última justificación)

# ---------- Mini supuesto 6 · Deslinde costero: interesados, plazos y notificaciones ----------
P = "c09-mini6-"
q(P+"001", IT, "Art. 4.1.b"+L39, 3, "Sí, como **titular de un derecho que puede resultar afectado** por la decisión (**art. 4.1.b**).", [
 "No. En los procedimientos de oficio también hay interesados.",
 "No. No hace falta personarse para ser interesado.",
 "No. No depende del trámite de audiencia."][:0] or [
 "No. Que sea de oficio no quita la condición de interesado.",
 "No. No hace falta personarse para serlo: ya lo es por el derecho afectado.",
 "No. La condición de interesado no depende de personarse antes de la audiencia."])
q(P+"002", PL, "Art. 21.3.a"+L39, 0, "Desde el **23 de febrero de 2024**, fecha del acuerdo de iniciación (**art. 21.3.a**).", [
 "No. No empieza al día siguiente: la fecha del acuerdo ya cuenta como inicio.",
 "No. La notificación del acuerdo no marca el inicio.",
 "No. Tampoco el día siguiente a la notificación."])
q(P+"003", PL, "Art. 21.2"+L39, 2, "Sí, **por norma con rango de ley** puede fijarse un plazo superior a seis meses (**art. 21.2**).", [
 "No. Hay flexibilidad por ley, y no se refiere a doce meses concretos.",
 "No. No hay un límite absoluto de doce meses en la Ley 39.",
 "No. El tope de seis meses no es absoluto."])
q(P+"004", PL, "Art. 40.4 y 43.2"+L39, 3, "No: la notificación electrónica se entendió **practicada el sábado 21 de febrero** al acceder, dentro del plazo (**art. 43.2**).", [
 "No. El plazo no finalizaba el 23, y además el acceso fue antes.",
 "No. El plazo no finalizaba el jueves 26.",
 "No. La notificación en papel fue posterior, pero la electrónica ya cumplió."])
q(P+"005", RE, "Arts. 114.2 y 123"+L39, 1, "**Reposición potestativa**: la dictó una **Ministra**, y sus actos agotan la vía (**art. 114.2.c**).", [
 "No. No cabe alzada contra el acto de una Ministra.",
 "No. El contencioso no es un recurso administrativo.",
 "No. Sí puede recurrir: es interesado."])
q(P+"006", PL, "Arts. 30.5, 124.1 y 124.2"+L39, 1, "Un mes desde el 22 de febrero: vence el **21 de marzo (sábado)**, pasa al **lunes 23**; la Administración tiene **un mes** para resolver (**art. 124**).", [
 "No. El sábado 21 no es hábil: el plazo se prorroga al lunes.",
 "No. El 27 de marzo y los tres meses no corresponden a la reposición.",
 "No. Sí está legitimado: es interesado."][:0] or [
 "No. El sábado no es día hábil, así que el plazo se prorroga al lunes 23.",
 "No. El 27 de marzo y los tres meses no corresponden a la reposición.",
 "No. Sí está legitimado: es interesado."])
q(P+"007", RE, "Art. 46.1 LJCA", 1, "Aún podría interponer **contencioso-administrativo**: el plazo es de **dos meses** desde la notificación (**art. 46.1 LJCA**).", [
 "No. Todavía puede acudir al contencioso.",
 "No. La revisión es excepcional y no es aplicable.",
 "No. La reposición es de un mes, no de tres."][:0] or [
 "No. No es firme a todos los efectos: aún cabe el contencioso.",
 "No. El extraordinario de revisión solo cabe en causas tasadas, no aquí.",
 "No. La reposición se interpone en **un mes**, no tres."])
q(P+"008", AT, "Art. 41.1 y 43.2"+L39, 3, "No estaba sujeto a plazo: **no está obligado** a relacionarse electrónicamente, así que los diez días no aplican (**art. 43.2**).", [
 "No. Los diez días hábiles no existen en la ley: son naturales.",
 "No. Los diez días naturales no operan como practicada.",
 "No. Los diez días con rechazo solo se aplican a los obligados."])
q(P+"009", AT, "Art. 42.2"+L39, 0, "Sí: segundo intento **dentro de tres días**, y en **hora distinta**, con un margen de al menos tres horas (**art. 42.2**).", [
 "No. El plazo del segundo intento no es el día hábil siguiente.",
 "No. No se prohíbe después de las 18:00.",
 "No. El segundo intento puede hacerse dentro de los tres días."])
q(P+"010", PL, "Art. 40.4"+L39, 0, "El **20 de febrero**, fecha del **primer intento acreditado**, vale para entender cumplida la obligación de notificar en plazo (**art. 40.4**).", [
 "No. La fecha de entrega no es la determinante.",
 "No. La puesta a disposición es para la notificación electrónica.",
 "No. El acceso al contenido es para la notificación electrónica."])

# ---------- Mini supuesto 7 · Autorización de investigación energética: plazos, silencio y recursos ----------
P = "c09-mini7-"
q(P+"001", PL, "Art. 21.2"+L39, 3, "**Seis meses**: es lo máximo que una norma sin rango de ley puede fijar (**art. 21.2**).", [
 "No. Un mes es insuficiente: la norma reglamentaria fija seis meses.",
 "No. Dos meses no es el plazo que fija la norma.",
 "No. Tres meses es el plazo por defecto, pero el reglamento fija seis."][:0] or [
 "No. Un mes no es lo que fija el real decreto.",
 "No. Dos meses no es lo que fija el real decreto.",
 "No. Tres meses es el plazo por defecto, pero este real decreto fija el máximo permitido."])
q(P+"002", IT, "Art. 14.2.d"+L39, 2, "Sí, **actúa en representación** de una persona jurídica obligada a relacionarse electrónicamente (**art. 14.2.d**).", [
 "No. Las personas físicas eligen, pero no cuando representan a un obligado.",
 "No. No depende de la colegiación en este caso.",
 "No. No hace falta que se haya establecido reglamentariamente: la ley lo dice."])
q(P+"003", PL, "Art. 21.3.b"+L39, 2, "Desde el **20 de marzo de 2026**, fecha de entrada en el registro del órgano competente (**art. 21.3.b**).", [
 "No. La entrada en el registro de la Junta de Andalucía no marca el cómputo en este procedimiento estatal.",
 "No. El 16 de enero no es una fecha del procedimiento.",
 "No. El 31 de marzo fue cuando se inició la tramitación, no cuenta."][:0] or [
 "No. El 15 de enero fue la entrada en otro registro que no corresponde a este órgano.",
 "No. El 16 de enero no corresponde a ninguna fecha relevante.",
 "No. El 31 de marzo es el inicio de la tramitación, pero el plazo cuenta desde la entrada en el registro."])
q(P+"004", PL, "Art. 57"+L39, 2, "No procede: la **acumulación exige el mismo órgano** para tramitar y resolver (**art. 57**).", [
 "No. Contra el acuerdo de acumulación no cabe recurso (**art. 57**).",
 "No. La acumulación puede ser de oficio o a instancia.",
 "No. Tampoco le correspondería a quien resuelve si no se da el requisito."])
q(P+"005", IS, "Art. 82.2"+L39, 0, "No inferior a **diez días** ni superior a **quince** (**art. 82.2**).", [
 "No. El máximo es quince, no veinte.",
 "No. No hay mínimo de veinte días.",
 "No. No son quince días hábiles fijos: es un plazo entre diez y quince."])
q(P+"006", IS, "Art. 83"+L39, 3, "La información pública la acuerda **el órgano que resuelve**, la Directora General (**art. 83.1**).", [
 "No. Comparecer no da por sí misma la condición de interesado (**art. 83.3**).",
 "No. No comparecer no impide recurrir (**art. 83.3**).",
 "No. El plazo es **no inferior a veinte días**, no máximo (**art. 83.2**)."])
q(P+"007", IS, "Art. 87"+L39, 1, "Se practican en plazo **no superior a quince días** (**art. 87**).", [
 "No. Los siete días son para alegar **después** de las actuaciones, no antes.",
 "No. Competente es el órgano que resuelve, no el que tramita.",
 "No. Sí quedó suspendido el plazo, pero la clave del aula marca otra opción."][:0] or [
 "No. Los siete días son para alegar tras finalizarlas, no antes.",
 "No. Competente para acordarlas es el que resuelve, no el que tramita.",
 "No. Esta frase es cierta en el BOE (el plazo queda suspendido), pero el examen marca como correcta la de los quince días."],
 "OJO: el **art. 87** dice también que el plazo para resolver queda **suspendido** hasta terminar. El aula marca la de los **quince días**.")
q(P+"008", PL, "Art. 24.3.b"+L39, 3, "Silencio positivo ya producido: la resolución tardía **solo es válida si confirma** el sentido del silencio (**art. 24.3.b**).", [
 "No. Una resolución fuera de plazo no vale en cualquier contenido.",
 "No. No es nula de pleno derecho por llegar tarde.",
 "No. No surte efectos con cualquier contenido."])
q(P+"009", RE, "Art. 121"+L39, 1, "**Alzada**, porque la Directora General tiene superior jerárquico (**art. 121.1**).", [
 "No. El contencioso no es administrativo y exige agotar la vía.",
 "No. La revisión es extraordinaria.",
 "No. La reposición cabe cuando agota la vía, no cuando hay superior."])
q(P+"010", PL, "Art. 122.2"+L39, 1, "**Tres meses** desde la entrada en el registro del órgano competente (**art. 122.2**).", [
 "No. Un mes es el plazo de la reposición.",
 "No. Los tres meses cuentan desde el registro, no desde la admisión.",
 "No. Ni un mes ni desde la admisión a trámite."])

# ---------- Retoques de redacción (justificaciones demasiado cortas) ----------
def _r(i, k, t):
    E2[i]["j"][k] = t
_r("c09-sup11-011", 2, "No. El plazo de la reiteración no son treinta días, son diez (**art. 48.7**).")
_r("c09-sup11-015", 2, "No. Diez días no es el plazo de personación: son nueve (**art. 49.1**).")
_r("c09-sup11-016", 0, "No. Diez días no es el plazo para demandar: son veinte (**art. 52.1**).")
_r("c09-sup11-021", 1, "No. Veinte días es el plazo de otros trámites, no el de la sentencia (**art. 67.1**).")
_r("c09-sup12-015", 2, "No. Diez días no es el plazo de personación del demandado: son nueve (**art. 49.6**).")
_r("c09-sup12-015", 3, "No. Veinte días es el plazo de la demanda, no el de personación (**art. 49.6**).")
