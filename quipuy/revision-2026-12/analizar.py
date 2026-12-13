import json
from collections import Counter,defaultdict
a=json.load(open('a.json'));p=json.load(open('p.json'))['d90'];qp=json.load(open('qp.json'));Q=json.load(open('q.json'))
B='https://quipuy.com';k=lambda u:u.rstrip('/');a={k(u):x for u,x in a.items()};p={k(u):v for u,v in p.items()}
print('estados',Counter(x['st'] for x in a.values()),'h1',Counter(len(x.get('h1',[])) for x in a.values()))
print('sin desc',[u for u,x in a.items() if x['st']==200 and not x['desc']],'noindex',[u for u,x in a.items() if x.get('noindex')],'canon',[(u,x['canon']) for u,x in a.items() if x['st']==200 and k(x['canon'])!=u][:8])
print('titulos rep',[t for t,n in Counter(x.get('title') for x in a.values()).items() if n>1],'largos',sum(len(x.get('title','')) >65 for x in a.values()),'t mediana',sorted(x['t'] for x in a.values())[len(a)//2])
inn=defaultdict(set)
for u,x in a.items():
    for l in x.get('links',[]):
        if l!=u:inn[k(l)].add(u)
big={l for l in inn if len(inn[l])>100};print('enlazados por todos',[(l[18:],len(inn[l])) for l in big])
P=[u for u in a if '/blog/' in u];c=Counter(min(len(inn[u]),6) for u in P);print('posts',len(P),'recibidos',sorted(c.items()))
print('links rotos',[(l,len(v)) for l,v in inn.items() if l not in a and l!=B][:40])
I={}
for s in open('i.txt'):
    if 'blog/' in s:I[B+s.split()[0]]=' '.join(s.split()[1:])
print('sin indexar: enlaces recibidos',sorted((len(inn[u]),u[23:],x[:12],a[u].get('w')) for u,x in I.items() if u in a))
print('cero clics 90d',sum(p.get(u,[0])[0]==0 for u in P),'sin impresiones',sum(u not in p for u in P))
v={u:{r['keys'][0]:r['impressions'] for r in qp if k(r['keys'][1])==u} for u in P};S=[]
for i,x in enumerate(P):
    for y in P[i+1:]:
        s=sum(min(v[x][q],v[y][q]) for q in v[x] if q in v[y]);m=min(sum(v[x].values()),sum(v[y].values()))
        if m>80 and s/m>.2:S.append((round(s/m,2),x[23:],p.get(x),y[23:],p.get(y)))
print('COMPITEN');[print(z) for z in sorted(S,reverse=True)[:30]]
print('INICIO',{f:a[B].get(f) for f in('title','h1','desc')});print('home q',sorted([(r['clicks'],r['impressions'],r['keys'][0]) for r in qp if k(r['keys'][1])==B],reverse=True)[:12])
for u in ('/precios','/precios-facturacion','/firma-electronica','/registro'):print(u,p.get(B+u),a[B+u]['title'],a[B+u]['h1'])
print('comerciales',[(r['keys'][0],r['clicks'],r['impressions'],round(r['position'],1)) for r in sorted(Q,key=lambda r:-r['impressions']) if any(w in r['keys'][0] for w in('software','sistema','programa','app ','precio','facturador elec','facturacion electronica ecuador'))][:25])
