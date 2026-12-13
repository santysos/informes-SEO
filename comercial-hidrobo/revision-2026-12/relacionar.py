"""Propone 4 enlaces por tema para cada post -> relacionados.json. Parecido = titulo/slug/texto + busquedas en comun."""
import json,re,html,math,unicodedata,sys,os
from collections import Counter,defaultdict
AQ=os.path.dirname(os.path.abspath(__file__));A=json.load(open(AQ+'/antes/posts.json'));SC='/private/tmp/claude-501/s/530322692457/scratchpad/ch/'
from textos import UNIR
A=[a for a in A if a['id'] not in UNIR]
PJ=json.load(open(SC+'p.json'))['d90'];QP=json.load(open(SC+'qp.json'))
n=lambda t:unicodedata.normalize('NFD',html.unescape(re.sub('<[^>]+>',' ',t)).lower()).encode('ascii','ignore').decode()
STOP=set('que con los las del para por una uno como mas sus este esta son ecuador auto autos vehiculo vehiculos carro carros comercial hidrobo 2025 2026 precio guia mejor entre cual cuando donde sobre tiene puede ser hay desde sin muy tambien modelos modelo nuevo nuevos whatsapp https www com wp text href ibarra'.split())
MARCA='renault duster logan kardian arkana stepway kwid nissan kicks frontier versa qashqai mazda toyota hilux raize corolla rav4 dongfeng rich huge z9 t5l changan deepal hunter cs15 cs35 nevo alsvin chery tiggo arrizo omoda jaecoo jeep avenger compass ram dodge fiat pulse strada baic foton tunland'.split()
def tok(t):return [w for w in re.findall(r'[a-z0-9]{3,}',n(t)) if w not in STOP]
TF={};DF=Counter();B={}
for a in A:
    s=a['content']['raw'];s=re.split(r'<!-- cta-ch-v1|<!-- cw-form-cita|Contenido relacionado',s)[0]
    c=Counter(tok(s));
    for w in tok(a['title']['raw']+' '+a['slug'].replace('-',' ')):c[w]+=12
    TF[a['id']]=c;DF.update(set(c));B[a['id']]={m for m in MARCA if m in tok(a['title']['raw']+' '+a['slug'].replace('-',' '))}
V={}
for i,c in TF.items():
    v={w:(1+math.log(k))*math.log(len(A)/DF[w]) for w,k in c.items() if DF[w]<len(A)*.5};z=math.sqrt(sum(x*x for x in v.values()));V[i]={w:x/z for w,x in v.items()}
U={a['link']:a['id'] for a in A};q=defaultdict(dict)
for r in QP:
    if r['keys'][1] in U:q[U[r['keys'][1]]][r['keys'][0]]=math.log1p(r['impressions'])
def qs(a,b):
    x,y=q[a],q[b]
    if not x or not y:return 0
    return sum(x[k]*y[k] for k in x if k in y)/math.sqrt(sum(v*v for v in x.values())*sum(v*v for v in y.values()))
I=[a['id'] for a in A];S={}
for a in I:
    for b in I:
        if a!=b:
            s=sum(x*V[b].get(w,0) for w,x in V[a].items())+.35*qs(a,b)
            if B[a]&B[b]:s+=.12
            elif B[a] and B[b]:s-=.12
            S[a,b]=s
ya={a['id']:{U[l] for l in re.findall(r'href="([^"#?]+)',a['content']['raw']) if l in U and U[l]!=a['id']} for a in A}
FIJOS={9405,9472} # pilares en medicion: reciben enlaces, no se tocan
D={i:[] for i in I};inn=Counter(x for i in I for x in ya[i])
MIN,MAX=3,9
for v in range(4):
    for a in sorted(I,key=lambda i:-max(S[i,b] for b in I if b!=i)):
        if a in FIJOS:continue
        c=[b for b in I if b!=a and b not in D[a] and b not in ya[a] and inn[b]<MAX]
        b=max(c,key=lambda b:S[a,b]+(.10 if inn[b]<MIN else 0));D[a].append(b);inn[b]+=1
# quien quede con menos de MIN reemplaza el enlace mas debil de su vecino mas parecido
for b in I:
    while inn[b]<MIN:
        for a in sorted((a for a in I if a!=b and a not in FIJOS and b not in D[a] and b not in ya[a]),key=lambda a:-S[a,b]):
            x=[y for y in D[a] if inn[y]>MIN]
            if x:
                y=min(x,key=lambda y:S[a,y]);D[a].remove(y);inn[y]-=1;D[a].append(b);inn[b]+=1;break
T={a['id']:(a['slug'],html.unescape(a['title']['raw'])) for a in A}
json.dump(D,open(AQ+'/relacionados.json','w'))
print(sorted(Counter(inn[i] for i in I).items()),'debil',sum(S[a,b]<.12 for a in D for b in D[a]))
for a in sorted(D,key=lambda i:T[i][0]):print(a,T[a][0][:48],'=>',' | '.join(f"{T[b][0][:44]} {S[a,b]:.2f}" for b in D[a]))
