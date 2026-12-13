"""Segunda parte de aplicar.py (tras la parada del 13-dic por la caché): caché -> comprobar 301 -> borradores -> caché."""
import json,time,subprocess,sys
from preparar import api,AQ
P=json.load(open(AQ+'/cambios.json'));W='https://www.creativeweb.com.ec'
def ir(u):return subprocess.run(['curl','-s','-o','/dev/null','-m','60','-A','Mozilla/5.0 Chrome/120.0','-w','%{http_code} %{redirect_url}',u],capture_output=True,text=True).stdout.strip()
def cache():print('caché',api('DELETE','/elementor/v1/cache'),api('POST','/wp-super-cache/v1/cache',{'wp_delete_all_cache':True}))
cache();time.sleep(5);mal=[]
for r in P['redir_nuevas']+P['redir_cadenas']:
    x=ir(W+r['de'])
    if not(x.startswith('301') and x.rstrip('/').endswith(r['a'].rstrip('/'))):mal.append((r['de'],x))
    time.sleep(1)
print('301 que fallan',mal)
if mal:sys.exit(1)
for x in P['a_borrador']:
    r=api('POST',f"/wp/v2/posts/{x['id']}",{'status':'draft'});assert r['status']=='draft';print('borrador',x['id'],x['url']);time.sleep(6)
cache();print('LISTO')
