"""Revisa en vivo: bloque presente, un H1, enlaces nuevos en 200, direcciones viejas en un solo 301, ningún enlace a una dirección vieja."""
from enlazar import *
from unir import ver
from textos import UNIR
R,N=armar();H={int(k) for k in json.load(open(AQ+'/hecho.json'))};mal=[];dest=set()
print('faltan por publicar',[i for i,v in R.items() if v and i not in H])
for i in A:
    if i in UNIR:
        s,l=ver(A[i]['link']);l='https://www.comercialhidrobo.com'+l if s==301 and l.startswith('/') else l;t=ver(l)[0] if s==301 else 0
        if s!=301 or t!=200 or l.rstrip('/')!=A[UNIR[i]]['link'].rstrip('/'):mal.append((i,s,l,t))
    else:
        s,h=ver(A[i]['link'])
        c=h.split('<h1',1)[-1]
        f=[x for x in R.get(i,[]) if A[x]['link'] not in c];v=[o for o in UNIR if 'href="'+A[o]['link'] in h]
        if s!=200 or h.count('<h1')!=1 or f or v:mal.append((i,A[i]['slug'],s,'h1',h.count('<h1'),'faltan',f,'viejos',v))
    time.sleep(1.5)
print('revisadas',len(A),'problemas',len(mal));[print(m) for m in mal]
