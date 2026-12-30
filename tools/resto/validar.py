#!/usr/bin/env python3
"""Comprueba los lotes de Resto normativa: ids, nº de justificaciones, correcta igual a la del aula y sin rayas.
Uso: python3 tools/resto/validar.py [66 67 ...]  (sin números, todos los lotes del 66 en adelante)"""
import json, glob, re, sys
idx = json.load(open("tools/resto/indices.json"))
pref = {"of": "of", "au": "au", "vo": "vo"}
aula = {}
for nombre, i in idx.items():
    t = json.load(open("tools/resto/aula/%s.json" % nombre, encoding="utf8"))
    for q in t["preguntas"]:
        aula["%s-%02d-%03d" % (nombre[:2], i, q["n"])] = q
lotes = sys.argv[1:] or [re.search(r"lote-(\d+)", f).group(1) for f in sorted(glob.glob("tools/respuestas/lote-*.json")) if int(re.search(r"lote-(\d+)", f).group(1)) >= 66]
mal, hechas = [], set()
for n in lotes:
    R = json.load(open("tools/respuestas/lote-%s.json" % n, encoding="utf8"))
    for k, r in R.items():
        hechas.add(k)
        q = aula.get(k)
        if not q: mal.append("%s: id desconocido" % k); continue
        if len(r["justificaciones"]) != len(q["opciones"]): mal.append("%s: %d justificaciones para %d opciones" % (k, len(r["justificaciones"]), len(q["opciones"])))
        if r["correcta"] != q["correcta"]: mal.append("%s: correcta %s, el aula dice %s" % (k, r["correcta"], q["correcta"]))
        if re.search("[—–]", json.dumps(r, ensure_ascii=False)): mal.append("%s: raya" % k)
        if not r.get("precepto") or not r.get("bloque"): mal.append("%s: falta precepto o bloque" % k)
print("\n".join(mal) or "OK", "·", len(hechas), "preguntas con respuesta")
