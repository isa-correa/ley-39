"""Genera la pestaña Apuntes: convierte los PDF de tools/apuntes/ en imágenes (img/esquemas/) y escribe data/esquemas.js.

Cada esquema de ESQUEMAS tiene el PDF, el título, los artículos que cubre y el bloque del temario donde va.
ESQ_PREG engancha cada pregunta con sus esquemas (botón «Consultar apuntes» en la justificación).
Requiere PyMuPDF (pip install pymupdf). Uso: python3 tools/esquemas.py
"""
import glob, json, os, re, sys, fitz

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "tools"))
from marcas import citas, BLOQUES_L39
MAX_POR_PREGUNTA = 8  # tope: primero los apuntes que tratan el artículo, después los que solo lo citan
ZOOM = 2.2


# Hojas del volumen cuyos artículos de cabecera no se sacan solos del texto (o que citan otros de pasada):
# id de hoja -> artículos que de verdad trata.
A1_MANUAL = {
    "v4-5": "47-52", "v6-2": "54-55,58-62", "v6-4": "56", "v6-5": "56", "v7-4": "68,73", "v8-4": "25,95", "v8-5": "25,95",
    "v9-9": "63-64,67,85,89-92", "v10-2": "96", "v10-3": "96", "va-4": "65,67,91", "va-5": "122,124-126",
    "v1-10": "18-20", "v1-11": "", "v11-1": "106-111", "v12-4": "127-133", "v5-3": "41-44", "v11-6": "112-114,121,123", "v11-12": "114,121,123",
    # hojas de práctica («Práctica y trampas», «Checklist...»): van las últimas de la lista
    "v1-12": "2,7-8,15,18-20,71", "v4-8": "47-52,106-109", "v7-10": "76-77,82-83,87", "v9-15": "65,67,81-82,91-92",
    "v10-6": "68,96", "v11-9": "112-126", "v11-13": "112,114,121-123", "v12-5": "127-129,133", "va-12": "21,30,40-43,66,68",
}
# Plazos del anexo: salen en las preguntas que piden una duración y citan alguno de sus artículos.
ANEXO_PLAZOS = {
    "va-2": "5,21,56,68,73,77-78,80,82-83,88,90", "va-3": "21-22,24-25,40,42-43,81,91,94-96",
    "va-6": "5-6,21-22,24,27,30-31,40,42-43,56,65,67-68,73,77-78,80-83,88,90-91,94-96,106-107,117-118,121-122,125-126",
    "va-7": "5,21,24,40,43,56,65,67-68,73,77-78,80-83",
}
# Hojas de práctica: cuelgan de las preguntas, pero detrás de los esquemas.
SOLO_PRACTICA = re.compile(r"^(Pr[aá]ctica|Checklist)|Pr[aá]ctica y trampas$", re.I)

# id: (pdf, título, artículos que se muestran, bloque, grupo dentro del bloque, artículos extra para el buscador)
ESQ = {
    "art85": ("Art85_Terminacion_Sancionadores.pdf", "Art. 85 · Terminación en los sancionadores: reconocer, pagar y reducción", "85", "8", "Procedimiento sancionador", ""),
    "subsanacion": ("L39_11_subsanacion_y_tramites.pdf", "Art. 68 frente a art. 73: subsanar la solicitud o cumplimentar un trámite", "68,73", "6", "Subsanación y trámites", "21-22,30"),
    "plazos": ("L39_12_repaso_plazos.pdf", "Repaso de plazos: cómo se cuentan y cuánto dura cada uno", "29-33", "3", "Repaso de plazos",
               "5-6,21-24,40,42-43,56,65,67-68,73,77-78,80-83,87-88,90-91,94-96,106-107,117-118,121-126"),
}
# Bloques del temario (mismo orden que BLOQUES de construir.py; solo salen los que tienen apuntes).
BLOQUES = {"3": ("Términos y plazos (arts. 29 a 33)", "cómputo y duración de los plazos"),
           "6": ("Iniciación (arts. 53 a 69)", "solicitud, subsanación y trámites"),
           "8": ("Finalización y ejecución (arts. 84 a 105)", "cómo termina el procedimiento")}
# Preguntas que enseñan el botón «Consultar apuntes».
PREGUNTAS = {
    "art85": ["au-17-002", "au-17-009", "au-17-010", "of-08-012", "vo-04-029", "vo-10-018", "pr-19-037",
              "pr-17-001", "pr-17-002", "pr-17-003", "pr-17-004", "pr-17-005"],
}

# Los otros dos esquemas se enlazan solos, por el artículo que cita el precepto de cada pregunta de la Ley 39/2015.
RESP = {}
for f in glob.glob(os.path.join(RAIZ, "tools", "respuestas", "*.json")):
    RESP.update(json.load(open(f, encoding="utf8")))
TEXTO, O = {}, {}
def _recoge(o):
    if isinstance(o, dict):
        if "id" in o and "opciones" in o: TEXTO[o["id"]] = o["enunciado"]; O[o["id"]] = o["opciones"]
        else: [_recoge(v) for v in o.values()]
    elif isinstance(o, list): [_recoge(v) for v in o]
_recoge(json.load(open(os.path.join(RAIZ, "tools", "preguntas.json"), encoding="utf8")))
OTRA_NORMA = re.compile(r"Ley\s*(?!39/2015)\d+/\d{4}|\bLJCA\b|\bLRJSP\b|\bLO\b|\bRD\b|Real Decreto|\bCE\b|Constituci|C[óo]digo|\bCC\b|\bEBEP\b|\bTREBEP\b|\bLCSP\b")
def arts_l39(precepto, por_defecto):
    """Artículos de la Ley 39/2015 que cita un precepto, también en los mixtos: «Arts. 9.4 Ley 40/2015 y 114.2.b Ley 39/2015».
    Un trozo sin norma escrita toma la del siguiente que la lleva, o la del bloque."""
    res, norma_sig = set(), None
    for seg in reversed(re.split(r";|\s+y\s+(?=\d)|,\s*(?=\d)", precepto)):
        if re.search(r"Ley\s*39/2015|\bLPAC", seg): norma = "L39"
        elif OTRA_NORMA.search(seg): norma = "otra"
        else: norma = norma_sig or por_defecto
        norma_sig = norma if norma in ("L39", "otra") else norma_sig
        if norma != "L39": continue
        texto = re.split(r"\s(?:de la|del|de)\s|\bLey\b|\bLPAC", re.sub(r"^.*?\b[Aa]rts?\.?\s*", "", seg))[0]
        texto = re.sub(r"(\d+)(?:\.\w+\)?)+", r"\1", texto)
        for m in re.finditer(r"(\d+)(?:\s*(?:a|-|al)\s*(\d+))?", texto):
            x = int(m.group(1)); y = int(m.group(2)) if m.group(2) else x
            res.update(range(x, y + 1) if 0 <= y - x <= 60 else {x})
    return res

def articulos(prec):
    m = re.match(r"Arts?\.\s*(.*?) de la Ley 39", prec)
    return {int(n) for n in re.findall(r"\d+", re.sub(r"(\d+)\.\d+", r"\1", m.group(1)))} if m else set()
# Una duración en las opciones: "10 días", "tres meses", "un año"...
DURACION = re.compile(r"\b(\d+|un|una|dos|tres|cuatro|cinco|seis|diez|quince|veinte|treinta)\s+(d[ií]as|mes(es)?|años?|horas)\b", re.I)
PLAZOS = set(range(29, 34)) | {21, 22, 23, 24, 40, 42, 43, 56, 65, 67, 68, 73, 77, 78, 80, 81, 82, 83, 87, 88, 90, 91, 94, 95, 96, 106, 107, 117, 118, 121, 122, 124, 125, 126}
PREGUNTAS["subsanacion"] = sorted(k for k, v in RESP.items() if articulos(v.get("precepto", "")) & {68, 73})
PREGUNTAS["plazos"] = sorted(k for k, v in RESP.items() if k in TEXTO and articulos(v.get("precepto", "")) & PLAZOS
                             and (articulos(v.get("precepto", "")) & set(range(29, 34)) or DURACION.search(" ".join(O[k]))))

esquemas, apuntes = {}, {}
for eid, (pdf, titulo, arts, bloque, grupo, mas) in ESQ.items():
    doc = fitz.open(os.path.join(RAIZ, "tools", "apuntes", pdf))
    paginas = []
    for i, pg in enumerate(doc, 1):
        pix = pg.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), alpha=False)
        ruta = "img/esquemas/%s-%d.png" % (eid, i)
        pix.save(os.path.join(RAIZ, ruta))
        paginas.append({"src": ruta, "w": pix.width, "h": pix.height})
    esquemas[eid] = {"titulo": titulo, "a": arts, "paginas": paginas}
    if mas: esquemas[eid]["mas"] = mas
    grupos = apuntes.setdefault(bloque, {})
    grupos.setdefault(grupo, []).append(eid)

# Volumen «Ley 39/2015 por bloques» (tools/volumen.py): cada hoja es un apunte. Las de práctica y las del anexo
# se ven en Apuntes; las de práctica no cuelgan de ninguna pregunta.
volumen = json.load(open(os.path.join(RAIZ, "tools", "volumen.json"), encoding="utf8")) if os.path.exists(os.path.join(RAIZ, "tools", "volumen.json")) else []
def arts_de(spec):
    res = set()
    for t in filter(None, (x.strip() for x in spec.split(","))):
        if "-" in t:
            a, b = t.split("-"); res.update(range(int(a), int(b) + 1))
        else:
            res.add(int(t))
    return res
def secundarios(spec):
    """Los artículos que la hoja cita de pasada. Un rango largo («arts. 112 a 126: es la siguiente clase») no cuenta."""
    res = set()
    for t in filter(None, (x.strip() for x in spec.split(","))):
        if "-" in t:
            a, b = map(int, t.split("-"))
            if b - a <= 8: res.update(range(a, b + 1))
        else:
            res.add(int(t))
    return res
cubre, bloque_de, practica_pura = {}, {}, {}
for b in volumen:
    for p in b["paginas"]:
        bloque_de.setdefault(p["id"], b["id"])
        if p.get("existente"): continue
        esquemas[p["id"]] = {"titulo": p["titulo"], "paginas": [{"src": "img/esquemas/%s-1.webp" % p["id"], "w": p["w"], "h": p["h"]}]}
        if p["a"]: esquemas[p["id"]]["a"] = p["a"]
        # Artículos que cubre la hoja: primarios (cabecera: lo que de verdad trata, con correcciones a mano) y
        # secundarios (todo lo que cita). Las hojas de práctica ("Práctica y trampas", "Checklist...") siguen fuera;
        # el resto de las que son de test (árboles de decisión, comparativas) sí cuelgan de las preguntas.
        primarios = arts_de(A1_MANUAL[p["id"]] if p["id"] in A1_MANUAL else (p["a"] if b["id"] == "b0" else (p.get("a1") or p["a"])))
        practica_pura[p["id"]] = bool(SOLO_PRACTICA.search(p["titulo"]))
        cubre[p["id"]] = (primarios, set() if practica_pura[p["id"]] else secundarios(p["a"]) - primarios)

lista = [{"id": b, "nombre": BLOQUES[b][0], "desc": BLOQUES[b][1],
          "grupos": [{"nombre": g, "ids": ids} for g, ids in gs.items()]} for b, gs in sorted(apuntes.items(), key=lambda x: int(x[0]))]
for b in volumen:
    lista.append({"id": b["id"], "etq": "A" if b["id"] == "anexo" else "B" + b["id"][1:],
                  "nombre": b["nombre"] if b["id"] == "anexo" else "Bloque %s. %s" % (b["id"][1:], b["nombre"]),
                  "desc": b["arts"] + ". Volumen por bloques.", "grupos": [{"nombre": None, "ids": []}]})
    ids = []
    for p in b["paginas"]:
        if not ids or ids[-1] != p["id"]: ids.append(p["id"])
    lista[-1]["grupos"][0]["ids"] = ids
esq_preg = {}
for eid, qs in PREGUNTAS.items():
    for q in qs:
        esq_preg.setdefault(q, []).append(eid)

# Cada pregunta recibe, además de sus esquemas de siempre, los apuntes del volumen que cubren los artículos de su precepto:
# primero los que más artículos suyos cubren y, a igualdad, los más concretos. Las de Fuentes del Derecho solo ven el bloque 0.
orden = {e: n for n, e in enumerate(cubre)}
POR_NORMA = {"L39": None}
for q, r in RESP.items():
    b = r.get("bloque", "")
    prec = r.get("precepto") or ""
    if b == "fuentes":
        cit = {int(a) for n, a, ap in citas(prec, None)}
    else:
        # Cualquier pregunta que cite artículos de la Ley 39/2015 (también las de patrimonial o sancionador de otros bloques).
        cit = arts_l39(prec, "L39" if b in BLOQUES_L39 else None)
    adicionales = []
    cs50 = citas(prec, None) if b != "fuentes" else set()
    if any(n == "L50" and int(a) in range(25, 29) for n, a, ap in cs50): adicionales.append("v0-5")   # elaboración de normas
    if any(n == "L50" and int(a) == 26 for n, a, ap in cs50): adicionales.append("v12-3")   # consulta y audiencia: la misma idea que el art. 133 de la Ley 39
    if "Ley 29/1998" in prec and re.search(r"\b46\b", prec): adicionales.append("va-5")           # plazos del contencioso (contexto de recursos)
    if not cit and not adicionales: continue
    prim, sec = [], []
    for e, (p1, p2) in cubre.items():
        if (bloque_de[e] == "b0") != (b == "fuentes"): continue
        if cit & p1: prim.append((practica_pura[e] * 2 + (bloque_de[e] == "anexo"), -len(cit & p1), len(p1), orden[e], e))
        elif cit & p2: sec.append((practica_pura[e] * 2 + (bloque_de[e] == "anexo"), -len(cit & p2), len(p2), orden[e], e))
    plazos_extra = []
    if b != "fuentes" and q in O and DURACION.search(" ".join(O[q])):
        plazos_extra = [e for e, spec in ANEXO_PLAZOS.items() if cit & arts_de(spec)]
    lista_q = esq_preg.setdefault(q, [])
    lista_q.extend(adicionales)
    # los que tratan el artículo, de más a menos concretos; los que solo lo citan, solo si hay pocos de los otros
    for c in sorted(prim) + (sorted(sec) if len(prim) < 3 else []):
        if MAX_POR_PREGUNTA and len(lista_q) >= MAX_POR_PREGUNTA: break
        if c[4] not in lista_q: lista_q.append(c[4])
    for e in plazos_extra:
        if e not in lista_q and len(lista_q) < MAX_POR_PREGUNTA: lista_q.append(e)
esq_preg = {k: v for k, v in esq_preg.items() if v}

# Títulos repetidos («Práctica y trampas», «Las trampas del test»...): se les antepone el tema del bloque para distinguirlos en el visor.
nombre_de = {b["id"]: re.sub(r"^Bloque \d+\. ", "", l["nombre"]) for b in volumen for l in lista if l["id"] == b["id"]}
veces = {}
for b in volumen:
    for p in b["paginas"]:
        if not p.get("existente"): veces.setdefault(esquemas[p["id"]]["titulo"], []).append(p["id"])
for t, ids in veces.items():
    if len(ids) > 1:
        for i in ids: esquemas[i]["titulo"] = "%s: %s" % (nombre_de[bloque_de[i]], t)

dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
with open(os.path.join(RAIZ, "data", "esquemas.js"), "w", encoding="utf8") as f:
    f.write("window.ESQUEMAS=" + dump(esquemas) + ";\nwindow.APUNTES=" + dump(lista) + ";\nwindow.ESQ_PREG=" + dump(esq_preg) + ";\n")
print(len(esquemas), "esquemas ·", sum(len(e["paginas"]) for e in esquemas.values()), "páginas · data/esquemas.js")
