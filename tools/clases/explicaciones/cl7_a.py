E2 = {}
def e(i, b, precepto, j, ojo=None):
    E2[i] = dict(bloque=b, precepto=precepto, j=j, ojo=ojo)
RP = "responsabilidad"; RE = "recursos"; AC = "actividad"; AT = "actos"; PL = "plazos"; IN = "iniciacion"; NU = "nulidad"
L39 = " Ley 39/2015"; L40 = " Ley 40/2015"
# ---------- Examen 7 · Responsabilidad patrimonial, procedimiento (Ley 39/2015) ----------
P = "c07-rp39-"
e(P+"001", RP, "Arts. 32 a 37 Ley 40/2015 y 67, 81, 86, 91 y 92 Ley 39/2015", [
 "No. La Ley 39 no regula los principios, solo el procedimiento.",
 "Es esta. Los **principios** están en la **Ley 40/2015** (arts. 32 a 37) y el **procedimiento** en la **Ley 39/2015** (arts. 67, 81, 86, 91, 92).",
 "No. Está al revés: los principios no están en la Ley 39 ni el procedimiento en la Ley 40.",
 "No. La Ley 40 no regula el procedimiento, eso lo hace la Ley 39."],
 "Regla fácil: **Ley 40 = qué es** la responsabilidad (principios). **Ley 39 = cómo se pide** (procedimiento).")
e(P+"002", RP, "Art. 65 y 67"+L39, [
 "No. No es solo de oficio: el particular también puede reclamar.",
 "No. No es solo a solicitud: la Administración también puede iniciarlo.",
 "Es esta. Se puede iniciar **de oficio o a solicitud del interesado** (**arts. 65 y 67**).",
 "No. La ley no distingue según el tipo de funcionamiento, vale cualquiera de los dos caminos."])
e(P+"003", RP, "Art. 61.4"+L39, [
 "Es esta. La petición razonada debe **individualizar la lesión** en una persona o grupo (**art. 61.4**).",
 "No. La ley pide la relación de causalidad con el **funcionamiento del servicio público**, no con una actuación dolosa o negligente.",
 "No. La evaluación económica se incluye solo \"si fuera posible\", y no es el primer dato exigido.",
 "No. El momento de la curación es el inicio del cómputo del plazo para reclamar, no un contenido de la petición."],
 "La petición debe decir: **lesión individualizada · causalidad con el servicio público · evaluación económica si se puede · momento de la lesión**.")
e(P+"004", RP, "Art. 65.1 y 67.1"+L39, [
 "No. Es al revés: solo puede iniciarse de oficio mientras **no haya prescrito** el derecho a reclamar (**art. 65.1**).",
 "No. Ese plazo (18 de marzo de 2026) no se corresponde con ningún cómputo de la ley.",
 "No. El plazo no empieza con la caída (10 de enero), sino con la **curación**, porque hay daños físicos.",
 "Es esta. En daños físicos el año corre desde la **curación** (18 de septiembre de 2025), y prescribe el **18 de septiembre de 2026** (**art. 67.1**). Se inició el 8 de julio, a tiempo."],
 "Daño físico o psíquico: el año se cuenta desde la **curación o desde que se conocen las secuelas**, no desde el accidente.")
e(P+"005", RP, "Arts. 21.3.a y 91.3"+L39, [
 "No. El plazo no cuenta desde la notificación, sino desde el **acuerdo de iniciación**.",
 "No. El plazo no es de un año, es de **seis meses**.",
 "Es esta. De oficio, el plazo corre desde la **fecha del acuerdo de iniciación** (8 de julio) y son **seis meses**: acaba el **8 de enero de 2027** (**arts. 21.3.a y 91.3**).",
 "No. Ni es un año ni cuenta desde la notificación."],
 "De oficio: cuenta desde el **acuerdo**. A solicitud: cuenta desde que la solicitud **entra en el registro del órgano competente**.")
e(P+"006", RP, "Art. 65.2"+L39, [
 "No. El plazo es de diez días, pero el procedimiento no se suspende si no se persona.",
 "No. El plazo es de **diez** días, no quince.",
 "No. Ni quince días ni suspensión del procedimiento.",
 "Es esta. **Diez días**, y se **instruye aunque no se persone** (**art. 65.2**)."])
e(P+"007", RP, "Art. 67.1"+L39, [
 "No. Esa fecha no corresponde a ningún momento relevante del enunciado.",
 "No. El año no empieza el día en que se dañó la conducción, porque el daño estaba oculto.",
 "No. No son seis meses ni arranca de una fecha intermedia.",
 "Es esta. El año corre desde que **se manifiesta el efecto lesivo** (18 de septiembre de 2025), así que prescribe el **18 de septiembre de 2026** (**art. 67.1**)."],
 "El derecho prescribe al año del hecho **o de que se manifieste su efecto lesivo**. Si el daño estaba oculto, manda la segunda fecha.")
e(P+"008", RP, "Art. 67.1, párrafo 2"+L39, [
 "No. El 13 de enero de 2026 sería un año desde el acto denegatorio, pero el plazo se cuenta desde la notificación de la resolución que lo anuló.",
 "No. El 17 de marzo es la fecha de la resolución, pero el plazo cuenta desde que se **notifica**.",
 "Es esta. Si el acto se anula en vía administrativa, el año corre desde la **notificación de la resolución** (20 de marzo de 2025), así que acaba el **20 de marzo de 2026** (**art. 67.1**, párrafo segundo).",
 "No. La firmeza (21 de mayo) solo importa para la vía judicial, no para la anulación en vía administrativa."],
 "Anulación en vía administrativa o judicial: el año cuenta desde la **notificación de la resolución o sentencia definitiva**.")
e(P+"009", RP, "Art. 81.2 y 81.3"+L39, [
 "No. Falta el informe del Consejo General del Poder Judicial.",
 "No. Falta el dictamen del Consejo de Estado, preceptivo desde **50.000 euros**.",
 "Es esta. Con **50.000 euros** o más hace falta el **dictamen del Consejo de Estado**, y en el caso de la Administración de Justicia, además, el **informe del CGPJ** (**art. 81.2 y 81.3**).",
 "No. El Ministerio Fiscal no emite informe preceptivo aquí."],
 "Con **50.000 euros o más**, dictamen del Consejo de Estado. Con **error judicial o funcionamiento anormal** de Justicia, informe del **CGPJ**.")
e(P+"010", RP, "Art. 81.2"+L39, [
 "No. El plazo no es de cinco días.",
 "Es esta. En **diez días** desde que termina la audiencia (**art. 81.2**).",
 "No. No son quince días.",
 "No. La audiencia va **antes**, no después, de pedir el dictamen."])
e(P+"011", RP, "Arts. 81.2 y 22.1.d"+L39, [
 "No. El dictamen se emite en dos meses, pero la suspensión del plazo para resolver es **potestativa** (\"podrá\"), y llega a tres meses.",
 "Es esta. El dictamen se emite en **dos meses** y el plazo para resolver **podrá suspenderse** hasta **tres meses** (**arts. 81.2 y 22.1.d**).",
 "No. El dictamen no se emite en tres meses, y la suspensión no es de dos meses.",
 "No. El dictamen es de dos meses, no de tres."],
 "Dictamen Consejo de Estado: **emitir 2 meses · suspender (podrá) hasta 3 meses**. CGPJ: **2 meses y suspensión 2 meses** (la de CGPJ es automática).")
e(P+"012", RP, "Art. 81.3"+L39, [
 "Es esta. El informe del CGPJ se evacúa en **dos meses** y el plazo para resolver **queda suspendido** hasta un máximo de dos meses (**art. 81.3**).",
 "No. Esa es la regla del dictamen del Consejo de Estado, no la del CGPJ.",
 "No. El informe no tarda tres meses y la suspensión no es de dos.",
 "No. Ni tres meses de plazo ni de suspensión: son dos."],
 "Truco: el **CGPJ** tiene todo en **dos**. El **Consejo de Estado** tiene 2 meses para emitir y la suspensión llega a **3**.")
e(P+"013", RP, "Art. 92"+L39, [
 "No. La Dirección General no resuelve las reclamaciones de responsabilidad.",
 "No. La Secretaría de Estado tampoco, aunque sea un órgano superior.",
 "Es esta. En la AGE resuelve **el Ministro respectivo** (**art. 92**).",
 "No. El Consejo de Ministros resuelve solo en los casos del art. 32.3 de la Ley 40 o si una ley lo dice."],
 "AGE: **Ministro**. Consejo de Ministros solo para el **Estado legislador** (art. 32.3 Ley 40) o si una ley lo dispone.")
e(P+"014", RP, "Art. 91.3"+L39, [
 "No. Pasados seis meses no se entiende estimada, el silencio aquí es **desestimatorio**.",
 "Es esta. **Seis meses**, y pasado ese plazo se puede entender **desestimada** (**art. 91.3**).",
 "No. El plazo no es de tres meses, y el silencio no sería estimatorio.",
 "No. El plazo es de seis meses, no de tres."],
 "En responsabilidad patrimonial el silencio es **negativo** y el plazo es de **seis meses**. Nada de silencio estimatorio.")
e(P+"015", RP, "Art. 86.5"+L39, [
 "Es esta. El acuerdo debe **fijar la cuantía y el modo** de la indemnización con los criterios del art. 34 de la Ley 40 (**art. 86.5**).",
 "No. El dictamen del Consejo de Estado sigue siendo preceptivo (aquí, 80.000 euros) antes de formalizar el acuerdo.",
 "No. El acuerdo de terminación convencional **sí pone fin a la vía administrativa** y no cabe alzada (**art. 114.1**).",
 "No. También puede darse en los procedimientos iniciados a solicitud."])
e(P+"016", RP, "Art. 96.4"+L39, [
 "No. No se puede acordar antes del inicio: solo una vez iniciado.",
 "No. Tampoco se puede antes del inicio, aunque haya oposición.",
 "No. Se acuerda una vez iniciado, pero los interesados **sí** pueden oponerse.",
 "Es esta. **Una vez iniciado**, y los interesados pueden formular **oposición expresa**; si se oponen, se sigue el procedimiento ordinario (**art. 96.2 y 96.4**)."])
e(P+"017", RP, "Art. 96.6.g"+L39, [
 "No. El dictamen **podrá** emitirse en quince días, solo si lo solicita el órgano competente, no \"deberá\".",
 "No. Sí hay que incluir la **propuesta de resolución** en el expediente que va al Consejo de Estado.",
 "Es esta. Desde que se solicita hasta que se emite, **el plazo para resolver se suspende automáticamente** (**art. 96.6.g**).",
 "No. Solo se vuelve al procedimiento ordinario si el dictamen es **contrario al fondo** de la propuesta."])
e(P+"018", RP, "Arts. 91.3, 25.1.a y 123"+L39, [
 "No. El efecto es correcto, pero el recurso no es de alzada: la resolución ministerial **pone fin a la vía administrativa**.",
 "Es esta. Podrá entender **desestimada** su pretensión (**art. 25.1.a**) e interponer **reposición potestativa**, porque la resolución de responsabilidad patrimonial **pone fin a la vía administrativa** (**art. 114.1.e**) y cabe reposición (**art. 123**).",
 "No. Con interesado comparecido no caduca, se entiende desestimado.",
 "No. No hay caducidad en este caso."],
 "Oficio con interesados que **han comparecido**: silencio **desestimatorio**. Sin comparecer y con efectos desfavorables: caducidad.")
e(P+"019", RP, "Arts. 8 y 9 LJCA (cuantía 30.050 euros)", [
 "No. Sí podría: la Sala del Tribunal Supremo conoce en única instancia de los actos del **Consejo de Ministros** (**art. 12.1.a LJCA**).",
 "No. La Sala de la Audiencia Nacional **sí** conoce las de más de 30.050 euros contra actos de Ministro.",
 "No. Los Juzgados Centrales **sí** conocen las de hasta 30.050 euros contra actos de Ministro (**art. 9.1.d LJCA**).",
 "Esta es la que NO podría, y por eso es la que hay que marcar. Los Juzgados **provinciales** son para la Administración periférica, no para resoluciones ministeriales."],
 "Resolución de Ministro en responsabilidad patrimonial: hasta **30.050 euros** → Juzgado Central. **Más** → Sala de la Audiencia Nacional.")
e(P+"020", RP, "Art. 11.1 y 9.1.d LJCA", [
 "No. Con 30.000 euros todavía conoce el Juzgado Central.",
 "No. Con 30.050 euros exactos todavía conoce el Juzgado Central: la ley dice \"no exceda de 30.050\".",
 "Es esta. La Sala de la Audiencia Nacional conoce **por encima de 30.050 euros**, es decir, desde **30.050,01** (**art. 11 LJCA**).",
 "No. Los 50.000 euros son el umbral del dictamen del Consejo de Estado, no el de esta competencia."],
 "No mezcles umbrales: **30.050 euros** = reparto de competencia judicial. **50.000 euros** = dictamen del Consejo de Estado.")

# ---------- Examen 8 · Responsabilidad patrimonial, principios (Ley 40/2015) ----------
P = "c07-rp40-"
e(P+"001", RP, "Art. 32.1"+L40, [
 "No. No es solo el normal: también el anormal.",
 "No. No es solo el anormal: también el normal.",
 "Es esta. Basta el funcionamiento **normal o anormal** de los servicios públicos (**art. 32.1**).",
 "No. El normal no es excepcional ni necesita que una ley lo prevea."],
 "La responsabilidad española es **objetiva**: da igual que el servicio funcione bien o mal, lo que cuenta es el daño y la relación de causa.")
e(P+"002", RP, "Art. 32.1"+L40, [
 "No. Hay una segunda exclusión además de la fuerza mayor.",
 "No. Hay una segunda exclusión además del deber de soportar.",
 "Es esta. **Fuerza mayor** **o** daños que el particular **tenga el deber jurídico de soportar** (**art. 32.1**).",
 "No. Son dos causas independientes: basta una de ellas, no hacen falta las dos a la vez."])
e(P+"003", RP, "Art. 32.2"+L40, [
 "No. Es requisito: debe ser efectivo.",
 "No. Es requisito: debe ser evaluable económicamente.",
 "No. Es requisito: debe estar individualizado en una persona o grupo.",
 "Esta es la que NO es requisito, y por eso es la que hay que marcar. El art. 32.2 no exige que recaiga sobre bienes de contenido patrimonial: se indemniza la lesión en **cualquiera de sus bienes y derechos** (**art. 32.1**)."],
 "Los tres requisitos del daño son: **efectivo · evaluable económicamente · individualizado**. Nada más.")
e(P+"004", RP, "Art. 32.3"+L40, [
 "No. Si el particular tiene el deber de soportarlo no hay indemnización.",
 "Es esta. Actos legislativos **no expropiatorios** que el particular **no tenga el deber de soportar**, cuando lo establezca la propia ley (**art. 32.3**).",
 "No. Los actos expropiatorios se indemnizan por la vía de la expropiación forzosa, y además no hay deber de soportar.",
 "No. Los actos expropiatorios no son este supuesto del art. 32.3."])
e(P+"005", RP, "Art. 32.4"+L40, [
 "No. La sentencia debe ser **desestimatoria**, no estimatoria: si se hubiera estimado, el daño ya se habría reparado.",
 "Es esta. Sentencia firme **desestimatoria** y que se haya **alegado la inconstitucionalidad** posteriormente declarada (**art. 32.4**).",
 "No. Falla en las dos cosas: la sentencia no es estimatoria, y se exige haber alegado la inconstitucionalidad.",
 "No. La sentencia es desestimatoria, pero hay que haber alegado la inconstitucionalidad."],
 "Truco: **desestimatoria** (perdió el recurso) y **alegada** la inconstitucionalidad. Sin alegarla no hay indemnización.")
e(P+"006", RP, "Art. 32.5"+L40, [
 "Esta es la que NO es necesaria, y por eso es la que hay que marcar. Aquí lo declarado contrario al Derecho de la Unión puede ser **cualquier norma**, no solo una con rango de ley (**art. 32.5**).",
 "No. Sí es necesario: la norma debe tener por objeto conferir derechos (**art. 32.5.a**).",
 "No. Sí es necesario: el incumplimiento debe estar suficientemente caracterizado (**art. 32.5.b**).",
 "No. Sí es necesario: debe haber causalidad directa (**art. 32.5.c**)."],
 "La **ley inconstitucional** (art. 32.4) exige rango de ley. La **norma contraria al Derecho de la UE** (art. 32.5) no: vale cualquier norma.")
e(P+"007", RP, "Art. 34.1, párrafo 2"+L40, [
 "No. No son cuatro años.",
 "Es esta. Los daños de los **cinco años anteriores** a la publicación de la sentencia (**art. 34.1**).",
 "No. No son años posteriores ni cuatro años.",
 "No. Son años **anteriores**, no posteriores."])
e(P+"008", RP, "Art. 32.7"+L40, [
 "Es esta. La de la Administración de Justicia se rige por la **Ley Orgánica del Poder Judicial** (**art. 32.7**).",
 "No. La LJCA regula el proceso contencioso, no esta responsabilidad.",
 "No. La LOTC no regula la responsabilidad por el funcionamiento de la Justicia ordinaria.",
 "No. La Ley de Enjuiciamiento Civil tampoco."])
e(P+"009", RP, "Art. 32.8"+L40, [
 "Es esta. Lo tramita el **Ministerio de Justicia**, con audiencia al **Consejo de Estado** (**art. 32.8**).",
 "No. No es el Tribunal de Cuentas.",
 "No. No es Hacienda quien lo tramita.",
 "No. Ni Hacienda ni el Tribunal de Cuentas."],
 "Quien **tramita** es Justicia (con audiencia al Consejo de Estado). Quien **fija el importe** es el Consejo de Ministros.")
e(P+"010", RP, "Art. 32.8"+L40, [
 "No. El Consejo de Estado solo es oído, no fija el importe.",
 "Es esta. El **Consejo de Ministros** fija el importe (**art. 32.8**).",
 "No. El Ministro de Justicia tramita, pero no fija el importe.",
 "No. El Tribunal Constitucional declara el funcionamiento anormal, pero no fija la cuantía."])
e(P+"011", RP, "Art. 33.1"+L40, [
 "No. En fórmulas conjuntas la responsabilidad frente al particular es solidaria **en todo caso**, el instrumento solo reparte la responsabilidad entre ellas.",
 "No. La solidaridad frente al particular no depende de poder determinar la responsabilidad de cada una.",
 "No. No es mancomunada.",
 "Es esta. Frente al particular, **solidaria en todo caso**. El instrumento regulador solo reparte entre Administraciones (**art. 33.1**)."],
 "Fórmulas conjuntas: solidaria **siempre** frente al particular. Otros supuestos de concurrencia: solo es solidaria si **no se puede** repartir.")
e(P+"012", RP, "Art. 33.3"+L40, [
 "No. La intensidad de la intervención es criterio del art. 33.2, no del 33.3.",
 "Es esta. Si no lo dicen los Estatutos o reglas, la **Administración con mayor participación en la financiación** (**art. 33.3**).",
 "No. La competencia principal sobre la materia no es el criterio legal.",
 "No. La tutela del interés público tampoco es el criterio."])
e(P+"013", RP, "Art. 33.4"+L40, [
 "No. No son cinco días.",
 "No. No son diez días.",
 "Es esta. **Quince días** para exponer lo que consideren procedente (**art. 33.4**).",
 "No. No son veinte días."])
e(P+"014", RP, "Art. 33.2"+L40, [
 "No. Esa es la regla de las fórmulas conjuntas, no la de los demás casos de concurrencia.",
 "Es esta. Cuando **no pueda determinarse** la responsabilidad de cada una (**art. 33.2**).",
 "No. No es en todo caso: primero se reparte por criterios.",
 "No. Sí hay un supuesto de solidaridad."])
e(P+"015", RP, "Art. 33.2"+L40, [
 "No. La competencia sí es un criterio.",
 "No. El interés público tutelado sí es un criterio.",
 "Esta es la que NO es criterio, y por eso es la que hay que marcar. La **financiación** sirve para decidir **quién tramita** (art. 33.3), no para repartir la responsabilidad.",
 "No. La intensidad de la intervención sí es un criterio."],
 "Criterios del reparto (33.2): **competencia · interés público tutelado · intensidad**. La financiación sirve para elegir la Administración que tramita (33.3).")
e(P+"016", RP, "Art. 34.1"+L40, [
 "No. Aunque el sistema es objetivo, el estado de la ciencia es una excepción legal.",
 "No. No hace falta que concurra fuerza mayor: es una causa distinta.",
 "No. No depende del deber de soportar, es una causa distinta.",
 "Es esta. **No** son indemnizables, sin perjuicio de las **prestaciones asistenciales o económicas** que las leyes prevean (**art. 34.1**)."],
 "Es el llamado **riesgo del desarrollo**: lo que la ciencia de ese momento no podía prever ni evitar no se indemniza.")
e(P+"017", RP, "Art. 34.2"+L40, [
 "No. La legislación patrimonial no se cita en el art. 34.2.",
 "Es esta. **Legislación fiscal** y de **expropiación forzosa** (**art. 34.2**).",
 "No. Ni la presupuestaria ni la patrimonial.",
 "No. La de expropiación sí, pero la presupuestaria no."])
e(P+"018", RP, "Art. 34.2"+L40, [
 "No. Solo en algunos casos.",
 "No. No se habla de daños morales ni psíquicos aquí.",
 "Es esta. En casos de **muerte o lesiones corporales** (**art. 34.2**).",
 "No. También sirve para las lesiones corporales, no solo para la muerte."])
e(P+"019", RP, "Art. 34.3"+L40, [
 "Es esta. El día en que la **lesión efectivamente se produjo** (**art. 34.3**).",
 "No. La fecha de la reclamación no es la referencia.",
 "No. La del inicio del procedimiento tampoco.",
 "No. La de la propuesta de resolución tampoco."],
 "Se calcula con referencia al día de la lesión y luego se **actualiza** a la fecha en que acaba el procedimiento.")
e(P+"020", RP, "Art. 34.3"+L40, [
 "No. No es el IPC.",
 "No. No es el IPC armonizado.",
 "Es esta. **Índice de Garantía de la Competitividad**, fijado por el INE (**art. 34.3**).",
 "No. No es el deflactor del PIB."])
e(P+"021", RP, "Art. 34.4"+L40, [
 "No. Sí hace falta acuerdo con el interesado.",
 "Esta es la que NO es requisito, y por eso es la que hay que marcar. El art. 34.4 no exige que acabe por terminación convencional, basta el **acuerdo con el interesado**.",
 "No. Sí es requisito: que convenga al interés público.",
 "No. Sí es requisito: que sea más adecuado para la reparación debida."],
 "Compensación en especie o pagos periódicos: **más adecuado para reparar · interés público · acuerdo con el interesado**.")
e(P+"022", RP, "Art. 36.1"+L40, [
 "No. El particular no reclama al funcionario directamente.",
 "Es esta. Se reclama **directamente a la Administración** (**art. 36.1**), que luego puede repetir contra el empleado.",
 "No. No cabe elegir entre uno y otra.",
 "No. No se reclama a los dos a la vez."],
 "El particular **solo** reclama a la **Administración**. La acción contra el empleado es después, de la propia Administración (art. 36.2).")
e(P+"023", RP, "Art. 36.2"+L40, [
 "No. La Administración puede exigírsela, aunque el particular solo reclame a ella.",
 "No. La responsabilidad del empleado se exige después de indemnizar, no antes.",
 "No. No es a solicitud del interesado, es **de oficio**.",
 "Es esta. **De oficio**, cuando haya habido **dolo o culpa o negligencia graves** (**art. 36.2**)."],
 "Solo si hay **dolo, culpa o negligencia graves**. Una negligencia leve no basta.")
e(P+"024", RP, "Art. 36.4"+L40, [
 "No. Es correcta: las alegaciones duran **quince días** (**art. 36.4.a**).",
 "No. Es correcta: la audiencia dura **diez días** (**art. 36.4.c**).",
 "Esta es la incorrecta, y por eso es la que hay que marcar. La propuesta de resolución se formula en **cinco días**, no quince (**art. 36.4.d**).",
 "No. Es correcta: la resolución es en **cinco días** (**art. 36.4.e**)."],
 "Plazos: alegaciones **15** · pruebas **15** · audiencia **10** · propuesta **5** · resolución **5**.")
e(P+"025", RP, "Art. 37.2"+L40, [
 "Es esta. No se suspende, **salvo** que la determinación de los hechos en el proceso penal sea **necesaria** (**art. 37.2**).",
 "No. La cuantía no influye en la suspensión.",
 "No. No se suspende en todo caso, solo si los hechos penales son necesarios.",
 "No. Hay un caso en que sí se suspende."])
