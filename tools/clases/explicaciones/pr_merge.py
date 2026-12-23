import json,re,sys,os
SRC='/private/tmp/claude-502/s/936550849955/scratchpad/aula/'
OUT='/private/tmp/claude-502/s/537257429568/scratchpad/aula/'
def merge(name):
    q=json.load(open(SRC+'prQ-%s.json'%name)); r=json.load(open(SRC+'prR-%s.json'%name))
    qs=r['qs']; hs=[re.sub(r'^\d+\.\s*','',x['h2'].strip()) for x in qs]
    # texto del caso: prefijo común de todos los enunciados, cortado en párrafo
    pref=os.path.commonprefix(hs) if len(hs)>1 else ''
    pref=pref[:pref.rfind('\n')] if '\n' in pref else ''
    out=[]
    for x in qs:
        k=str(x['n']); opts=q[k]['opts']
        h=re.sub(r'^\d+\.\s*','',x['h2'].strip())
        enun=h[len(pref):].strip() if pref else h
        rz=(x.get('reason') or '').replace('\xa0',' ')
        m=re.search(r'Respuesta correcta:?\s*([a-d])\)\s*(.*)',rz,re.S)
        c=-1
        if x.get('ans') and len(x['ans'])==len(opts):
            opts=opts; c=[a['c'] for a in x['ans']].index(True) if any(a['c'] for a in x['ans']) else -1
        if c<0 and m:
            t=re.sub(r'\s+',' ',m.group(2)).strip().rstrip('.')
            for i,o in enumerate(opts):
                if re.sub(r'\s+',' ',o).strip().rstrip('.')==t: c=i
            if c<0: c='abcd'.index(m.group(1))
        out.append({'n':x['n'],'enun':enun,'opts':opts,'c':c,'razon':'' if m else rz.strip()})
    json.dump({'name':name,'title':r.get('title',''),'caso':pref.strip(),'qs':out},open(OUT+'pr-%s.json'%name,'w'),ensure_ascii=False,indent=1)
    bad=[o['n'] for o in out if o['c']<0 or len(o['opts'])<2]
    print(name,len(out),'caso',len(pref),'mal:',bad)
if __name__=='__main__':
    for n in sys.argv[1:]: merge(n)
