import json
def load(p):
    d=json.load(open(p)); return {n['id']:n for n in d['nodes']}
a,b,c=load('g_h8.json'),load('g_h11.json'),load('g_now.json')
for nid in c:
    if any(h in nid for h in ['h8','h9','h11','h12']) and nid.startswith('hipotesis'):
        for attr in ['prediccion','criterio_refutacion','estado']:
            vals=[x.get(nid,{}).get(attr) for x in (a,b,c)]
            print(nid,attr,'same(h11tag,now)=',vals[1]==vals[2],'same(h8tag,now)=',vals[0]==vals[2])
        print('---')
for nid in c:
    if nid.startswith('hipotesis') and any(h in nid for h in ['h8','h9','h11','h12']):
        print(nid); print(' PRED:',c[nid].get('prediccion')); print(' CRIT:',c[nid].get('criterio_refutacion')); print(' EST:',c[nid].get('estado'))
