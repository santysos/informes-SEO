"""301 + borrador de los artículos repetidos. Antes: la página que queda debe responder 200 y tener ya el texto traspasado. --aplicar publica."""
from comun import *
import sys
from textos import UNIR,ADD
A={a['id']:a for a in json.load(open(AQ+'/antes/posts.json'))};R=W.split('/wp/v2')[0]
class N(urllib.request.HTTPRedirectHandler):
    def redirect_request(s,*a):return None
def ver(u):
    r=urllib.request.Request(u,headers={'User-Agent':CAB['User-Agent']})
    try:
        x=urllib.request.build_opener(N).open(r,timeout=60);return x.status,x.read().decode('utf8','ignore')
    except urllib.error.HTTPError as x:return x.code,x.headers.get('Location','')
def red(m,p,d=None):
    r=urllib.request.Request(R+p,headers=CAB,method=m,data=json.dumps(d).encode() if d else None);return json.loads(urllib.request.urlopen(r,timeout=90).read())
if __name__=='__main__':
    ex={};p=0
    while True:
        L=red('GET',f'/redirection/v1/redirect?per_page=200&page={p}')['items'];ex.update({x['url']:(x.get('action_data') or {}).get('url') for x in L});p+=1
        if len(L)<200:break
        time.sleep(5)
    print('reglas actuales',len(ex));rt=lambda i:A[i]['link'].split('hidrobo.com',1)[1]
    for o in UNIR:
        c=[u for u,d in ex.items() if d and d.rstrip('/').endswith(rt(o).rstrip('/'))]
        if c:print('CADENA: reglas que llevan a',rt(o),c)
    for o,n in UNIR.items():
        s,h=ver(A[n]['link']);t=ADD.get(n)
        import re as _r
        ok=s==200 and (not t or _r.sub('<[^>]+>','',t[1][0].split('\n')[1]) in h.replace('&#8217;','’'));print(o,rt(o),'->',rt(n),s,'texto' if ok else 'FALTA TEXTO')
        if '--aplicar' in sys.argv:
            assert ok
            if rt(o) not in ex:red('POST','/redirection/v1/redirect',{'url':rt(o),'action_data':{'url':rt(n)},'action_type':'url','action_code':301,'match_type':'url','group_id':1,'title':'Artículos repetidos dic-2026'});time.sleep(6)
            api('POST',f'/posts/{o}',{'status':'draft'});time.sleep(6);print('   ',ver(A[o]['link']))
        time.sleep(3)
