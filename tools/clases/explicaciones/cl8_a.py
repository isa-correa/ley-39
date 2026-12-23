E2 = {}
def e(i, b, precepto, j, ojo=None):
    E2[i] = dict(bloque=b, precepto=precepto, j=j, ojo=ojo)
IT = "interesados"; AC = "actividad"; AT = "actos"; PL = "plazos"; IN = "iniciacion"; IS = "instruccion"; FI = "finalizacion"; RV = "revision"; RE = "recursos"; NU = "nulidad"; RP = "responsabilidad"
L39 = " Ley 39/2015"; L40 = " Ley 40/2015"
# ---------- Examen 9 · Potestad sancionadora, procedimiento (Ley 39/2015) ----------
P = "c08-sa39-"
e(P+"001", RP, "Arts. 62 a 64, 85, 89, 90 y 95 Ley 39/2015 y arts. 25 a 31 Ley 40/2015", [
 "No. Los principios de la potestad sancionadora no están en la Ley 39.",
 "Es esta. El **procedimiento** (especialidades) va en la **Ley 39/2015** y los **principios** en la **Ley 40/2015** (arts. 25 a 31).",
 "No. Está al revés: los principios no están en la Ley 39 ni el procedimiento en la Ley 40.",
 "No. La Ley 40 no regula las especialidades del procedimiento."],
 "Regla fácil: **Ley 40 = qué principios** (legalidad, tipicidad, proporcionalidad...). **Ley 39 = cómo se tramita.**")
e(P+"002", IN, "Art. 63.1"+L39, [
 "Es esta. Se inician **siempre de oficio**, por acuerdo del órgano competente (**art. 63.1**).",
 "No. La denuncia no inicia el procedimiento: solo da conocimiento al órgano (**art. 62**).",
 "No. Nunca a solicitud del interesado: el sancionador lo inicia la Administración.",
 "No. Ni por denuncia ni a solicitud: siempre de oficio."])
e(P+"003", IN, "Art. 63.1"+L39, [
 "No. La separación no es entre iniciación e instrucción.",
 "No. La separación no es entre iniciación y sanción.",
 "Es esta. Se separan la fase **instructora** y la **sancionadora**, en **órganos distintos** (**art. 63.1**).",
 "No. Esos órganos no pueden ser el mismo: la ley exige que sean distintos."],
 "Quien **instruye** no puede ser quien **resuelve**. Quien inicia sí puede ser quien resuelve.")
e(P+"004", IN, "Art. 63.2"+L39, [
 "No. Ni siquiera por extraordinaria y urgente necesidad.",
 "No. El orden público no es excepción.",
 "No. La protección del patrimonio público tampoco es excepción.",
 "Es esta. **En ningún caso** sin procedimiento (**art. 63.2**)."])
e(P+"005", IN, "Art. 63.3"+L39, [
 "No. Persistir de forma continuada no impide un nuevo procedimiento una vez resuelto el primero.",
 "No. No basta la resolución: debe ser **ejecutiva**.",
 "Es esta. Hasta que haya una primera resolución sancionadora **con carácter ejecutivo** (**art. 63.3**).",
 "No. No hace falta que sea firme a todos los efectos, basta que sea ejecutiva."],
 "No se pide **firme**, se pide **ejecutiva** (no cabe recurso ordinario en vía administrativa, art. 90.3).")
e(P+"006", IN, "Art. 64.1"+L39, [
 "Es esta. A los **interesados**, y en todo caso al **inculpado** (**art. 64.1**).",
 "No. No todos los denunciantes: la comunicación al denunciante depende de lo que digan las normas del procedimiento.",
 "No. Tampoco a los que lo soliciten expresamente: depende de las normas reguladoras.",
 "No. Esa no es la regla: el denunciante no es interesado por denunciar (**art. 62.5**)."])
e(P+"007", IN, "Art. 64.2.f"+L39, [
 "No. Sí debe identificarse a los presuntos responsables (**art. 64.2.a**).",
 "No. Sí debe identificarse al instructor y el régimen de recusación (**art. 64.2.c**).",
 "No. Sí debe indicarse el derecho a alegaciones y audiencia (**art. 64.2.f**).",
 "Esta es la que NO debe figurar, y por eso es la que hay que marcar. Sin alegaciones, el acuerdo **podrá** considerarse **propuesta de resolución**, no resolución (**art. 64.2.f**)."],
 "Sin alegaciones, el acuerdo de iniciación **puede ser propuesta de resolución**, pero solo si tiene un pronunciamiento preciso sobre la responsabilidad.")
e(P+"008", IN, "Art. 64.3"+L39, [
 "No. Sí se puede dictar el acuerdo de iniciación.",
 "No. La calificación no se difiere a la propuesta de resolución.",
 "Es esta. Excepcionalmente, la calificación se hace después con un **pliego de cargos**, que se notifica a los interesados (**art. 64.3**).",
 "No. No se califica provisionalmente como leve."])
e(P+"009", IN, "Art. 62.1"+L39, [
 "No. Es correcta: la presenta cualquiera, tenga o no obligación legal.",
 "Esta es la incorrecta, y por eso es la que hay que marcar. La denuncia sirve para hechos que justifiquen iniciar **de oficio cualquier procedimiento administrativo**, no solo uno sancionador (**art. 62.1**).",
 "No. Es correcta: debe expresar la identidad de quien la presenta (**art. 62.2**).",
 "No. Es correcta: presentarla no da la condición de interesado (**art. 62.5**)."])
e(P+"010", IN, "Art. 62.3"+L39, [
 "Es esta. No está obligada a iniciar, pero la decisión de no iniciar debe **motivarse** y notificarse al denunciante (**art. 62.3**).",
 "No. Sí debe motivarse la decisión de no iniciar.",
 "No. No está obligada a iniciar, y la comunicación al denunciante sí se hace.",
 "No. No está obligada a iniciar: la denuncia no vincula."])
e(P+"011", IN, "Art. 62.4"+L39, [
 "No. Sí es requisito: ser el primero en aportar elementos de prueba.",
 "No. Sí es requisito: que la Administración no tuviera elementos suficientes para ordenar la incoación.",
 "Esta es la que NO es requisito, y por eso es la que hay que marcar. La exención alcanza a la **multa y a las sanciones no pecuniarias**, no solo a las pecuniarias (**art. 62.4**).",
 "No. Sí es requisito: reparar el perjuicio causado."],
 "Para eximir: **primero en aportar pruebas · la Administración no tenía elementos suficientes · repara el perjuicio**. Además debe cesar y no destruir pruebas.")
e(P+"012", IN, "Art. 62.4, párrafo 2"+L39, [
 "Es esta. **Reducirá** la sanción, pero la ley **no fija porcentaje mínimo** (**art. 62.4**).",
 "No. El 20 % es el mínimo de las reducciones por reconocer la responsabilidad o pagar (**art. 85**), no de esta.",
 "No. No hay un 40 % legal.",
 "No. No hay un 50 % legal."],
 "No mezcles: la reducción del **art. 85** (reconocer y pagar) tiene un **mínimo del 20 %**. La del denunciante (**art. 62.4**) no tiene mínimo.")
e(P+"013", IS, "Art. 55"+L39, [
 "No. Es correcta: son anteriores al inicio.",
 "Esta es la incorrecta, y por eso es la que hay que marcar. Las actuaciones previas son **potestativas** (\"podrá abrir\"), también en los sancionadores (**art. 55.1**).",
 "No. Es correcta: sirven para conocer el caso y ver si conviene iniciar.",
 "No. Es correcta: las realizan los órganos con funciones de investigación, averiguación e inspección (**art. 55.2**)."])
e(P+"014", AC, "Art. 56.1"+L39, [
 "No. El órgano que inicia no es quien adopta medidas una vez iniciado.",
 "No. Instruir no basta: una vez iniciado manda el que resuelve.",
 "Es esta. Iniciado el procedimiento, el órgano competente **para resolver** (**art. 56.1**).",
 "No. Eso es una mezcla: el que instruye no adopta medidas provisionales una vez iniciado."],
 "**Antes** de iniciar: órgano que inicia o instruye. **Iniciado**: órgano que resuelve.")
e(P+"015", AC, "Art. 56.2"+L39, [
 "No. Antes de iniciar no es el que resuelve.",
 "Es esta. Antes de iniciar, el órgano competente **para iniciar o instruir** (**art. 56.2**).",
 "No. El que resuelve actúa una vez iniciado el procedimiento.",
 "No. Resolver no entra en las competencias previas al inicio."])
e(P+"016", RE, "Arts. 56.2 y 114.2.b"+L39, [
 "Es esta. Quince días, y como los actos del **Secretario de Estado ponen fin a la vía**, cabe **reposición potestativa** (**arts. 56.2 y 114.2.b**).",
 "No. No cabe alzada: lo dictado por un Secretario de Estado agota la vía.",
 "No. El plazo es de quince días, no diez.",
 "No. Sí cabe recurso: el art. 56.2 dice que el acuerdo podrá ser objeto del recurso que proceda."])
e(P+"017", IS, "Art. 77.5"+L39, [
 "No. Sí es exigible: que sean funcionarios con condición de autoridad.",
 "No. Sí es exigible: que los hechos hayan sido constatados por ellos.",
 "Esta es la que NO es exigible, y por eso es la que hay que marcar. No hace falta que los hechos estén **calificados como infracción** (**art. 77.5**).",
 "No. Sí es exigible: la presunción cede si se prueba lo contrario."])
e(P+"018", IS, "Art. 77.6"+L39, [
 "No. No es facultativo.",
 "No. No es vinculante: el informe-prueba de otro órgano es preceptivo, pero no obliga.",
 "Es esta. Se entiende **preceptivo** (**art. 77.6**).",
 "No. La ley no dice que sea vinculante."],
 "**Preceptivo** no es lo mismo que **vinculante**: hay que pedirlo, pero no obliga a resolver en ese sentido.")
e(P+"019", FI, "Art. 85.1"+L39, [
 "Es esta. Iniciado el procedimiento, si el infractor **reconoce su responsabilidad**, se puede resolver con la sanción que proceda (**art. 85.1**).",
 "No. El pago voluntario antes de la resolución **termina** el procedimiento, no lo resuelve imponiendo la sanción (**art. 85.2**).",
 "No. Si la infracción ha prescrito, se archiva (**art. 89.1.e**).",
 "No. Si no existen los hechos, se archiva (**art. 89.1.a**)."])
e(P+"020", FI, "Art. 85.3"+L39, [
 "No. El pago voluntario no es condición, es otra vía de terminación.",
 "Es esta. Que la sanción tenga **únicamente carácter pecuniario** (**art. 85.3**).",
 "No. Se exige desistir o renunciar a acciones o recursos **en vía administrativa**, no judicial.",
 "No. No hace falta norma reglamentaria: el 20 % mínimo lo fija la ley."],
 "Reducción del 20 % como mínimo: sanción **solo pecuniaria** y **desistimiento o renuncia en vía administrativa**.")
e(P+"021", FI, "Art. 89.1"+L39, [
 "No. Sí da lugar al archivo: los hechos no acreditados (**art. 89.1.b**).",
 "No. Sí da lugar al archivo: no hay o no se identifica al responsable (**art. 89.1.d**).",
 "No. Sí da lugar al archivo: el responsable está exento (**art. 89.1.d**).",
 "Esta es la que NO da lugar al archivo, y por eso es la que hay que marcar. Si el infractor reconoce su responsabilidad, se resuelve con la sanción (**art. 85.1**), no se archiva."])
e(P+"022", IS, "Art. 89.2"+L39, [
 "No. No se eleva sin más: hay que notificarla.",
 "No. No es solo informativo: abre plazo de alegaciones.",
 "Es esta. Se **notifica a los interesados**, con **plazo para alegar** y presentar documentos (**art. 89.2**).",
 "No. Se notifica a todos los interesados, no solo al inculpado."])
e(P+"023", FI, "Art. 90.2"+L39, [
 "Es esta. **No se pueden aceptar hechos distintos**, pero sí una **valoración jurídica diferente** (**art. 90.2**).",
 "No. La valoración jurídica sí puede ser distinta.",
 "No. Los hechos no pueden ser distintos.",
 "No. Los hechos distintos no se pueden aceptar."])
e(P+"024", FI, "Art. 90.2"+L39, [
 "No. No se resuelve sin más trámite.",
 "No. Se notifica al **inculpado**, no a todos los interesados, y el plazo es de quince días.",
 "No. Es al inculpado, pero el plazo es de **quince** días, no diez.",
 "Es esta. Se notifica **al inculpado** para alegaciones en **quince días** (**art. 90.2**)."])
e(P+"025", FI, "Arts. 90.3 y 98.1.b"+L39, [
 "No. No basta notificarla.",
 "Es esta. Cuando **no quepa ningún recurso ordinario en vía administrativa** (**art. 90.3**).",
 "No. La reposición también es un recurso ordinario en vía administrativa, y mientras quepa, no es ejecutiva.",
 "No. No hace falta esperar a la vía judicial."],
 "Mientras quepa **cualquier** recurso administrativo (alzada o reposición), la sanción **no es ejecutiva**.")
e(P+"026", FI, "Art. 90.4"+L39, [
 "No. Es correcta: la resolución es inmediatamente ejecutiva.",
 "No. Es correcta: pone fin a la vía administrativa (**art. 114.1.f**).",
 "Esta es la incorrecta, y por eso es la que hay que marcar. Aceptar la resolución **no implica** reconocer voluntariamente la responsabilidad (**art. 90.4**).",
 "No. Es correcta: cabe terminación convencional."])
e(P+"027", IN, "Art. 96.5"+L39, [
 "Es esta. Si hay elementos para calificar la infracción como **leve**, y **sin que quepa oposición** del interesado (**art. 96.5**).",
 "No. Aquí no existe la oposición: en sancionadores leves se tramita así sin que pueda oponerse.",
 "No. Solo vale para infracciones leves.",
 "No. Sí se puede tramitar de forma simplificada."],
 "En responsabilidad patrimonial cabe oposición. En **sancionador leve**, no.")
e(P+"028", RE, "Arts. 112 y 122"+L39, [
 "No. El plazo para resolver el recurso de alzada es de tres meses, no uno.",
 "Es esta. El Director General tiene superior: **alzada**, y se resuelve y notifica en **tres meses** (**art. 122.2**).",
 "No. No cabe reposición: la resolución no pone fin a la vía.",
 "No. Ni reposición ni un mes."])
e(P+"029", PL, "Art. 21.3.a"+L39, [
 "No. No cuenta desde la denuncia.",
 "No. No cuenta desde la notificación al inculpado.",
 "Es esta. Desde la **fecha del acuerdo de iniciación** (**art. 21.3.a**).",
 "No. La denuncia no marca el inicio del cómputo."],
 "De oficio: cuenta desde el **acuerdo de iniciación**, no desde su notificación.")
e(P+"030", PL, "Arts. 21.3 y 25.1.b"+L39, [
 "No. Si la norma no fija plazo, es de **tres meses**, no seis.",
 "No. La prescripción es otra cosa.",
 "Es esta. Pasados tres meses sin resolver ni notificar, **caduca** el procedimiento (**arts. 21.3 y 25.1.b**).",
 "No. En un procedimiento de intervención no hay silencio desestimatorio: hay caducidad."])
e(P+"031", FI, "Art. 95.3"+L39, [
 "No. La caducidad no produce por sí sola la prescripción.",
 "No. Sí se puede iniciar otro si no ha prescrito.",
 "No. El procedimiento caducado no interrumpe la prescripción, así que no cuentan los dos años desde junio de 2026.",
 "Es esta. El plazo de prescripción sigue corriendo desde el **1 de septiembre de 2024**: vence el **1 de septiembre de 2026** (**arts. 95.3 y 30 Ley 40**)."],
 "**Caducidad ≠ prescripción**: el procedimiento caducado **no interrumpe** la prescripción. Hay que iniciar otro antes de que prescriba.")
e(P+"032", FI, "Art. 95.3"+L39, [
 "No. Un informe técnico del procedimiento caducado puede aprovecharse.",
 "No. Un acta anterior al inicio puede aprovecharse.",
 "Es esta. **Alegaciones, prueba y audiencia** deben repetirse **en todo caso** (**art. 95.3**).",
 "No. Las comprobaciones que no han cambiado pueden incorporarse."])
e(P+"033", AT, "Art. 35.1.h"+L39, [
 "No. También hay que motivar la propuesta de resolución.",
 "No. Además de la resolución, la propuesta.",
 "Es esta. **La propuesta de resolución y la resolución** (**art. 35.1.h**).",
 "No. En los sancionadores sí hay que motivar esos dos actos."])
e(P+"034", RE, "Arts. 8.2.b y 9.1.b LJCA y art. 114.2.b"+L39, [
 "Es esta. Multa de **hasta 60.000 euros** y cese de actividad de **hasta seis meses** por un órgano central: **Juzgado Central** (**art. 9.1.b y 8.2.b LJCA**).",
 "No. La Sala de la Audiencia Nacional conoce de lo que excede esos límites (**art. 11.1.a LJCA**).",
 "No. Los TSJ no conocen de actos del Estado de órganos centrales.",
 "No. Los actos del Secretario de Estado agotan la vía: no hace falta alzada previa."],
 "Límites del Juzgado Central en sanciones de órgano central: multa **hasta 60.000 euros**, cese o privación de derechos **hasta 6 meses**.")
e(P+"035", RE, "Art. 12.1.a LJCA", [
 "No. Los Juzgados Centrales conocen de los actos de Ministros y Secretarios de Estado con límites, pero no de los del Consejo de Ministros.",
 "No. El TSJ no conoce de actos del Consejo de Ministros.",
 "No. La Audiencia Nacional conoce de Ministros y Secretarios de Estado, no del Consejo de Ministros.",
 "Es esta. Los actos del **Consejo de Ministros** van a la **Sala del Tribunal Supremo** (**art. 12.1.a LJCA**)."],
 "**Consejo de Ministros → Supremo.** **Ministros y Secretarios de Estado → Audiencia Nacional** (o Juzgado Central si la sanción es pequeña).")
