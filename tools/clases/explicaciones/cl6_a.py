E2 = {}
def e(i, b, precepto, j, ojo=None):
    E2[i] = dict(bloque=b, precepto=precepto, j=j, ojo=ojo)
O = "organos"
L = " Ley 40/2015"
# ---------- Examen de competencias (Ley 40/2015, arts. 8 a 14) ----------
P = "c06-comp-"
e(P+"001", O, "Art. 8.1"+L, [
 "No. Existen excepciones: la competencia es irrenunciable, pero se puede delegar o avocar (**art. 8.1**).",
 "No. Mezcla técnicas que **no** son excepción a que la ejerza el órgano titular: encomienda, delegación de firma y suplencia no cambian quién la tiene.",
 "No. Faltan la avocación y, además, encomienda, delegación de firma y suplencia no son excepciones al ejercicio por el titular.",
 "Es esta. La competencia es **irrenunciable**, salvo que se **delegue o se avoque** en los términos legales (**art. 8.1**)."],
 "Truco: de las cinco técnicas solo **delegación y avocación** son excepción a que ejerza el titular. Encomienda, firma y suplencia no mueven la competencia.")
e(P+"002", O, "Art. 8.1, párrafo 2"+L, [
 "No. Dice \"sustantivos\", y la ley dice **determinantes**. Es el cambio de una sola palabra.",
 "Es esta. No cambia **quién es el titular**, pero sí los **elementos determinantes de su ejercicio** (**art. 8.1**, párrafo segundo).",
 "No. Sí hay cambio en los elementos determinantes del ejercicio: por eso el que ejerce no es el titular.",
 "No. Es lo contrario: la **titularidad no cambia** en ninguna de estas técnicas."],
 "En la encomienda (art. 11.2) la ley usa \"sustantivos\" y aquí \"determinantes\". Son dos artículos distintos, no los mezcles.")
e(P+"003", O, "Art. 8.2"+L, [
 "Es esta. La desconcentración se hace siempre en órganos **jerárquicamente dependientes** (**art. 8.2**).",
 "No. Desconcentrar no es mover la competencia a un órgano cualquiera: tiene que ser un **subordinado**.",
 "No. No sale de la misma Administración: es **interna** y hacia abajo.",
 "No. Si fuera a otra Administración sería delegación o encomienda, no desconcentración."],
 "Desconcentración: hacia **abajo**, a un órgano jerárquicamente dependiente, y cambia la **titularidad** (por eso se hace por norma, no por acuerdo).")
e(P+"004", O, "Art. 8.3"+L, [
 "Es esta. Si la norma no dice qué órgano, instruye y resuelve el **órgano inferior competente por materia y territorio**; si hay varios, su **superior jerárquico común** (**art. 8.3**).",
 "No. Dice \"superior\" y la ley dice **inferior**. La regla va hacia abajo.",
 "No. La ley exige materia **y** territorio, y el que decide entre varios es el superior común, no el que \"determine\" este.",
 "No. No vale cualquiera: hay un orden, el inferior competente y, si hay varios, el superior común."])
e(P+"005", O, "Arts. 8.2 y 9"+L, [
 "No. En la delegación la **titularidad se queda** en el delegante. Aquí la norma **atribuye la titularidad** y el ejercicio.",
 "No. \"Descentralización\" es transferir funciones a otra persona jurídica, no moverlas entre órganos de un mismo ministerio.",
 "Es esta. Es **desconcentración**: una norma (el real decreto) pasa la **titularidad y el ejercicio** a un órgano **jerárquicamente dependiente** (**art. 8.2**).",
 "No. La encomienda es para actividades **materiales o técnicas** y no cambia la titularidad (**art. 11**)."],
 "Pista: si cambia la **titularidad**, es desconcentración. Si el titular sigue siendo el mismo, es delegación, encomienda, firma o suplencia.")
e(P+"006", O, "Art. 9.1"+L, [
 "No. Es más amplio: la delegación puede hacerse **aunque no haya relación jerárquica**.",
 "Es esta. Se delega en otros órganos de la **misma Administración**, aunque **no sean jerárquicamente dependientes** (**art. 9.1**).",
 "No. Se queda en la misma Administración (o en sus organismos públicos), no en otra distinta.",
 "No. Ni a otra Administración ni exige jerarquía: eso sería una encomienda o un convenio."])
e(P+"007", O, "Art. 9.2"+L, [
 "No. Las relaciones con las **Asambleas Legislativas de las CCAA** no se pueden delegar (**art. 9.2.a**).",
 "No. Las **disposiciones de carácter general** no se delegan (**art. 9.2.b**).",
 "Es esta. Lo vetado es resolver recursos **contra actos del propio órgano**. Aquí el acto es de la Subsecretaría, otro órgano, y sí se puede delegar (**art. 9.2.c**).",
 "No. Las relaciones con la **Presidencia del Gobierno** no se delegan (**art. 9.2.a**)."],
 "Indelegables (art. 9.2): relaciones con Jefatura del Estado, Presidencia, Cortes y asambleas · reglamentos · recursos contra actos propios · lo que diga una ley.")
e(P+"008", O, "Art. 9.3"+L, [
 "No. La publicación es obligatoria, tanto para delegar como para revocar.",
 "No. La revocación también se publica.",
 "No. La delegación también se publica.",
 "Es esta. **Ambas** se publican, en el BOE, en el de la CA o en el de la provincia, según la Administración del delegante (**art. 9.3**)."])
e(P+"009", O, "Arts. 9.4 y 121 Ley 39/2015", [
 "No. La resolución se considera dictada por el **director general** (el delegante), y él tiene superior, así que no agota la vía: procede **alzada**.",
 "No. Igual: la reposición es solo cuando se agota la vía, y quien resuelve nunca sería el subdirector.",
 "Es esta. Lo dictado por delegación **se considera dictado por el delegante** (**art. 9.4**). Como el director general tiene superior, procede **alzada ante su superior jerárquico** (**art. 121 Ley 39/2015**).",
 "No. La alzada se resuelve por el **superior** del que dictó el acto, no por el propio director general."])
e(P+"010", O, "Arts. 9.4 Ley 40/2015 y 114.2.b Ley 39/2015", [
 "No. Procede reposición, pero la resuelve el órgano al que se atribuye el acto, que es el secretario de Estado, no el director general.",
 "Es esta. Se considera dictada por el **secretario de Estado** (**art. 9.4**). Sus actos **ponen fin a la vía** (**art. 114.2.b Ley 39/2015**): reposición potestativa, que resuelve él.",
 "No. No cabe alzada: la resolución del secretario de Estado ya agota la vía administrativa.",
 "No. No cabe alzada y, además, el ministro no es quien resuelve."],
 "Regla rápida: lo delegado cuenta como dictado por el **delegante**. Mira si el delegante agota o no la vía.")
e(P+"011", O, "Art. 9.5, párrafo 2"+L, [
 "No. La ley lo permite, con un límite en el tiempo.",
 "No. Hay un límite: no se puede delegar el mismo día que ya se ha emitido el informe preceptivo.",
 "Es esta. Se puede delegar si se hace **antes** de emitirse el informe o dictamen preceptivo (**art. 9.5**, párrafo segundo).",
 "No. Es justo al revés: **una vez emitido** el informe ya no se puede delegar."])
e(P+"012", O, "Art. 9.5"+L, [
 "No. La regla general es que no, pero hay una salvedad.",
 "No. La autorización no la da el órgano delegante: tiene que venir de una **ley**.",
 "Es esta. Lo delegado no se puede re-delegar, **salvo autorización expresa de una ley** (**art. 9.5**).",
 "No. No vale un reglamento: la ley dice **una Ley**, no \"norma con rango legal o reglamentario\"."],
 "El truco está en el rango: \"autorización de una **Ley**\", no de un reglamento.")
e(P+"013", O, "Art. 10"+L, [
 "No. Revocar del todo quitaría la delegación para todos los demás expedientes, y se quiere mantener.",
 "No. La revocación parcial existe, pero lo que describe la pregunta es traerse **un asunto concreto**, que es avocar.",
 "Es esta. **Avocación**: el superior se trae un asunto concreto y la delegación sigue vigente para los demás (**art. 10**).",
 "No. La encomienda es para actividades materiales o técnicas y no mueve la competencia."])
e(P+"014", O, "Art. 10.1, párrafo 2"+L, [
 "No. El subsecretario no puede avocar: la delegación fue de un órgano **no jerárquico** del secretario general técnico.",
 "Es esta. Si se delega en órganos **no dependientes jerárquicamente**, solo avoca **el delegante** (**art. 10.1**, párrafo segundo). El SGT depende del subsecretario, no del secretario de Estado.",
 "No. Solo uno de los dos puede avocar, el delegante.",
 "No. Sí se puede delegar en órganos no dependientes (**art. 9.1**). Aquí precisamente se aplica la regla especial de avocación."],
 "Regla: en delegaciones **sin jerarquía**, avoca solo el delegante.")
e(P+"015", O, "Art. 10.2"+L, [
 "No. La avocación **no se publica** y, además, aquí aparece mal la fecha.",
 "No. No hay publicación en boletín: lo que hay es **notificación a los interesados**.",
 "No. Falta el momento correcto: puede ser con anterioridad **o simultáneamente** a la resolución final.",
 "Es esta. No se publica. Se **notifica a los interesados**, antes o a la vez que la resolución final (**art. 10.2**). No cabe recurso contra el acuerdo de avocación."],
 "Delegación y revocación se **publican** (art. 9.3). La avocación se **notifica** (art. 10.2). Es la confusión clásica.")
e(P+"016", O, "Art. 11.1"+L, [
 "No. En la delegación el ejercicio pasa al delegado, aquí se encarga solo la **actividad material** y el ayuntamiento conserva los actos jurídicos.",
 "Es esta. **Encomienda de gestión**: actividad **material o técnica** por falta de medios, y el encomendante sigue dictando los actos jurídicos (**art. 11**).",
 "No. La delegación de firma solo cambia quién firma, no quién hace la actividad.",
 "No. La desconcentración cambia la titularidad y es hacia órganos dependientes."])
e(P+"017", O, "Art. 11.3.b"+L, [
 "No. Entre Administraciones distintas no basta un acuerdo: hace falta **convenio**.",
 "Es esta. Entre Administraciones **distintas** se formaliza con **convenio**, publicado en el boletín de la Administración **encomendante**: aquí, el **BOP** (**art. 11.3.b**).",
 "No. Se publica en el boletín de la Administración **encomendante**, que es el ayuntamiento, así que no el BOE.",
 "No. La publicación es **requisito de eficacia**, no se puede omitir."],
 "Misma Administración: acuerdo expreso. Distintas: **convenio**. En ambos casos, publicación para que sea eficaz.")
e(P+"018", O, "Art. 12"+L, [
 "No. Se puede delegar la firma tanto de competencias **propias** como **delegadas** (**art. 12.1**).",
 "Es esta. Cabe delegar la firma aunque la competencia sea delegada, y en las resoluciones **se hace constar** que se firman por delegación y la autoridad de procedencia (**art. 12.1 y 12.3**).",
 "No. La delegación de firma **no necesita publicación** para ser válida (**art. 12.2**).",
 "No. Delegar la firma no obliga a delegar también la competencia: de hecho la competencia no cambia."])
e(P+"019", O, "Art. 13.1"+L, [
 "Es esta. Si no hay suplente designado, la competencia la ejerce quien designe **el órgano inmediato superior** del que depende (**art. 13.1**). Aquí, el subsecretario.",
 "No. El ministro no es el inmediato superior: entre el ministro y la Secretaría General Técnica está la Subsecretaría.",
 "No. No puede designarlo el propio abstenido: lo hace su superior inmediato.",
 "No. No se baja a un inferior: la regla va **hacia arriba**."])
e(P+"020", O, "Art. 14.3"+L, [
 "No. Entre órganos de distintas Administraciones no hay conflicto de atribuciones.",
 "Es esta. Solo entre órganos de la **misma Administración, no relacionados jerárquicamente** (**art. 14.3**).",
 "No. Si hay relación jerárquica lo resuelve el superior, no hay conflicto de atribuciones.",
 "No. La clave es que no estén relacionados jerárquicamente. \"Superior común\" no es el criterio de la ley."],
 "Además, solo mientras el procedimiento no haya terminado (art. 14.3).")

# ---------- Supuesto 5: Comisión interministerial (arts. 15 a 22) ----------
P = "c06-sup5-"
e(P+"001", O, "Art. 22.2"+L, [
 "No. Los acuerdos del Consejo de Ministros son para grupos o comisiones de trabajo (**art. 22.3**), no para órganos con competencia de control.",
 "Es esta. Es interministerial, su presidente es un ministro (rango superior a director general) y controla a otros órganos: **Real Decreto** (**art. 22.2**).",
 "No. La Orden ministerial conjunta se usa si el presidente es director general o inferior.",
 "No. La orden de un solo ministro es para órganos **ministeriales**, no interministeriales."],
 "Interministerial con presidente de rango superior a director general: **Real Decreto**. Resto de interministeriales: **orden conjunta**. Ministeriales: **orden ministerial**.")
e(P+"002", O, "Art. 20.1"+L, [
 "No. Con dos personas no es un órgano colegiado.",
 "Es esta. **Tres o más** personas (**art. 20.1**).",
 "No. Cinco es más de lo que pide la ley.",
 "No. Siete es más de lo que pide la ley."])
e(P+"003", O, "Art. 16.1"+L, [
 "Es esta. La ley admite una **persona al servicio de la Administración correspondiente**, que en la AGE será alguien de la AGE (**art. 16.1**).",
 "No. Debe ser de la Administración **correspondiente**, no de cualquiera.",
 "No. La ley no exige rango de director general ni superior.",
 "No. Puede ser miembro del órgano, pero no es obligatorio."],
 "Secretario: **miembro o personal de la Administración**. Si es miembro, voz y voto. Si no lo es, voz **sin voto** (**art. 19.4.a**).")
e(P+"004", O, "Art. 19.4.a"+L, [
 "No. Sin condición de miembro no tiene voto.",
 "No. Participa **con voz**, no sin ella.",
 "No. Es al revés: con voz y sin voto.",
 "Es esta. El secretario no miembro asiste **con voz y sin voto** (**art. 19.4.a**)."])
e(P+"005", O, "Art. 17.1"+L, [
 "Es esta. Regla general: **a distancia permitido**, salvo que su reglamento interno lo prohíba expresa y excepcionalmente (**art. 17.1**).",
 "No. La regla es la contraria: se puede, salvo prohibición expresa.",
 "No. No es \"en todo caso\": el reglamento interno puede excluirlo.",
 "No. Sí se puede, la ley lo permite como regla."])
e(P+"006", O, "Art. 17.2"+L, [
 "No. Se necesita la **mitad**, no la tercera parte.",
 "Es esta. Presidente, secretario y **la mitad, al menos, de los miembros** (**art. 17.2**).",
 "No. No hace falta mayoría, basta la mitad.",
 "No. No hace falta la totalidad."])
e(P+"007", O, "Art. 19.3.a"+L, [
 "No. La antelación mínima es de **dos** días.",
 "Es esta. **Dos días** de antelación mínima con el orden del día (**art. 19.3.a**).",
 "No. Cinco es más de lo que exige la ley.",
 "No. Setenta y dos horas serían tres días, la ley pide dos."])
e(P+"008", O, "Art. 17.2, párrafo 3"+L, [
 "Es esta. Reunidos **el secretario y todos los miembros**, pueden constituirse sin convocatoria si **lo deciden todos** (**art. 17.2**, último párrafo).",
 "No. No hace falta declarar urgencia: lo que se necesita es que lo decidan **todos**.",
 "No. No basta la mayoría de miembros: tienen que estar **todos**.",
 "No. Sí es posible en ese caso (**órgano colegiado universal**)."],
 "No confundas: **constituirse sin convocatoria** (todos presentes y todos de acuerdo, art. 17.2) con **tratar un punto fuera del orden del día** (todos presentes y urgencia por mayoría, art. 17.4).")
e(P+"009", O, "Art. 17.4"+L, [
 "No. La urgencia se declara por **mayoría**, no por unanimidad.",
 "Es esta. Solo si asisten **todos** los miembros y se declara la urgencia por el **voto favorable de la mayoría** (**art. 17.4**).",
 "No. Estar la mayoría reunida no basta: han de asistir todos.",
 "No. Sí se puede, con esa excepción."])
e(P+"010", O, "Art. 19.3.c"+L, [
 "No. Ni puede abstenerse, ni la abstención le exoneraría de responsabilidad.",
 "No. No puede abstenerse: es miembro nato por su cargo.",
 "No. El voto particular no cambia nada aquí: no puede abstenerse.",
 "Es esta. Los **miembros natos** que son autoridades o personal público **no pueden abstenerse** (**art. 19.3.c**)."],
 "Votar en contra **sí** exime de responsabilidad (art. 17.6). Abstenerse también, pero a los miembros natos no se les deja.")
e(P+"011", O, "Art. 19.5"+L, [
 "No. Ser miembro nato impide abstenerse, pero no formular voto particular.",
 "No. El vicepresidente puede discrepar y emitir voto particular.",
 "Es esta. Quien discrepe puede formular voto particular **por escrito en dos días**, que se incorpora al texto aprobado (**art. 19.5**).",
 "No. El plazo es de **dos** días, no tres."])
e(P+"012", O, "Art. 17.5"+L, [
 "Es esta. Los acuerdos se adoptan por **mayoría de votos** (**art. 17.5**).",
 "No. No se exige mayoría cualificada.",
 "No. No se exige mayoría cualificada de los miembros.",
 "No. No hace falta unanimidad."])
e(P+"013", O, "Art. 19.2.d"+L, [
 "No. La ley no prevé segunda votación automática.",
 "No. No se suspende la sesión: la ley da un criterio inmediato.",
 "No. Un empate no hace decaer el acuerdo.",
 "Es esta. El empate lo **dirime el voto del presidente** (**art. 19.2.d**)."])
e(P+"014", O, "Arts. 19.2 y 19.4.e"+L, [
 "Es esta. Expedir certificaciones es función del **secretario**, no del presidente (**art. 19.4.e**).",
 "No. Ostentar la representación **sí** es función del presidente (**art. 19.2.a**).",
 "No. Asegurar el cumplimiento de las leyes **sí** es función del presidente (**art. 19.2.e**).",
 "No. Dirimir empates con su voto **sí** es función del presidente (**art. 19.2.d**)."],
 "Presidente: representa, convoca, preside, dirime, cumple leyes, **visa** actas. Secretario: asiste, convoca por orden, actas, **certifica**.")
e(P+"015", O, "Art. 17.6"+L, [
 "Es esta. Quien **vota en contra** o **se abstiene** queda exento de la responsabilidad (**art. 17.6**). Como el ministro no puede abstenerse por ser miembro nato, la salida es votar en contra.",
 "No. Es miembro nato, no puede abstenerse.",
 "No. Que conste su intervención en el acta no le exime de responsabilidad.",
 "No. Sí hay vía: votar en contra."],
 "Cuidado: la abstención exonera según el art. 17.6, pero a un miembro nato no se le permite abstenerse (art. 19.3.c). Por eso el camino válido aquí es el voto en contra.")
e(P+"016", O, "Art. 16.2"+L, [
 "No. Presidir y moderar debates es del presidente (**art. 19.2.c**).",
 "No. Asegurar el cumplimiento de las leyes es del presidente (**art. 19.2.e**).",
 "Es esta. El secretario **vela por la legalidad formal y material** de las actuaciones (**art. 16.2**).",
 "No. Convocar y fijar el orden del día lo acuerda el presidente (**art. 19.2.b**)."])
e(P+"017", O, "Art. 19.5"+L, [
 "Es esta. Se aprueban en la **misma sesión o en la siguiente** (**art. 19.5**).",
 "No. No es obligatorio que sea en la misma.",
 "No. No es obligatorio que sea en la siguiente.",
 "No. No hay plazo de tres días."])
e(P+"018", O, "Art. 19.5"+L, [
 "Es esta. El **secretario** puede certificar los acuerdos antes de aprobarse el acta, **haciendo constar** que aún no está aprobada (**art. 19.5**).",
 "No. Certifica el secretario, no el vicepresidente.",
 "No. El presidente **visa**, pero quien certifica es el secretario.",
 "No. Sí se pueden emitir, con esa advertencia."])
e(P+"019", O, "Art. 19.3, último párrafo"+L, [
 "No. Tampoco es solo el presidente: puede otorgarse a cualquier miembro.",
 "No. No se limita al presidente y vicepresidente.",
 "No. No se limita al presidente y secretario.",
 "Es esta. Un miembro puede **representar al órgano** si una **norma** o un **acuerdo del propio órgano** para ese caso concreto se lo atribuye (**art. 19.3**)."])
e(P+"020", O, "Art. 16.3"+L, [
 "Es esta. Si un miembro suple al secretario, **conserva todos sus derechos** como miembro (**art. 16.3**), también el voto.",
 "No. Quien suple al secretario **no pierde** su voto de miembro (**art. 16.3**).",
 "No. No hay una regla de \"menor rango\".",
 "No. La suplencia no se limita a enfermedad: también vacante y ausencia."])

# ---------- Mini supuesto 3: abstención y recusación (Ley 40/2015, arts. 23 y 24) ----------
P = "c06-mini3-"
e(P+"001", O, "Arts. 23 y 24"+L, [
 "No. La Ley 39/2015 regula el procedimiento, pero la abstención y la recusación están en la **Ley 40/2015**.",
 "Es esta. **Arts. 23 y 24 de la Ley 40/2015** (sección 4.ª del capítulo II).",
 "No. La Ley del Gobierno no regula la abstención de funcionarios en el procedimiento.",
 "No. Esa ley es de altos cargos, no de la imparcialidad en el procedimiento."])
e(P+"002", O, "Art. 23.1"+L, [
 "Es esta. Se abstiene y lo **comunica a su superior inmediato**, que **resolverá lo procedente** (**art. 23.1**).",
 "No. El superior **resuelve lo procedente**, no está obligado a apartarlo siempre.",
 "No. Se comunica al **superior inmediato**, no a quien lo designó.",
 "No. La recusación la plantean los **interesados**, no uno mismo."])
e(P+"003", O, "Art. 23.2"+L, [
 "No. El interés personal **sí** es causa (**art. 23.2.a**).",
 "No. La amistad íntima o enemistad manifiesta **sí** es causa (**art. 23.2.c**).",
 "Esta es la que NO es causa, y por eso es la que hay que marcar. La ley dice **\"tener\"** un vínculo matrimonial o análogo, no \"haber tenido\" (**art. 23.2.b**).",
 "No. Haber sido perito o testigo en el procedimiento **sí** es causa (**art. 23.2.d**)."],
 "Truco de redacción: \"**haber tenido**\" un vínculo no es causa, \"**tener**\" sí. Atento a los tiempos verbales.")
e(P+"004", O, "Art. 23.4 y 23.5"+L, [
 "No. No invalida todos los actos del procedimiento.",
 "No. Tampoco todos los actos de esa persona: la ley no habla de invalidez automática.",
 "No. No distingue entre desfavorables y favorables.",
 "Es esta. **No implica necesariamente la invalidez** de los actos. Lo que da es **responsabilidad** (**art. 23.4 y 23.5**)."])
e(P+"005", O, "Art. 24.1"+L, [
 "No. No hay plazo de diez días.",
 "No. No hay plazo de quince días.",
 "No. No tiene que ser antes de la audiencia.",
 "Es esta. Los interesados pueden recusar **en cualquier momento** de la tramitación (**art. 24.1**)."])
e(P+"006", O, "Art. 24.2"+L, [
 "No. La ley exige **escrito**, no \"cualquier medio\".",
 "Es esta. Se plantea **por escrito** expresando la causa (**art. 24.2**).",
 "No. La recusación no puede plantearse de palabra, hace falta escrito.",
 "No. No puede ser solo verbal."])
e(P+"007", O, "Art. 24.3"+L, [
 "No. El plazo es el **día siguiente**.",
 "Es esta. **En el día siguiente** el recusado manifiesta a su superior si se da la causa (**art. 24.3**).",
 "No. No son dos días, es solo el día siguiente a la recusación.",
 "No. No son tres días (esos son para que el superior resuelva si el recusado lo niega)."])
e(P+"008", O, "Art. 24.3"+L, [
 "No. No basta con que reconozca la causa: **el superior** debe apreciarla también.",
 "No. La sustitución es **acto seguido**, no al día siguiente, y solo si aprecia la causa.",
 "No. El plazo es acto seguido.",
 "Es esta. Si el recusado la reconoce y el superior **aprecia la causa**, lo sustituye **acto seguido** (**art. 24.3**)."])
e(P+"009", O, "Art. 24.4"+L, [
 "No. Acto seguido es la sustitución, no el plazo para resolver una recusación negada.",
 "No. No es al día siguiente.",
 "Es esta. Si el recusado niega la causa, el superior **resuelve en tres días**, tras los informes y comprobaciones oportunos (**art. 24.4**).",
 "No. No se le mantiene sin resolver: se resuelve en tres días."],
 "Plazos de recusación: recusado manifiesta **al día siguiente** · superior sustituye **acto seguido** (si la reconoce) · superior resuelve **en 3 días** (si la niega).")
e(P+"010", O, "Art. 24.5"+L, [
 "Es esta. **Contra lo resuelto no cabe recurso**, pero puede alegarse al recurrir el **acto final** (**art. 24.5**).",
 "No. La reposición no cabe contra esta decisión.",
 "No. La alzada no cabe contra esta decisión.",
 "No. Ese recurso no existe en el procedimiento administrativo común."])
