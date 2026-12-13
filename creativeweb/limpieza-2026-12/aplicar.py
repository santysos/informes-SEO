"""Publica cambios.json. Sin --aplicar solo muestra lo que haría. --revertir deshace los textos y vuelve a publicar.
Orden: textos -> comprobar destinos -> redirecciones -> comprobar -> a borrador -> limpiar cachés."""
import sys,json,os,time,subprocess
from preparar import api,AQ
P=json.load(open(os.path.join(AQ,'cambios.json')));HACER='--aplicar' in sys.argv;REV='--revertir' in sys.argv
WWW='https://www.creativeweb.com.ec'
def ir(u):
    return subprocess.run(['curl','-s','-o','/dev/null','-m','40','-A','Mozilla/5.0 Chrome/120.0','-w','%{http_code} %{redirect_url}',u],capture_output=True,text=True).stdout.strip()
def w(p,d):
    if HACER: time.sleep(8); return api('POST',p,d)
    print('  haría POST',p,str({k:(v if len(str(v))<90 else '…') for k,v in d.items()})[:170])
if REV:
    for i,c in P['contenido'].items(): w(f"/wp/v2/{c['tipo']}/{i}",{**c['antes'],'meta':{k:v or '' for k,v in c['antes'].get('meta',{}).items()}} if 'meta' in c['antes'] else c['antes'])
    for x in P['a_borrador']: w(f"/wp/v2/posts/{x['id']}",{'status':'publish'})
    print('Las 7 redirecciones nuevas se apagan a mano en wp-admin → Herramientas → Redirection:',[x['de'] for x in P['redir_nuevas']]);sys.exit()
# nada se escribe si alguien editó una página después de preparar el plan
for i,c in P['contenido'].items():
    m=api('GET',f"/wp/v2/{c['tipo']}/{i}",context='edit',_fields='modified_gmt')['modified_gmt'];time.sleep(1)
    if m!=c['modified']: sys.exit(f"PARO: {c['url']} cambió ({m}); vuelve a correr preparar.py")
for i,c in P['contenido'].items():
    print(i,c['url'],'·',', '.join(c['que'])); d=dict(c['despues']);metas=d.pop('meta',{})
    if d: w(f"/wp/v2/{c['tipo']}/{i}",d)
    for k,v in metas.items(): w(f"/wp/v2/{c['tipo']}/{i}",{'meta':{k:v}})
    if HACER:
        x=api('GET',f"/wp/v2/{c['tipo']}/{i}",context='edit')
        for k,v in metas.items(): assert (json.loads(x['meta'][k])==json.loads(v) if k=='_elementor_data' else x['meta'][k]==v),(i,k)
        if 'content' in d: assert x['content']['raw'].strip()==d['content'].strip(),i
for r in P['redir_nuevas']+P['redir_cadenas']: assert ir(WWW+r['a']).startswith('200'),('destino caído',r['a'])
for r in P['redir_nuevas']:
    print('301',r['de'],'->',r['a']);w('/redirection/v1/redirect',{'url':r['de'],'action_data':{'url':r['a']},'action_type':'url','match_type':'url','action_code':301,'group_id':1,'regex':False})
for r in P['redir_cadenas']:
    print('cadena',r['de'][:60],'->',r['a']);w(f"/redirection/v1/redirect/{r['id']}",{'url':r['de'],'action_data':{'url':r['a']},'action_type':'url','match_type':'url','action_code':301,'group_id':1,'regex':False})
if HACER: # la caché sirve la página vieja si no se vacía antes
    api('POST','/wp-super-cache/v1/cache',{'wp_delete_all_cache':True});time.sleep(5)
    for r in P['redir_nuevas']+P['redir_cadenas']: x=ir(WWW+r['de'] if r['de'].startswith('/') else r['de']);assert x.startswith('301') and x.rstrip('/').endswith(r['a'].rstrip('/')),(r,x)
for x in P['a_borrador']: print('borrador',x['id'],x['url'],'·',x['motivo']);w(f"/wp/v2/posts/{x['id']}",{'status':'draft'})
if HACER:
    api('DELETE','/elementor/v1/cache');api('POST','/wp-super-cache/v1/cache',{'wp_delete_all_cache':True})
    for x in P['a_borrador']: s=ir(WWW+x['url']+'/');print(x['url'],s) if not s.startswith('301') else None
    print('LISTO')
else: print('\nSIMULACIÓN: no se escribió nada')
