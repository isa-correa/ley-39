"""Reparte el bloque 'social' (Tema 7) en un bloque por ley, según el test o el precepto.
Idempotente: solo toca respuestas cuyo bloque aún es 'social'."""
import json, glob, re
D = {p["id"]: p for p in json.load(open("tools/preguntas.json"))["preguntas"]}
REG = [("igualdad-lo3-2007", r"3/2007"), ("igualdad-lo1-2004", r"1/2004"), ("igualdad-ley39-2006", r"39/2006"),
       ("igualdad-rdl1-2013", r"1/2013|1/2003"), ("igualdad-ley15-2022", r"15/2022"),
       ("igualdad-ley4-2023", r"4/2023|1026/2024"), ("igualdad-ley3-2024", r"3/2024")]
GENERALES = {"c11-i1-001": "igualdad-lo3-2007", "c11-i3-001": "igualdad-lo3-2007"}  # CE 9.2 y Agenda 2030
def ley(k, v):
    if k in GENERALES: return GENERALES[k]
    p = D.get(k, {}); t = p.get("test", "")
    if p.get("origen") in ("oficiales", "autoevaluacion"):
        h = [b for b, r in REG if re.search(r, t)]
        if h: return "igualdad-ley4-2023" if "igualdad-ley4-2023" in h else h[0]
    h = [b for b, r in REG if re.search(r, v["precepto"])]
    return h[0] if len(h) == 1 else None
n = 0
for f in sorted(glob.glob("tools/respuestas/lote-*.json")):
    d = json.load(open(f)); cambio = False
    for k, v in d.items():
        if v.get("bloque") == "social":
            b = ley(k, v)
            assert b, (k, v["precepto"])
            v["bloque"] = b; cambio = True; n += 1
    if cambio: open(f, "w").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
print(n, "respuestas repartidas")
