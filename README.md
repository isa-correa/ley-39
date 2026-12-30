# Test de oposición C1 AGE: Ley 39/2015

Exámenes tipo test con todas las respuestas explicadas. Cuatro acordeones: Ley 39/2015 (LPAC), Ley 40/2015 (LRJSP), Fuentes del Derecho y Contratos, subvenciones y políticas sociales (este último solo en Supuestos).

Se publica tal cual en GitHub Pages: no necesita compilar nada. Solo hay que subir `index.html`, `css`, `js` y `data`.

## Añadir o actualizar preguntas

1. `tools/normalizar.py` limpia el JSON de origen y crea `tools/preguntas.json`.
2. Las respuestas razonadas van en `tools/respuestas/*.json`, por id de pregunta (método en `tools/trabajo/INSTRUCCIONES.md`). Una pregunta repetida en otro test hereda la respuesta de la primera.
3. `python3 tools/construir.py` valida y genera `data/ley39.js`, `data/ley40.js`, `data/jca.js`, `data/fuentes.js`, `data/igualdad.js` y `data/contratos.js`. Solo entran las preguntas con respuesta.

Sube el número `?v=` en `index.html` cuando cambien los datos, para que el móvil no use la versión antigua guardada.

## Lo que más cae

El profesor marca en `Fuentes_Derecho_y_Ley39_fuente.html` lo que más se pregunta (recuadros «Pregunta de examen», frases como «muy preguntado», «a fuego», «clarísima») y lo que casi no cae. Esas marcas están en `tools/marcas.py`, cada una atada a sus artículos y a su norma (Ley 39/2015, Código Civil, Constitución o Ley 50/1997), y `construir.py` se las pone a las preguntas cuyo precepto los cite. Hay tres niveles: Estrella del profesor, Clave de examen y Poco preguntado.

Los apuntes del profesor ya están completos: Fuentes del Derecho y la Ley 39/2015 entera, hasta el art. 133 y las disposiciones. Cuando se actualice el HTML, se añaden las marcas nuevas a `MARCAS` en `tools/marcas.py` y se vuelve a ejecutar `construir.py`. Lo que el profesor explica en clase (ejemplos, trampas, qué marca como IMP) va en el campo `ojo` de la respuesta, empezando por «En clase:».

No es una procedencia: la pregunta sigue siendo Oficial, de Votaciones o la que sea, y además lleva la marca. En Examen, la casilla «Solo estrella y clave de examen» deja solo esas preguntas; sin marcarla, salen mezcladas con el resto. La marca se ve en la cabecera de la pregunta y en Soluciones, donde la justificación dice además qué comentó el profesor.

## Otras administraciones

Preguntas oficiales de exámenes de otras administraciones (Comunidad de Madrid, Junta de Andalucía...) sobre materias que también entran en el temario: Ley 39, Ley 40, LJCA, Fuentes del Derecho y Contratos. Van en `tools/otras/*.json`, uno por convocatoria, con `id`, `oposicion` (el rótulo que sale en la pregunta), `test`, `fuente`, y las preguntas con su respuesta razonada. `construir.py` las mete con el origen «Otras administraciones» y cada una se reparte por su tema y bloque como las demás. La clave de respuesta sale de la plantilla oficial de la convocatoria, y se contrasta con el BOE.

Para añadir una convocatoria: se baja el cuestionario y la plantilla definitiva, se queda uno con las preguntas de nuestras normas, se comprueba que no estén ya (por opciones, no por enunciado: la fórmula «Ley 39/2015, de 1 de octubre, del Procedimiento…» se repite en todas), y se escribe el JSON. Las que ya estaban en Votaciones con su rótulo entre paréntesis, como «(Comunidad de Madrid C1 – 2026)», no se repiten.

Hoy hay 190 preguntas: Madrid C1 2026 (7), Madrid C1 promoción interna 2026 (15 y 17 del extraordinario), Madrid C1 2023 (5 y 2 del extraordinario), Andalucía C1 promoción interna OEP 2024 (29), Andalucía A2 promoción interna OEP 2024 (15), Andalucía A1 Administradores Generales promoción interna OEP 2024 (17) Diputación de Alicante, Técnico Medio de Gestión 2024 (27) y Comunidad de Madrid, Técnico Superior de Administración General A1, rama jurídica (19, más 2 sueltas de otras ramas del mismo examen) y Ayuntamiento de Valladolid, Administrativo promoción interna 2026, primera parte (17) y Ayuntamiento de Beniparrell, Técnico de Administración General (18). Las claves de Madrid C1 son de la plantilla provisional del tribunal; las de Madrid A1 son la plantilla de respuestas publicada con el cuestionario. Pendiente: Andalucía A1 de acceso libre, los supuestos del segundo ejercicio de Valladolid (necesitan el caso entero), otras diputaciones y ayuntamientos.

## Estadísticas

Cada tema y bloque muestra preguntas dominadas, falladas y pendientes. En Examen solo salen las pendientes: una pregunta acertada ya no vuelve a salir y una fallada solo sale en «Repasar solo las falladas» (si la aciertas ahí, pasa a dominada). Las que dejas en blanco siguen pendientes. Cuando quedan menos pendientes que el número elegido, el examen se hace con las que quedan. «Reiniciar estadísticas» lo pone todo a cero y vuelven a salir todas.

Todo se guarda en el navegador con claves `test-c1-*`, para no mezclarse con el test de contratos, que está publicado en el mismo dominio y usa `contratos-*`.

## Ejercicios nuevos (hechos por Claude)

Además de los de clase, hay ejercicios de refuerzo hechos aparte, sobre lo que el profesor marca como más preguntado. Van en `tools/refuerzo/ref-NN.json`, cada uno con su enunciado, sus preguntas y sus respuestas razonadas en el mismo archivo (y su calendario, si lo necesita). `construir.py` los mete en la Ley 39 con el origen «Hecho por Claude», y en Supuestos salen en su propio grupo, «Ejercicios nuevos (hechos por Claude)». Las marcas del profesor se les ponen igual que al resto.

## Supuestos

Los supuestos de cada tema salen en tres grupos: Ejercicios de clase, Exámenes de clase y Supuestos prácticos. Los ejercicios sin enunciado ("Ejercicio nº 11 - Plazos administrativos") y los "Examen nº N" de clase salen en Examen y también en Supuestos. Se elige cuáles en `como_supuesto()` de `tools/construir.py`. Sus preguntas son las mismas, así que las estadísticas se comparten.

## Apuntes

La pantalla principal tiene tres pestañas: Examen, Supuestos y Apuntes. Apuntes muestra los esquemas ordenados como el temario, con visor de zoom y arrastre, buscador por tema o por artículo y el botón «Consultar apuntes» en la justificación de las preguntas que tienen esquema.

Los esquemas son PDF en `tools/apuntes/`. `python3 tools/esquemas.py` (necesita PyMuPDF) los pasa a imágenes en `img/esquemas/` y genera `data/esquemas.js`. Para añadir uno, se mete el PDF, se da de alta en `ESQ` (título, artículos y bloque) y se listan en `PREGUNTAS` los ids de las preguntas que lo enseñan (o una regla que los saque del artículo que cita su precepto, como en los de subsanación y plazos). Hoy hay tres: art. 85 (terminación en los sancionadores), art. 68 frente a art. 73 (subsanación y trámites) y repaso de plazos. Si una pregunta tiene más de un apunte, el visor pone abajo a la izquierda un botón por apunte (además de las flechas de arriba, que pasan de página). El campo `mas` de un esquema añade artículos solo para el buscador.

## Volumen por bloques (tools/volumen.py)

Además de los tres esquemas de `tools/apuntes/`, la web lleva el volumen «Ley 39/2015 por bloques» (Fuentes del Derecho, bloques 1 a 12 y anexo de plazos y fechas: 122 hojas). Se importa con:

```bash
python3 -I tools/volumen.py /ruta/a/Ley39_Apuntes   # copia las hojas a img/esquemas/v-*.webp y escribe tools/volumen.json
python3 tools/esquemas.py                           # regenera data/esquemas.js con todo
```

Cada hoja es un apunte. Los artículos que cubre son, primero, los de su cabecera (`a1` en `volumen.json`, con correcciones a mano en `A1_MANUAL` de `tools/esquemas.py`) y, después, los que cita de pasada (un rango largo como «arts. 112 a 126» no cuenta). A cada pregunta le salen primero los esquemas que tratan su artículo, de más a más concretos; los que solo lo citan, únicamente si hay pocos de los otros; las hojas de práctica («Práctica y trampas», «Checklist...») y las del anexo, las últimas; y los plazos del anexo, solo en preguntas que piden una duración. Salen como mucho 8 (`MAX_POR_PREGUNTA`). Los preceptos mixtos («Arts. 9.4 Ley 40/2015 y 114.2.b Ley 39/2015») se leen norma a norma. Las de la Ley 50/1997 (arts. 25 a 28) enseñan «Cómo se elabora una norma», y las del art. 46 de la LJCA, el repaso de recursos y revisión. Las de Fuentes del Derecho (bloque 0) solo se enseñan en preguntas de fuentes. Si dos hojas tienen el mismo título, el visor le antepone el tema del bloque. Quedan fuera las 4 hojas de texto del volumen (cómo usarlo, método del supuesto y dos de señuelos), que remiten a páginas del PDF.

## Movimiento

Las animaciones van en `js/movimiento.js`, con GSAP 3.13 y su plugin Flip copiados en `js/vendor/` (sin CDN, se publican con el resto).
`pintar(tipo)` decide qué se anima: `"entrar"` (pantalla nueva), `"adelante"` y `"atras"` (otra pregunta), `"pestana"` y `"plegar"`.
Sin tipo es un refresco de la misma pantalla y no se mueve nada. Con "reducir movimiento" activado en el sistema no se anima nada,
y si GSAP no carga la app funciona igual.
