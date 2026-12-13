"""Comprueba el sitio en vivo contra cambios.json (solo lectura)."""
import json,re,subprocess,html,time,collections
from preparar import AQ,nz
P=json.load(open(AQ+'/cambios.json'));W='https://www.creativeweb.com.ec'
def baja(u,*a):return subprocess.run(['curl','-s','-m','40','-A','Mozilla/5.0 Chrome/120.0 Safari/537.36',*a,u],capture_output=True,text=True).stdout
def est(u):return baja(u,'-o','/dev/null','-w','%{http_code} %{redirect_url}')
mapa=[u for s in re.findall(r'<loc>(.*?)</loc>',baja(W+'/sitemap_index.xml')) for u in re.findall(r'<loc>(https://www[^<]+/)</loc>',baja(s))]
print('mapa',len(mapa));muertas={x['url'] for x in P['a_borrador']};print('viejas en el mapa',[u for u in mapa if nz(u) in muertas])
R=P['redir_nuevas']+P['redir_cadenas'];dest={nz(r['de']):nz(r['a']) for r in R}
mal=[]
for x in P['a_borrador']:
    s=est(W+x['url']+'/').split(' ');f=est(s[1]) if len(s)>1 and s[1] else ''
    if s[0]!='301' or not f.startswith('200'):mal.append((x['url'],s,f))
    time.sleep(.5)
print('63 viejas: 301 directo a 200, fallan',mal)
for r in R:
    s=est(W+r['de'] if r['de'][0]=='/' else r['de'])
    if nz(s.split(' ')[-1])!=nz(r['a']):print('redir mal',r,s)
viejos=collections.Counter()
for u in mapa:
    h=baja(u);t=re.search(r'<title>(.*?)</title>',h,re.S);n=len(re.findall(r'<h1\b',h))
    if n!=1 or not t:print('H1',n,u)
    c=next((c for c in P['contenido'].values() if c['url']==u),None)
    if c and 'artículos relacionados' in c['que'] and 'Te puede servir' not in h:print('sin bloque',u)
    if c and c['despues'].get('meta',{}).get('_yoast_wpseo_title'):print(html.unescape(t[1]))
    if c and 'serie UAFE completa' in c['que']:print('serie',u[28:],'usuario-sislaft-uafe' in h[:h.find('sigue leyendo')])
    for l in {nz(l) for l in re.findall(r'href="([^"]+)"',h) if 'www.creativeweb.com.ec' in l or l.startswith('/')}&muertas:viejos[l]+=1
    time.sleep(.5)
print('enlaces a viejas en páginas vivas',viejos)
