"""Uso: python3 tools/build_cl.py <clase>   (desde scratchpad; escribe en wt/)
Mete en preguntas.json los casos, preguntas y la clase, y escribe tools/respuestas/lote-NN.json."""
import json, re, sys
sys.path.insert(0, 'tools')
clase = int(sys.argv[1])
WT = 'wt/'
import importlib
mod = importlib.import_module('meta_cl%02d' % clase)
E2 = mod.E2
p = json.load(open(WT + 'tools/preguntas.json'))
resp, nuevas, casos = {}, [], {}
for m in mod.META:   # dict: name, id, titulo, orden, caso(bool)
    d = json.load(open('aula/pr-%s.json' % m['name']))
    texto = re.sub(r'\n{2,}', '\n', d['caso']).strip() if m['caso'] else ''
    c = {"id": m['id'], "titulo": m['titulo'], "texto": texto, "clase": clase, "orden": m['orden']}
    if not m['caso']:
        c["corto"] = True; c["test"] = m['titulo']
    casos[m['id']] = c
    for q in d['qs']:
        i = '%s-%03d' % (m['id'], q['n'])
        r = E2[i]
        cs = q['c'] if isinstance(q['c'], list) else [q['c']]
        assert len(r['j']) == len(q['opts']) >= 2, i
        for k, j in enumerate(r['j']):
            assert len(j) >= 25 and '—' not in j and '–' not in j, (i, j)
            assert (j.startswith('Es esta') or j.startswith('Esta es la')) == (k in cs), (i, k, j[:50], q['c'])
        o = {"bloque": r['bloque'], "precepto": r['precepto'], "correcta": cs[0], "justificaciones": r['j']}
        if len(cs) > 1:
            assert m['caso'], i
            o["correctas"] = cs
        if r['ojo']:
            assert '—' not in r['ojo'] and '–' not in r['ojo'], i
            o['ojo'] = r['ojo']
        resp[i] = o
        x = {"id": i, "origen": "practicas", "test": m['titulo'], "n": q['n'], "enunciado": q['enun'], "opciones": q['opts']}
        if m['caso']:
            x["caso"] = m['id']
        nuevas.append(x)
extra = set(E2) - set(resp)
assert not extra, sorted(extra)[:5]
ids = {q['id'] for q in p['preguntas']}
assert not any(x['id'] in ids for x in nuevas), 'ids repetidos'
last = max(i for i, q in enumerate(p['preguntas']) if q['origen'] == 'practicas')
p['preguntas'][last + 1:last + 1] = nuevas
p['casos'].update(casos)
p.setdefault('clases', {})[str(clase)] = {"nombre": mod.NOMBRE}
json.dump(p, open(WT + 'tools/preguntas.json', 'w'), ensure_ascii=False, indent=1)
json.dump(resp, open(WT + 'tools/respuestas/lote-%d.json' % mod.LOTE, 'w'), ensure_ascii=False, indent=1)
print(len(resp), 'respuestas;', len(casos), 'casos;', len(nuevas), 'preguntas')
