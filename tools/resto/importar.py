#!/usr/bin/env python3
"""Añade a tools/preguntas.json las preguntas de Resto normativa (Tema 6 autoevaluación, Tema 7 y Clase 12) sacadas del aula.
Los JSON de tools/resto/aula/ traen enunciado, opciones y la correcta que da el aula. Las explicaciones van aparte en
tools/respuestas/lote-NN.json. Es idempotente: no repite ids.
Uso (desde la raíz): python3 tools/resto/importar.py"""
import json, glob, os
ORIG = {"of": ("oficiales", 24), "au": ("autoevaluacion", 40), "vo": ("votaciones", 24)}
ORDEN = ["of-t7-%d" % i for i in range(1, 7)] + ["au-t6-%d" % i for i in range(1, 6)] + ["au-t7-%d" % i for i in range(1, 12)] + ["vo-12", "vo-rep12"]
def ids(nombre, i, n):
    return "%s-%02d-%03d" % (nombre[:2], i, n)
D = json.load(open("tools/preguntas.json", encoding="utf8"))
tiene = {p["id"] for p in D["preguntas"]}
sig = {k: v[1] for k, v in ORIG.items()}
mapa = {}
for nombre in ORDEN:
    k = nombre[:2]
    mapa[nombre] = sig[k]; sig[k] += 1
nuevos = 0
for nombre in ORDEN:
    t = json.load(open("tools/resto/aula/%s.json" % nombre, encoding="utf8"))
    for q in t["preguntas"]:
        pid = ids(nombre, mapa[nombre], q["n"])
        if pid in tiene:
            continue
        D["preguntas"].append({"id": pid, "origen": ORIG[nombre[:2]][0], "test": t["test"], "n": q["n"],
                               "enunciado": q["enunciado"], "opciones": q["opciones"]})
        nuevos += 1
json.dump(D, open("tools/preguntas.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(nuevos, "preguntas nuevas")
json.dump({n: mapa[n] for n in ORDEN}, open("tools/resto/indices.json", "w"), indent=1)
