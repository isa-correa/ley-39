"""Clases prácticas 1 a 5 del aula (Bloque III, Ley 39/2015): a qué clase pertenece cada ejercicio, en qué orden y con qué título.
Clave: id del caso (caso-NN, o test-NN si es un cuestionario sin enunciado). Valor: (clase, orden, título)."""
L = "Ley 39/2015"
NOMBRES = {
    "1": "Fuentes del Derecho y Ley 39/2015 (arts. 1 a 33)",
    "2": "Fuentes del Derecho y Ley 39/2015 (arts. 1 a 65)",
    "3": "Ley 39/2015 (arts. 1 a 87)",
    "4": "Ley 39/2015 (arts. 1 a 111)",
    "5": "Ley 39/2015 (arts. 1 a 133)",
}
MAPA = {
    # Clase 1
    "caso-01": (1, 1, "Ejercicio 1 · Relación electrónica con las Administraciones: quién está obligado (%s, art. 14)" % L),
    "caso-02": (1, 2, "Ejercicio 2 · La lengua de los procedimientos (%s, art. 15)" % L),
    "caso-03": (1, 3, "Ejercicio 3 · Suspensión de plazos (%s, arts. 22, 39, 77, 80, 83, 86 y 87)" % L),
    "caso-04": (1, 4, "Ejercicio 4 · Silencio administrativo (%s, arts. 24, 25 y 91)" % L),
    "test-05": (1, 5, "Ejercicio 5 · Cómputo de plazos (%s, art. 30)" % L),
    "test-06": (1, 6, "Examen 1 · Cuestionario teórico: fuentes del Derecho y Ley 39/2015 (arts. 1 a 33)"),
    "caso-07": (1, 7, "Supuesto 1 · Representación, registro, plazos y silencio (%s, arts. 3 a 5, 14, 15, 21, 22, 24 y 30)" % L),
    # Clase 2
    "test-08": (2, 1, "Ejercicio 6 · Cómputo de plazos (%s, art. 30)" % L),
    "caso-09": (2, 2, "Ejercicio 7 · Motivación de los actos (%s, art. 35)" % L),
    "caso-10": (2, 3, "Ejercicio 8 · Notificaciones administrativas (%s, arts. 40 a 43)" % L),
    "caso-11": (2, 4, "Ejercicio 9 · Nulidad y anulabilidad (%s, arts. 37, 47 y 48)" % L),
    "caso-12": (2, 5, "Ejercicio 10 · Derechos de los ciudadanos y de los interesados (%s, arts. 13, 53 y 76)" % L),
    "test-13": (2, 6, "Examen 2 · Cuestionario teórico: fuentes del Derecho y Ley 39/2015 (arts. 1 a 65)"),
    "caso-14": (2, 7, "Supuesto 2 · Iniciación, motivación, medidas provisionales y silencio (%s, arts. 14, 21, 25, 30, 33, 35, 41, 43, 53, 56, 57, 62, 63, 65 y 91)" % L),
    # Clase 3
    "test-15": (3, 1, "Ejercicio 11 · Plazos de la instrucción y la terminación (%s, arts. 77 a 87)" % L),
    "caso-16": (3, 2, "Ejercicio 12 · Régimen de subsanación (%s, arts. 21, 30, 68 y 73)" % L),
    "caso-17": (3, 3, "Ejercicio 13 · Reducción de sanciones (%s, art. 85)" % L),
    "caso-18": (3, 4, "Ejercicio 14 · Actuaciones complementarias (%s, arts. 21, 22, 25, 30, 76 y 87)" % L),
    "test-19": (3, 5, "Examen 3 · Cuestionario teórico: Ley 39/2015 (arts. 1 a 87)"),
    "caso-20": (3, 6, "Supuesto 3 · Registro, subsanación, plazos y silencio (%s, arts. 14, 21, 22, 24, 30, 47, 48, 52, 57, 68, 70, 73, 77, 82 y 83)" % L),
    # Clase 4
    "test-21": (4, 1, "Ejercicio 15 · Plazos administrativos (%s, arts. 88 a 96)" % L),
    "caso-22": (4, 2, "Ejercicio 16 · Caducidad (%s, arts. 21, 24, 30, 68, 73 y 95)" % L),
    "caso-23": (4, 3, "Ejercicio 17 · Desistimiento y renuncia (%s, arts. 24, 67, 84, 91, 92 y 94)" % L),
    "caso-24": (4, 4, "Ejercicio 18 · Tramitación simplificada (%s, arts. 21, 30, 66, 68 y 96)" % L),
    "test-25": (4, 5, "Ejercicio 19 · Revisión de oficio (1) (%s, arts. 106 a 109)" % L),
    "test-26": (4, 6, "Ejercicio 20 · Revisión de oficio (2) (%s, arts. 106 a 109)" % L),
    "test-27": (4, 7, "Ejercicio 21 · Revisión de oficio (3) (%s, arts. 106 a 109)" % L),
    "caso-28": (4, 8, "Ejercicio 22 · Revisión de oficio (4) (%s, arts. 47, 48, 106 y 107)" % L),
    "caso-29": (4, 9, "Minisupuesto 1 · Registro, plazos y silencio (%s, arts. 14, 16, 21 a 24 y 30)" % L),
    "caso-30": (4, 10, "Minisupuesto 2 · Subsanación, plazos y declaración de lesividad (%s, arts. 66 a 68 y 107 a 109)" % L),
    # Clase 5
    "test-31": (5, 1, "Ejercicio 23 · Los plazos y sus circunstancias (%s, arts. 81 a 96)" % L),
    "caso-32": (5, 2, "Ejercicio 24 · Fin de la vía administrativa (1) (%s, arts. 90 y 114)" % L),
    "caso-33": (5, 3, "Ejercicio 25 · Fin de la vía administrativa (2) (%s, arts. 90 y 114)" % L),
    "caso-34": (5, 4, "Ejercicio 26 · Recursos administrativos (1) (%s, arts. 23, 90, 95, 96, 114, 121, 122 y 124)" % L),
    "test-35": (5, 5, "Ejercicio 27 · Recursos administrativos (2) (%s, arts. 112 a 125)" % L),
    "test-36": (5, 6, "Ejercicio 28 · Los plazos y su cómputo (%s, arts. 30, 41 a 43 y 121 a 124)" % L),
    "test-37": (5, 7, "Examen 4 · Cuestionario teórico: recursos administrativos (%s, arts. 112 a 126)" % L),
    "caso-38": (5, 8, "Supuesto 4 · Del escrito inicial a los recursos (%s, arts. 7, 14, 21, 22, 24, 30, 43, 53, 57, 66, 68, 83, 88, 94, 100, 103, 114, 115, 123 y 124)" % L),
}
