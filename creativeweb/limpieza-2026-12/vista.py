"""Vista previa local: pone los textos nuevos sobre el HTML real. Salida en borradores/."""
import json,re,subprocess,os
from preparar import AQ
P=json.load(open(AQ+'/cambios.json'))['contenido']
def baja(u):return subprocess.run(['curl','-s','-A','Mozilla/5.0 Chrome/120.0 Safari/537.36',u],capture_output=True,text=True).stdout
def fija(h):return re.sub(r'(href|src)="/(?!/)',r'\1="https://www.creativeweb.com.ec/',h).replace('<head>','<head><base href="https://www.creativeweb.com.ec/">',1)
def caja(h,ini,nuevo):
    i=h.index(ini);i=h.index('>',h.index('elementor-widget-container',i))+1;p=1;j=i
    for m in re.finditer(r'<(/?)div\b',h[i:]):
        p+=-1 if m[1] else 1
        if p==0:j=i+m.start();break
    return h[:i]+nuevo+h[j:]
for i,n in(('2750','guia-que-es'),('2781','nombres')):
    c=P[i];h=baja(c['url']);d=c['despues'];t=re.sub(r'<!--.*?-->','',d['content'],flags=re.S)
    h=caja(h,'data-widget_type="theme-post-content.default"',t);h=re.sub(r'(<h1[^>]*>).*?(</h1>)',lambda m:m[1]+d['title']+m[2],h,1,flags=re.S)
    open(f'{AQ}/borradores/{n}.html','w').write(fija(h))
c=P['931'];h=baja(c['url']);N={}
def w(ns):
    for e in ns:N[e['id']]=e;w(e['elements'])
w(json.loads(c['despues']['meta']['_elementor_data']))
for k in('db7f2ad','dc5ddf2'):h=caja(h,f'data-id="{k}"',N[k]['settings']['editor'])
h=re.sub(r'(<h1[^>]*>).*?(</h1>)',lambda m:m[1]+N['4bc7c4e']['settings']['title']+m[2],h,1,flags=re.S)
i=h.index('data-id="40ae623"');h=h[:i]+h[i:].replace('correo corporativo</div>',N['40ae623']['settings']['title']+'</div>',1)
open(AQ+'/borradores/servicio-correos.html','w').write(fija(h))
