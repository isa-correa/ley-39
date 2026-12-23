from cl7_a import E2, e, RP, RE, AC, AT, PL, IN, NU, L39, L40
IT = "interesados"; IS = "instruccion"; FI = "finalizacion"
# ---------- Supuesto 7 · Responsabilidad patrimonial (tres procedimientos en Sanidad) ----------
P = "c07-sup7-"
e(P+"001", RP, "Arts. 67.1 y 16.4"+L39, [
 "No. El 18 de julio de 2025 sería un año desde el accidente, pero con daños físicos el año cuenta desde la **curación**.",
 "No. El derecho prescribía el 2 de septiembre de 2025, pero se presentó el 29 de agosto: antes de esa fecha, en plazo.",
 "No. Ese plazo no es el de la ley: el año acaba en 2025, no en 2026.",
 "Es esta. El año cuenta desde el **alta** (2 de septiembre de 2024) y vence el 2 de septiembre de 2025. Se presentó el **29 de agosto** en un registro válido, y vale la fecha de presentación, no la de entrada en la AGE (**arts. 67.1 y 16.4**)."],
 "Presentar en el registro de **cualquier Administración** (art. 16.4) vale: cuenta el día en que se presenta, aunque el escrito llegue después a su destino.")
e(P+"002", IT, "Art. 5.1"+L39, [
 "No. En responsabilidad patrimonial no hace falta abogado.",
 "Es esta. Los interesados con capacidad de obrar **pueden actuar por medio de representante** (**art. 5.1**).",
 "No. La inscripción en el registro de apoderamientos es **una** forma de acreditar, no un requisito obligatorio.",
 "No. Es al revés: puede actuar por representante cualquiera, no solo quien carece de capacidad."])
e(P+"003", IT, "Art. 5.3 y 5.4"+L39, [
 "No. Ser abogada colegiada no presume la representación.",
 "No. Presentar una reclamación no es un acto de mero trámite, y solo en esos se presume.",
 "No. La inscripción en el registro de apoderamientos es una forma posible, pero no es obligatoria.",
 "Es esta. Hay que acreditarla por **cualquier medio válido en Derecho** que deje constancia fidedigna (**art. 5.3 y 5.4**)."],
 "Solo los **actos de mero trámite** se presumen representados. Para reclamar, recurrir o pedir, hay que **acreditar**.")
e(P+"004", IT, "Art. 5.6"+L39, [
 "Es esta. **Diez días** para subsanar, o más si el caso lo pide (**art. 5.6**), y el acto se tiene por realizado.",
 "No. El plazo es de diez días, no quince, y no se cambia la fecha de presentación.",
 "No. La falta de acreditación no invalida el acto ni obliga a archivar.",
 "No. Para reclamar sí hay que acreditar la representación."])
e(P+"005", RP, "Art. 81.1 y 81.2"+L39, [
 "No. El dictamen del Consejo de Estado solo es preceptivo desde 50.000 euros, y aquí son 35.000.",
 "No. Falta el informe del servicio, que es preceptivo siempre.",
 "Es esta. Solo el **informe del servicio** causante del daño. El dictamen es desde **50.000 euros** (**art. 81.1**).",
 "No. El informe del servicio es obligatorio, no solo posible."])
e(P+"006", PL, "Arts. 21.3.b, 40.4 y 43.3"+L39, [
 "No. No hay silencio: se resolvió dentro de plazo.",
 "No. Tampoco, pero además en responsabilidad el silencio es desestimatorio.",
 "No. No hubo caducidad ni silencio.",
 "Es esta. A solicitud el plazo cuenta desde la **entrada en el registro del órgano competente** (4 de septiembre): seis meses acaban el 4 de marzo de 2026. La **puesta a disposición** el 3 de marzo ya cumple la obligación de notificar (**arts. 40.4 y 43.3**)."],
 "Para cumplir el plazo basta con **intentar** la notificación o **ponerla a disposición**. No hace falta que el interesado acceda.")
e(P+"007", AC, "Art. 43.2"+L39, [
 "Es esta. Diez días **naturales** desde el 3 de marzo: el último día es el **13 de marzo** (viernes) (**art. 43.2**).",
 "No. El día 14 ya habría pasado el plazo.",
 "No. El 17 no es un día que corresponda al cómputo de diez días naturales.",
 "No. Sí podría entenderse rechazada: la abogada colegiada está obligada a relacionarse por medios electrónicos (**art. 14.2.c**)."],
 "Rechazo tácito: solo si la notificación electrónica es **obligatoria o elegida**. Pasan **diez días naturales** sin acceder.")
e(P+"008", NU, "Arts. 92 y 48.1 Ley 39/2015", [
 "No. La incompetencia es por razón de **jerarquía**, y la nulidad exige incompetencia **manifiesta por materia o territorio** (**art. 47.1.b**).",
 "Es esta. Debía resolver el **Ministro** y resolvió el Secretario de Estado: incompetencia **jerárquica**, que es causa de **anulabilidad** (**art. 48.1**).",
 "No. No es una simple irregularidad: infringe una norma de competencia.",
 "No. La resolución tiene un vicio."],
 "Incompetencia: **materia o territorio y manifiesta = nulo**. **Jerarquía = anulable**.")
e(P+"009", RE, "Arts. 30.4 y 124"+L39, [
 "Es esta. Se notificó (accedió) el 13 de marzo. El plazo de **un mes** acaba el mismo día del mes siguiente: **13 de abril** (lunes) (**art. 30.4**).",
 "No. El 14 de abril sería contar un día de más.",
 "No. Tres meses es el plazo del recurso de alzada contra actos presuntos, no contra un expreso.",
 "No. El 3 de abril sería contar desde la puesta a disposición, pero se entiende practicada al **acceder**."],
 "Plazos en meses: **de fecha a fecha**. Notificado el 13 → acaba el 13 del mes siguiente.")
e(P+"010", RE, "Art. 11.1.a LJCA y 114.2.b"+L39, [
 "No. Las Secciones del Tribunal Central de Instancia no son competentes aquí.",
 "No. El TSJ no conoce de actos de un Secretario de Estado.",
 "Es esta. La **Sala de la Audiencia Nacional** conoce de los actos de Ministros y Secretarios de Estado (**art. 11.1.a LJCA**), y lo suyo **pone fin a la vía** (**art. 114.2.b**).",
 "No. Los actos de los Secretarios de Estado ya agotan la vía administrativa, no hace falta recurrir antes."])
e(P+"011", RP, "Art. 67.1"+L39, [
 "No. El 9 de septiembre de 2024 serían cinco meses, no un año.",
 "No. El 9 de diciembre de 2024 tampoco es un año.",
 "Es esta. Daño material en el acto: **un año** desde el hecho, el **9 de abril de 2025** (**art. 67.1**).",
 "No. Sí se puede: el hecho es claro (9 de abril de 2024) y el daño es material."])
e(P+"012", IN, "Art. 16.4"+L39, [
 "No. No tiene que ser solo electrónico: puede ser presencial.",
 "No. No tiene que presentarla en ese registro electrónico concreto.",
 "No. No es obligatorio presentarla en una oficina de la AGE.",
 "Es esta. Estuvo bien, y además podía presentarla en **cualquiera de los lugares del art. 16.4**."],
 "Art. 16.4: registro del órgano, de cualquier Administración (art. 2.1), oficinas de Correos, representaciones diplomáticas y oficinas de asistencia.")
e(P+"013", PL, "Arts. 21.3.b y 91.3"+L39, [
 "No. Tres meses (2 de julio) no es el plazo de responsabilidad.",
 "Es esta. Seis meses desde el **2 de abril de 2025**: acaban el **2 de octubre de 2025** (jueves) (**art. 91.3**).",
 "No. El 3 de octubre contaría un día de más.",
 "No. El 2 de abril de 2026 serían doce meses."])
e(P+"014", RP, "Art. 34.4"+L40, [
 "No. Sí se puede sustituir.",
 "No. Sin acuerdo con el interesado no vale, aunque convenga al interés público.",
 "Es esta. Se puede, **siempre que haya acuerdo** con el interesado, sea más adecuado y convenga al interés público (**art. 34.4**).",
 "No. La falta de crédito no es un criterio que contemple la ley."])
e(P+"015", RP, "Art. 36.2"+L40, [
 "Es esta. Con **negligencia leve** no se puede exigir responsabilidad al empleado: hace falta **dolo, culpa o negligencia graves** (**art. 36.2**).",
 "No. Sí puede exigirla, pero solo en los casos legales.",
 "No. No solo en el dolo: también cuando hay culpa o negligencia graves.",
 "No. Ni siquiera con graves es \"en todo caso\": se hace tras un procedimiento y ponderando criterios."])
e(P+"016", RP, "Art. 67.1"+L39, [
 "No. Sí se puede iniciar de oficio.",
 "No. No es que le quedase plazo: justo por eso procede iniciarlo, porque el derecho no había prescrito.",
 "No. El año no empieza el día del error (12 de febrero) sino con la **curación**.",
 "Es esta. Hubo daño físico, y el año cuenta desde el **alta** (18 de febrero de 2025). El derecho no prescribía hasta el **18 de febrero de 2026** (**arts. 65.1 y 67.1**)."])
e(P+"017", RP, "Art. 65.2"+L39, [
 "Es esta. **Diez días** (**art. 65.2**).",
 "No. No son quince.",
 "No. No son cinco.",
 "No. No son veinte."])
e(P+"018", RP, "Art. 65.2"+L39, [
 "No. No se entiende que desiste: no ha iniciado ella el procedimiento.",
 "No. Tampoco se entiende que renuncie.",
 "No. No se le avisa de caducidad: aquí el procedimiento sigue.",
 "Es esta. Se **sigue la instrucción** aunque no se persone (**art. 65.2**)."])
e(P+"019", RP, "Art. 81.1"+L39, [
 "Es esta. **Preceptivo** y no puede pasar de **diez días** (**art. 81.1**).",
 "No. Es preceptivo, pero el plazo no es de quince días.",
 "No. No es facultativo.",
 "No. Ni facultativo ni quince días."])
e(P+"020", RP, "Art. 22.1.d"+L39, [
 "No. La suspensión no está limitada a quince días.",
 "No. El tope no es de dos meses.",
 "Es esta. **Sí se puede** suspender y el tope es de **tres meses** (**art. 22.1.d**).",
 "No. No es obligatorio suspender: la ley dice \"podrá\"."],
 "Informes preceptivos: la suspensión es **potestativa**, hasta **3 meses**. Solo el dictamen del Consejo de Estado en tramitación **simplificada** suspende automáticamente.")
e(P+"021", RP, "Art. 81.2"+L39, [
 "No. 30.000 no es el umbral.",
 "No. 30.050 euros es el umbral de competencia judicial, no el del dictamen.",
 "No. Es desde **50.000** (igual o superior), no desde 50.000,01.",
 "Es esta. Desde **50.000 euros** (igual o superior) (**art. 81.2**)."])
e(P+"022", RP, "Art. 81.2"+L39, [
 "No. Diez días es el plazo del informe del servicio.",
 "No. Quince días solo se da en la tramitación simplificada si lo solicita el órgano.",
 "Es esta. En **dos meses** en la tramitación ordinaria (**art. 81.2**).",
 "No. No son tres meses (esa es la duración máxima de la suspensión)."])
e(P+"023", RP, "Art. 81.2 y 22.1.d"+L39, [
 "No. La resolución sí puede separarse del dictamen: no es vinculante.",
 "Es esta. La **audiencia** va **antes** de solicitar el dictamen: el instructor remite la propuesta a los diez días de acabar la audiencia (**art. 81.2**).",
 "No. En la tramitación ordinaria no hay suspensión automática (solo potestativa); la automática es de la simplificada.",
 "No. También se pronuncia sobre la valoración del daño y la cuantía de la indemnización."])
e(P+"024", PL, "Arts. 21.3.a y 91.3"+L39, [
 "Es esta. De oficio cuenta desde el **acuerdo** (3 de marzo de 2025): seis meses, hasta el **3 de septiembre de 2025** (miércoles).",
 "No. El 18 de febrero de 2026 no es un cómputo de seis meses.",
 "No. El 3 de marzo de 2026 serían doce meses.",
 "No. No hace falta conocer la notificación: en el procedimiento de oficio manda la fecha del acuerdo."])
e(P+"025", PL, "Art. 91.3 y 25.1.a"+L39, [
 "Es esta. Con interesada **comparecida**, podrá entender **desestimadas** sus pretensiones (**art. 91.3 y 25.1.a**).",
 "No. En responsabilidad patrimonial el silencio no es estimatorio.",
 "No. No caduca: caducan los procedimientos con efectos desfavorables, y aquí podría haber derechos.",
 "No. La prescripción es otra cosa distinta."])
e(P+"026", RP, "Art. 96.4 y 96.6.g"+L39, [
 "No. Sí es un requisito: que sea inequívoca la causalidad.",
 "No. Sí es un requisito: que sea inequívoca la valoración del daño.",
 "No. Sí es un requisito: que sea inequívoco el cálculo de la cuantía.",
 "Esta es la que NO es requisito, y por eso es la que hay que marcar. Aunque el dictamen sea preceptivo, se puede tramitar de forma simplificada (**art. 96.6.g**)."],
 "En la simplificada **sí cabe** el dictamen del Consejo de Estado: se pide con propuesta y suspende el plazo automáticamente.")
e(P+"027", PL, "Art. 96.6"+L39, [
 "No. Cuenta desde el **día siguiente**, no desde el mismo día.",
 "Es esta. **Treinta días**, desde el **día siguiente** a la notificación del acuerdo (**art. 96.6**).",
 "No. Es treinta días, no un mes, y desde el día siguiente.",
 "No. La ley dice treinta días, no un mes."])
e(P+"028", RP, "Art. 36.2"+L40, [
 "No. No es desde el hecho lesivo.",
 "No. No es desde el inicio del procedimiento.",
 "No. No hay que esperar la firmeza.",
 "Es esta. Desde que **hubiere indemnizado** a los lesionados (**art. 36.2**)."])
e(P+"029", RP, "Art. 36.4"+L40, [
 "No. Las alegaciones son de **quince** días, no cinco.",
 "Es esta. **Pruebas** durante **quince días** (**art. 36.4.b**).",
 "No. La audiencia es de **diez** días.",
 "No. La resolución es en **cinco** días, no diez."],
 "Plazos del art. 36.4: alegaciones **15** · pruebas **15** · audiencia **10** · propuesta **5** · resolución **5**.")
e(P+"030", RE, "Art. 36.5 Ley 40/2015 y 123 Ley 39/2015", [
 "No. Sí cabe recurso en vía administrativa.",
 "No. No cabe alzada: la resolución pone fin a la vía.",
 "Es esta. La resolución declaratoria de responsabilidad **pone fin a la vía administrativa** (**art. 36.5**), así que solo cabe **reposición potestativa** (**art. 123**).",
 "No. No cabe alzada, porque lo que pone fin a la vía no se recurre en alzada."],
 "Lo que **pone fin a la vía** → reposición (potestativa) o contencioso. **Alzada** solo contra lo que **no** la agota.")

# ---------- Supuesto 8 · LPACAP en la oficina de asistencia en materia de registro ----------
P = "c07-sup8-"
e(P+"001", IT, "Art. 14.2.a"+L39, [
 "No. Las personas físicas sí pueden elegir, pero él actuaba por una **persona jurídica**.",
 "Es esta. Actuaba por una **persona jurídica**, obligada a relacionarse por medios electrónicos (**art. 14.2.a**).",
 "No. La colegiación afecta a las personas físicas, no a las jurídicas.",
 "No. La falta de medios no excusa a una persona jurídica."])
e(P+"002", IN, "Art. 68.4"+L39, [
 "No. No se acuerda la no tramitación.",
 "No. La fecha de presentación pasa a ser la de la **subsanación**, no la del asiento en papel.",
 "Es esta. Se **requiere** la presentación electrónica y cuenta como fecha la de la **subsanación** (**art. 68.4**).",
 "No. No es un defecto insubsanable: se subsana."],
 "Obligado a presentar electrónicamente que lo hace en papel: **se le requiere** y la fecha pasa a ser la de la subsanación (puede perder plazo).")
e(P+"003", PL, "Art. 21.2"+L39, [
 "No. Hasta seis meses, no solo tres.",
 "Es esta. Los plazos reglamentarios **no pueden pasar de seis meses**, salvo ley o norma europea (**art. 21.2**).",
 "No. Doce meses no está previsto.",
 "No. Sí hay límite: seis meses."])
e(P+"004", PL, "Art. 24.1"+L39, [
 "No. No hay inadmisión.",
 "No. No hay caducidad en procedimientos a solicitud.",
 "No. Es **desestimatorio** cuando se trata del dominio público, no estimatorio.",
 "Es esta. Ocupar el **dominio público** (el cauce y la ribera) tiene **silencio desestimatorio** (**art. 24.1**)."],
 "Silencio negativo: **petición · dominio público o servicio público · medio ambiente · responsabilidad patrimonial · impugnación de actos**.")
e(P+"005", PL, "Art. 24.3.b"+L39, [
 "No. Sigue obligada a resolver expresamente (**art. 21.1**).",
 "No. No está limitada a desestimar.",
 "No. No está limitada a estimar.",
 "Es esta. Sigue obligada y **sin vinculación** al sentido del silencio: puede estimar o desestimar (**art. 24.3.b**)."],
 "Silencio **positivo**: la resolución posterior solo puede **confirmar**. Silencio **negativo**: libre, puede ser lo contrario.")
e(P+"006", RE, "Art. 9.4 Ley 40/2015 y arts. 114.1.c y 123 Ley 39/2015", [
 "Es esta. Lo dictado **por delegación** se considera dictado por el **delegante** (**art. 9.4 Ley 40**), que es el Presidente. Pone fin a la vía y cabe **reposición** ante él.",
 "No. No cabe alzada si el acto ya agota la vía.",
 "No. No se interpone ante el delegado.",
 "No. Ni alzada ni ante el Comisario."],
 "Delegación: los actos **son del delegante**. Los recursos se dirigen a él, no al que firma.")
e(P+"007", RE, "Arts. 33.1 y 124.1"+L39, [
 "Es esta. **Un mes**: la urgencia **no reduce** los plazos de presentación de recursos (**art. 33.1**).",
 "No. La urgencia no reduce el plazo de los recursos.",
 "No. La urgencia no reduce el plazo de los recursos, y no son naturales.",
 "No. No es de diez días."],
 "La **urgencia** reduce a la mitad los plazos del procedimiento, **salvo** los de **presentar solicitudes y recursos**.")
e(P+"008", IT, "Arts. 5.1 y 14.1"+L39, [
 "No. Las personas físicas **pueden elegir**, no deben usar solo medios no electrónicos.",
 "No. No es porque ella sea interesada: lo es su hijo.",
 "Es esta. Actúa **en representación** de un interesado que **no está obligado** a lo electrónico (**arts. 5.1 y 14.1**).",
 "No. Representar a un menor no impide presentar en papel."])
e(P+"009", IN, "Art. 66.1"+L39, [
 "No. Sí debe llevar el órgano al que se dirige y su código (**art. 66.1.f**).",
 "No. Sí debe identificar el medio o lugar físico de notificación (**art. 66.1.b**).",
 "Esta es la que NO es necesaria, y por eso es la que hay que marcar. El **correo electrónico** para avisos es **voluntario**: \"podrán aportar\" (**art. 66.1.b**).",
 "No. Sí debe contener los hechos, razones y petición (**art. 66.1.c**)."])
e(P+"010", IN, "Art. 66.6"+L39, [
 "Es esta. Si la Administración establece **expresamente** un modelo específico, es de **uso obligatorio** (**art. 66.6**).",
 "No. No es voluntario: lo es el modelo de presentación **masiva** (**art. 66.4**).",
 "No. No existe el uso \"preferente\".",
 "No. No hay excepción para los obligados electrónicos."],
 "Modelos de presentación **masiva**: voluntarios. Modelo **específico** de un procedimiento: **obligatorio**.")
e(P+"011", IN, "Art. 66.3"+L39, [
 "No. No se pide una copia autenticada.",
 "No. Los documentos que acompañen los recoge el art. 16.3, no el 66.3.",
 "No. No exige el número de identificación del funcionario.",
 "Es esta. Un recibo que **acredite la fecha y hora de presentación** (**art. 66.3**)."])
e(P+"012", IT, "Art. 3.1.b"+L39, [
 "No. Los menores tienen capacidad en algunos casos.",
 "No. No necesita asistencia si el ordenamiento permite actuar por sí mismo.",
 "Es esta. Los menores actúan por sí en lo que el ordenamiento les permita **sin asistencia** (**art. 3.1.b**).",
 "No. La edad (16 años) o que sea una actividad educativa no basta: depende del ordenamiento aplicable."])
e(P+"013", IT, "Art. 14.2.c"+L39, [
 "No. Ser autónomo no obliga a relacionarse electrónicamente.",
 "No. Tampoco en los trámites de su actividad: solo obliga la colegiación obligatoria.",
 "Es esta. No está obligado, salvo que su actividad requiera **colegiación obligatoria** y actúe en ella (**art. 14.2.c**).",
 "No. No solo las personas jurídicas: también otros sujetos del art. 14.2."])
e(P+"014", PL, "Arts. 30.4, 41.1 y 43.2"+L39, [
 "No. No cuenta desde la puesta a disposición.",
 "No. Solo se entiende rechazada si la notificación electrónica era obligatoria o elegida, y no es su caso.",
 "Es esta. No estaba obligado ni la eligió, así que cuenta desde el **día siguiente al acceso** (3 de abril) y el 8 de abril el plazo no había vencido (**arts. 30.4 y 43.2**).",
 "No. El plazo no depende de que se notifique en el domicilio."])
e(P+"015", IT, "Art. 15.1"+L39, [
 "No. Puede, porque el órgano tiene sede en un territorio con lengua cooficial.",
 "No. No depende de que haya más interesados.",
 "No. La discrepancia entre varios interesados afecta a la lengua de **tramitación**, no a la del escrito.",
 "Es esta. Puede usar la lengua cooficial porque se dirige a un órgano de la AGE **con sede en su territorio** (**art. 15.1**)."])
e(P+"016", AC, "Art. 56.2"+L39, [
 "Es esta. Antes de iniciar, el órgano competente **para iniciar o instruir** (**art. 56.2**).",
 "No. No es el que resuelve: ese solo adopta medidas una vez iniciado.",
 "No. No es el que resuelve.",
 "No. El que resuelve actúa una vez iniciado el procedimiento (**art. 56.1**)."],
 "**Antes** de iniciar: órgano que inicia o instruye. **Iniciado**: órgano que resuelve.")
e(P+"017", AT, "Art. 41.1"+L39, [
 "No. Aun siendo persona jurídica, hay excepciones.",
 "Es esta. Cuando sea **necesario para asegurar la eficacia** de la actuación (**art. 41.1.b**).",
 "No. No hace falta que la sociedad opte por lo no electrónico.",
 "No. No es siempre así: depende de la necesidad de eficacia."])
e(P+"018", AC, "Art. 56.2"+L39, [
 "No. No son veinte días.",
 "Es esta. Dentro de los **quince días** siguientes (**art. 56.2**).",
 "No. No son diez días.",
 "No. No son cinco días."])
e(P+"019", PL, "Arts. 56.2 y 30.2"+L39, [
 "No. El 19 de marzo contaría 15 días naturales, y los días se cuentan en **hábiles**.",
 "No. El 20 de marzo tampoco: son días hábiles.",
 "No. El 25 de marzo es el último día del plazo, no el siguiente.",
 "Es esta. 15 días **hábiles** desde el 4 de marzo acaban el **25 de marzo**, y las medidas quedan sin efecto **desde el 26** (**arts. 56.2 y 30.2**)."],
 "Plazos en **días**: solo **hábiles** (sin sábados, domingos ni festivos). Plazos en **meses**: de fecha a fecha.")
e(P+"020", RE, "Arts. 56.2 y 112.1"+L39, [
 "No. Reposición cabe contra actos que ponen fin a la vía, y el Director General tiene superior.",
 "Es esta. El acuerdo de iniciación puede recurrirse (**art. 56.2**) y como lo dicta un órgano con **superior jerárquico**, cabe **alzada**.",
 "No. El de revisión es extraordinario.",
 "No. Sí cabe recurso: lo dice el art. 56.2."])

# ---------- Minisupuesto 4 · Responsabilidad patrimonial (AEMET) ----------
P = "c07-mini4-"
e(P+"001", RP, "Art. 81.2"+L39, [
 "No. 20.000 euros no es el umbral.",
 "No. 30.000 euros no es el umbral.",
 "Es esta. **50.000 euros o más**, y la cuantía es la **reclamada**, no la estimada (**art. 81.2**).",
 "No. 40.000 euros no es el umbral."],
 "Cuidado con el verbo: cuantía **reclamada**, no \"estimada\".")
e(P+"002", PL, "Arts. 91.3 y 30.4"+L39, [
 "No. 01/11/2022 no es seis meses, y el sentido sería contrario a la indemnización.",
 "No. No es noviembre ni el silencio sería favorable.",
 "Es esta. Seis meses desde el 31/08/2022: como febrero no tiene día 31, **vence el último día de febrero**, el 28/02/2023, y se puede entender **contraria a la indemnización** (**art. 91.3**).",
 "No. El 01/03/2023 no es el último día, y el sentido no sería favorable."],
 "Si el mes de vencimiento no tiene el día equivalente, el plazo acaba el **último día de ese mes** (art. 30.4).")
e(P+"003", RP, "Art. 34.3"+L40, [
 "Es esta. **Índice de Garantía de la Competitividad** (**art. 34.3**).",
 "No. No existe ese índice.",
 "No. No existe ese índice.",
 "No. No existe ese índice."])
e(P+"004", RE, "Art. 114.1.e"+L39, [
 "No. No cabe alzada: la resolución de responsabilidad patrimonial **pone fin a la vía** (**art. 114.1.e**).",
 "No. No existe el \"recurso potestativo de revisión\".",
 "No. El recurso extraordinario de revisión es para casos tasados, no para esto.",
 "Es esta. Al **agotar la vía administrativa**, cabe **contencioso-administrativo** (o reposición potestativa previa)."],
 "Responsabilidad patrimonial: la resolución **siempre** agota la vía (art. 114.1.e). Nada de alzada.")

# ---------- Retoques de redacción (justificaciones que eran demasiado cortas) ----------
def _r(i, k, t):
    E2[i]["j"][k] = t
_r("c07-rp39-010", 2, "No. El plazo no es de quince días, es de **diez** días desde que acaba la audiencia.")
_r("c07-rp40-007", 0, "No. No son cuatro años: la ley habla de **cinco años** anteriores a la sentencia.")
_r("c07-rp40-011", 2, "No. No es mancomunada: frente al particular es **solidaria**, y cada una responde del total.")
_r("c07-rp40-013", 0, "No. El plazo no es de cinco días, es de **quince** (**art. 33.4**).")
_r("c07-rp40-013", 1, "No. El plazo no es de diez días, es de **quince** (**art. 33.4**).")
_r("c07-rp40-013", 3, "No. El plazo no es de veinte días, es de **quince** (**art. 33.4**).")
_r("c07-rp40-020", 0, "No. No es el IPC: la ley cita el **Índice de Garantía de la Competitividad**.")
_r("c07-sup7-017", 1, "No. El plazo no es de quince días, es de **diez** (**art. 65.2**).")
_r("c07-sup7-017", 2, "No. El plazo no es de cinco días, es de **diez** (**art. 65.2**).")
_r("c07-sup7-017", 3, "No. El plazo no es de veinte días, es de **diez** (**art. 65.2**).")
_r("c07-sup7-019", 2, "No. No es facultativo: el informe del servicio es **preceptivo** (**art. 81.1**).")
_r("c07-sup8-004", 0, "No. No hay inadmisión: la solicitud se admite y el silencio es desestimatorio.")
_r("c07-sup8-007", 3, "No. No es de diez días: la urgencia no reduce los plazos de recurso, sigue siendo **un mes**.")
_r("c07-sup8-018", 0, "No. No son veinte días: el acuerdo de iniciación debe llegar en **quince** (**art. 56.2**).")
_r("c07-sup8-018", 2, "No. No son diez días: el acuerdo de iniciación debe llegar en **quince** (**art. 56.2**).")
_r("c07-sup8-018", 3, "No. No son cinco días: el acuerdo de iniciación debe llegar en **quince** (**art. 56.2**).")
