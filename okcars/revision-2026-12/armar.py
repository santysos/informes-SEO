"""Arma el contenido nuevo de cada post -> nuevo.json. No escribe en el sitio."""
import json,re,html,os,math,unicodedata,sys
from collections import Counter,defaultdict
import textos as X
AQ=os.path.dirname(os.path.abspath(__file__));SC='/private/tmp/claude-501/s/530322692457/scratchpad/ok/'
A=[p for p in json.load(open(SC+'posts.json')) if p['status']=='publish'];TB=json.load(open(AQ+'/tablas.json'));err=[]
cel=lambda c:re.sub('<[^>]+>','',c)
def filas(t):return [re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S) for r in re.findall(r'<tr.*?</tr>',t,re.S)]
def mala(t):return any(len(r)>3 and sum(len(cel(c))<=1 for c in r)/len(r)>.7 for r in t)
def cuerpo(T):
    n=len(T[0]);assert all(len(r)==n for r in T),T
    return '<thead><tr>'+''.join(f'<th>{c}</th>' for c in T[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in T[1:])+'</tbody>'
def bloque(T):return '<!-- wp:table -->\n<figure class="wp-block-table"><table class="has-fixed-layout">'+cuerpo(T)+'</table></figure>\n<!-- /wp:table -->'
def arreglar(p,s):
    k=-1;i=p['id'];src=TB.get(p['slug'],[]);notas=[]
    def f(m):
        nonlocal k;k+=1;v=filas(m[0]);ab=re.match(r'<table[^>]*>',m[0])[0]
        if i in X.T and k in X.T[i]['tabla']:T=X.T[i]['tabla'][k]
        elif mala(v) or len(v)<=2:
            if k>=len(src) or isinstance(src[k][1][0],list):err.append((i,'sin fuente'));return m[0]
            o=[list(r) for r in src[k]]
            if mala(v):T=o
            else:T=v+[r for r in o[2:]]               # respeta cabecera y fila editadas a mano
            q=X.FUERA+X.FUERA_EN.get(i,());T=[T[0]]+[r for r in T[1:] if not cel(r[0]).startswith(q)]
            for r in T:
                for a,b in(('Kia Seltos','2021'),('Ford Territory','2022')):
                    if cel(r[0]).startswith(a) and len(r)>1 and r[1]=='—':r[1]=b
            if i==1616:T.insert(2,['Impuesto del 1 % del SRI','Sí, lo paga quien compra','No aplica'])
            if len(T)<2:err.append((i,'tabla vacia'))
        else:return m[0]
        notas.append('tabla');return ab+cuerpo(T)+'</table>'
    return re.sub(r'<table.*?</table>',f,s,flags=re.S),notas
def base(p):
    s=p['content']['raw'];i=p['id'];s,n=arreglar(p,s)
    for a,b in X.T.get(i,{}).get('r',[])+X.V.get(i,[]):
        if a==b:continue
        if a not in s:err.append((i,'NO ESTA',a[:90]))
        s=s.replace(a,b);n.append('texto')
    s=s.replace('@@EJ@@',bloque(X.EJ)).replace('@@EJM@@',bloque(X.EJM))
    if i in X.AVISO:s=X.aviso(X.AVISO[i])+s
    for a,b in {**X.ROTOS,**X.MOVIDOS}.items():
        u=f'https://okcars.ec/{a}/';
        if u in s:s=s.replace(u,f'https://okcars.ec/{b}/');n.append('enlace')
    return s,n
N={};NO={}
for p in A:N[p['id']],NO[p['id']]=base(p)
# ---- relacionados
n_=lambda t:unicodedata.normalize('NFD',html.unescape(re.sub('<[^>]+>',' ',t)).lower()).encode('ascii','ignore').decode()
STOP=set('que con los las del para por una uno como mas sus este esta son ecuador auto autos vehiculo vehiculos carro carros okcars comercial hidrobo 2025 2026 precio guia mejor entre cual cuando donde sobre tiene puede ser hay desde sin muy tambien modelo modelos whatsapp https www com wp text href ibarra usado usados usada usadas seminuevo seminuevos'.split())
MARCA='duster koleos sail captiva dmax kicks trail sportage seltos rio escape territory hilux rav4 prius tucson accent creta mazda bt50 cx5 vitara tiggo hunter maxus byd deepal subaru changan'.split()
tok=lambda t:[w for w in re.findall(r'[a-z0-9]{3,}',n_(t)) if w not in STOP]
TF={};DF=Counter();B={}
for a in A:
    c=Counter(tok(re.sub(r'<script.*?</script>','',N[a['id']],flags=re.S)))
    for w in tok(a['title']['raw']+' '+a['slug'].replace('-',' ')):c[w]+=12
    TF[a['id']]=c;DF.update(set(c));B[a['id']]={m for m in MARCA if m in a['slug']}
V={}
for i,c in TF.items():
    v={w:(1+math.log(k))*math.log(len(A)/DF[w]) for w,k in c.items() if DF[w]<len(A)*.5};z=math.sqrt(sum(x*x for x in v.values()));V[i]={w:x/z for w,x in v.items()}
I=[a['id'] for a in A];S={}
for a in I:
    for b in I:
        if a!=b:
            s=sum(x*V[b].get(w,0) for w,x in V[a].items())
            if B[a]&B[b]:s+=.12
            S[a,b]=s
U={a['link']:a['id'] for a in A}
ya={i:{U[l] for l in re.findall(r'href="([^"#?]+)',N[i]) if l in U and U[l]!=i} for i in I}
D={i:[] for i in I};inn=Counter(x for i in I for x in ya[i]);MIN,MAX=3,12
for v in range(4):
    for a in sorted(I,key=lambda i:-max(S[i,b] for b in I if b!=i)):
        c=[b for b in I if b!=a and b not in D[a] and b not in ya[a] and (inn[b]<MAX or S[a,b]>.5)]
        b=max(c,key=lambda b:S[a,b]+(.08 if inn[b]<MIN else 0));D[a].append(b);inn[b]+=1
for b in I:
    while inn[b]<MIN:
        ok=0
        for a in sorted((a for a in I if a!=b and b not in D[a] and b not in ya[a]),key=lambda a:-S[a,b]):
            x=[y for y in D[a] if inn[y]>MIN]
            if x:y=min(x,key=lambda y:S[a,y]);D[a].remove(y);inn[y]-=1;D[a].append(b);inn[b]+=1;ok=1;break
        if not ok:break
TI={a['id']:html.unescape(a['title']['raw']) for a in A};LK={a['id']:a['link'] for a in A}
def rel(ids):return '\n\n<!-- wp:heading -->\n<h2 class="wp-block-heading">Le puede interesar</h2>\n<!-- /wp:heading -->\n\n<!-- wp:list {"className":"cw-relacionados"} -->\n<ul class="wp-block-list cw-relacionados">'+'\n\n'.join(f'<!-- wp:list-item -->\n<li><a href="{LK[b]}">{html.escape(TI[b],quote=False)}</a></li>\n<!-- /wp:list-item -->' for b in ids)+'</ul>\n<!-- /wp:list -->'
if __name__=='__main__':
    for i in I:N[i]=N[i].rstrip()+rel(D[i]);NO[i].append('relacionados')
    json.dump({str(i):N[i] for i in I},open(AQ+'/nuevo.json','w'),ensure_ascii=False)
    print('ERR',err);print(Counter(x for v in NO.values() for x in set(v)));print('entrantes',sorted(Counter(inn[i] for i in I).items()))
    SL={a['id']:a['slug'] for a in A}
    for a in I:print(SL[a][:46],'=>',' | '.join(f"{SL[b][:40]} {S[a,b]:.2f}" for b in D[a]))
