from cl6_a import E2, e
AC = "actividad"; PL = "plazos"; AT = "actos"; RE = "recursos"; NU = "nulidad"; IN = "iniciacion"; IS = "instruccion"; FI = "finalizacion"; RV = "revision"; IT = "interesados"
L39 = " Ley 39/2015"
# ---------- Supuesto 6: concesión de costas, plazos, silencio y recursos ----------
P = "c06-sup6-"
e(P+"001", AC, "Art. 21.2 y 21.3.b"+L39, [
 "No. El plazo es de **seis meses**, no de tres.",
 "No. Esa fecha es de tres meses desde la solicitud, y el plazo es de seis.",
 "No. Es el resultado de contar seis meses desde el 17 de noviembre, pero en un procedimiento a solicitud el plazo **no** corre desde el acuerdo de iniciación.",
 "Es esta. En procedimientos a solicitud, el plazo corre desde que la solicitud **entra en el registro electrónico** del órgano competente: 20 de octubre de 2025 más seis meses, **20 de abril de 2026** (**art. 21.3.b**)."],
 "A solicitud: cuenta desde la **entrada en registro**. De oficio: desde el **acuerdo de iniciación**. La fecha de ese acuerdo en este caso es un distractor.")
e(P+"002", AT, "Arts. 40.4 y 43.3"+L39, [
 "No. En notificación electrónica, no hace falta que acceda: basta la puesta a disposición.",
 "Es esta. Basta la **puesta a disposición** en la sede electrónica o en la DEHú (**art. 43.3**), que cumple la obligación del **art. 40.4**.",
 "No. No basta dictarla y acreditar un intento físico: aquí la notificación es electrónica.",
 "No. Los diez días son para el cursado general de la notificación (**art. 40.2**), no sirven para evitar el silencio si el plazo ya venció."])
e(P+"003", AT, "Art. 40.4"+L39, [
 "Es esta. A los solos efectos de cumplir el plazo basta el **texto íntegro** y el **intento de notificación** acreditado (**art. 40.4**).",
 "No. No hace falta indicar si agota la vía para este efecto.",
 "No. No hace falta la expresión de recursos para este efecto.",
 "No. Esos dos extras son lo que exige la notificación completa (**art. 40.2**), no el mínimo del 40.4."])
e(P+"004", AC, "Art. 21.3.b"+L39, [
 "No. En un procedimiento a solicitud, ese acuerdo no marca el inicio del cómputo.",
 "No. Tampoco marca el cómputo del plazo para notificar.",
 "No. La notificación del acuerdo no cambia el cómputo: se cuenta desde la entrada de la solicitud en registro.",
 "Es esta. El plazo se cuenta desde la entrada en el registro de la solicitud, así que ese acuerdo **no produce efecto** en el cómputo (**art. 21.3.b**)."])
e(P+"005", AC, "Arts. 24.1 y 24.2"+L39, [
 "No. Es desestimatorio: la concesión sobre dominio público lleva silencio negativo (**art. 24.1**).",
 "Es esta. **Desestimatorio**, porque estimar transferiría al solicitante facultades sobre el **dominio público** (**art. 24.1**).",
 "No. La prescripción es otra figura y no es efecto del silencio.",
 "No. La caducidad es para procedimientos iniciados de oficio, no a solicitud."])
e(P+"006", AC, "Art. 24.2"+L39, [
 "No. Eso es el silencio **estimatorio**, que sí es acto finalizador.",
 "No. Se puede acreditar por cualquier medio de prueba, el certificado es solo una opción (**art. 24.4**).",
 "Es esta. El silencio **desestimatorio** tiene los **solos efectos** de permitir recurrir (**art. 24.2**).",
 "No. Los actos presuntos se pueden hacer valer ante cualquier persona o Administración (**art. 24.4**)."])
e(P+"007", AC, "Art. 24.3.b"+L39, [
 "No. Eso es el silencio estimatorio, que no es el caso.",
 "Es esta. Tras un silencio **desestimatorio** la Administración resuelve **sin vinculación** al sentido del silencio (**art. 24.3.b**).",
 "No. No está limitada a estimar.",
 "No. No está limitada a desestimar."],
 "Estimatorio: solo se puede dictar una resolución **confirmatoria**. Desestimatorio: **libre**.")
e(P+"008", AC, "Art. 22.2.c"+L39, [
 "No. Es más fuerte que \"podría\": en este caso la suspensión es **automática**.",
 "Es esta. Con la recusación el plazo **se suspende** (no es potestativo), según el **art. 22.2.c**.",
 "No. No depende del motivo de la recusación.",
 "No. Sí permite la suspensión."],
 "Art. 22.1 dice \"se **podrá** suspender\" (potestativa). Art. 22.2 dice \"se **suspenderá**\" (automática). La recusación está en el 22.2.")
e(P+"009", AC, "Art. 22.2.c"+L39, [
 "Es esta. Desde que se plantea **hasta que la resuelve el superior jerárquico** del recusado (**art. 22.2.c**).",
 "No. No empieza cuando el recusado contesta.",
 "No. No termina cuando el recusado contesta: termina cuando lo resuelve el superior.",
 "No. Sí suspende: la recusación es causa de suspensión del plazo (**art. 22.2.c**)."])
e(P+"010", AC, "Art. 24.3 Ley 40/2015", [
 "No. No es acto seguido: el recusado tiene hasta el día siguiente.",
 "Es esta. **En el día siguiente** (**art. 24.3 Ley 40/2015**).",
 "No. Tres días es el plazo del superior para resolver, no el del recusado.",
 "No. Tampoco son tres días naturales: el plazo del recusado es el día siguiente."])
e(P+"011", RE, "Arts. 112.1, 114 y 121"+L39, [
 "Es esta. La directora general **tiene superior jerárquico** (la ministra), así que su resolución no agota la vía y cabe **alzada** (**art. 121**).",
 "No. El extraordinario de revisión solo es contra actos **firmes**.",
 "No. La reposición se reserva para actos que ponen fin a la vía, y aquí no es el caso.",
 "No. La reposición y el contencioso no son alternativos aquí porque aún hay vía administrativa por agotar."])
e(P+"012", RE, "Art. 122.1"+L39, [
 "Es esta. **Un mes** si el acto es expreso (**art. 122.1**).",
 "No. Dos meses es el plazo del contencioso, no el de alzada.",
 "No. Tres meses es el plazo máximo para **resolver** la alzada, no para interponerla.",
 "No. Solo si el acto no es expreso, desde que se produce el silencio."])
e(P+"013", RE, "Art. 121.2"+L39, [
 "No. Puede presentarse también ante quien dictó el acto.",
 "No. El jefe de demarcación no dictó el acto ni es el que resuelve.",
 "No. El jefe de demarcación no es ninguno de los dos órganos legitimados.",
 "Es esta. Ante el que **dictó el acto** (la directora general) o ante el **competente para resolverlo** (la ministra) (**art. 121.2**)."])
e(P+"014", RE, "Art. 121.2"+L39, [
 "No. No puede inadmitirlo por ser ella quien recibe, solo tiene que tramitarlo.",
 "No. El plazo es de **diez** días, no quince.",
 "Es esta. Lo remite al órgano competente en **diez días**, con su **informe** y **copia completa y ordenada del expediente** (**art. 121.2**).",
 "No. No es ella quien lo resuelve, sino su superior."])
e(P+"015", RE, "Art. 121.1"+L39, [
 "No. Es el órgano que dictó el acto, no el que resuelve la alzada.",
 "No. Es un órgano inferior, no resuelve.",
 "No. El Consejo de Ministros no es el superior jerárquico de la directora general.",
 "Es esta. Resuelve el **superior jerárquico** del que dictó el acto: **la ministra** (**art. 121.1**)."])
e(P+"016", RE, "Art. 122.2"+L39, [
 "No. El plazo para resolver es de tres meses, no uno.",
 "Es esta. **Tres meses**, y pasado el plazo se **podrá entender desestimado** (**art. 122.2**).",
 "No. Ni es un mes ni es estimado.",
 "No. Los tres meses son correctos, pero el efecto es desestimatorio."],
 "Excepción (art. 24.1, tercer párrafo): si la alzada es contra una desestimación **presunta** y vence el plazo, se entiende **estimada**.")
e(P+"017", RE, "Art. 122.3"+L39, [
 "No. No se puede reponer una alzada.",
 "No. Tampoco una segunda alzada.",
 "No. Ese recurso no existe.",
 "Es esta. Contra la alzada **no cabe otro recurso administrativo**, salvo el **extraordinario de revisión** en los casos del **art. 125.1** (**art. 122.3**)."])
e(P+"018", RE, "Arts. 9.4 Ley 40/2015 y 114.2.b"+L39, [
 "No. Aquí no hay superior al que acudir.",
 "No. El extraordinario de revisión solo cabe contra actos firmes.",
 "Es esta. Por delegación se considera dictada por la **ministra**. Sus actos **ponen fin a la vía** (**art. 114.2.b**), así que cabe **reposición potestativa**.",
 "No. No hay alzada si la dicta la ministra por delegación."])
e(P+"019", RE, "Arts. 9.4 Ley 40/2015 y 123"+L39, [
 "No. Aunque firme ella, se considera dictada por la ministra.",
 "No. No resuelve el Consejo de Ministros.",
 "No. El jefe de demarcación no resuelve.",
 "Es esta. La reposición la resuelve **el órgano que dictó el acto**. Como es por delegación, **la ministra** (**art. 123**)."])
e(P+"020", RE, "Arts. 124.1 y 124.2"+L39, [
 "No. Eso mezcla alzada: en reposición ambos plazos son de un mes.",
 "No. Tampoco: ambos son de un mes.",
 "Es esta. En **reposición**: **un mes** para interponer y **un mes** para resolver (**art. 124**).",
 "No. Tres meses es el plazo de resolución de la alzada, no de la reposición."],
 "Alzada: **1 mes** interponer, **3 meses** resolver. Reposición: **1 mes** y **1 mes**.")
