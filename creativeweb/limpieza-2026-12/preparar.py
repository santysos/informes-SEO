"""Lee el sitio (solo lectura), arma cambios.json con antes/después. No escribe nada en el sitio."""
import json,re,html,sys,copy,os,urllib.request,urllib.parse,base64,time
from textos import *
AQ=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.join(AQ,'..','..')
env={m[1]:m[2] for m in (re.match(r'\s*(CREATIVEWEB_\w+)\s*=\s*["\']?(.*?)["\']?\s*$',l) for l in open(os.path.join(RAIZ,'.env'))) if m}
ROOT=env['CREATIVEWEB_WP_BASE'].split('/wp-json')[0].rstrip('/')+'/wp-json'
CAB={'Authorization':'Basic '+base64.b64encode((env['CREATIVEWEB_WP_USER']+':'+env['CREATIVEWEB_WP_APP_PASS']).encode()).decode(),
 'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120.0 Safari/537.36','Content-Type':'application/json'}
def api(met,p,datos=None,**k):
    u=ROOT+p+('?'+urllib.parse.urlencode(k) if k else '')
    r=urllib.request.Request(u,headers=CAB,method=met,data=json.dumps(datos).encode() if datos is not None else None)
    t=urllib.request.urlopen(r,timeout=90).read(); return json.loads(t) if t else {}
nz=lambda x:re.sub(r'^https?://[^/]+','',html.unescape(x)).split('?')[0].split('#')[0].rstrip('/') or '/'
bl=lambda n,h,a='':f'<!-- wp:{n}{a} -->\n{h}\n<!-- /wp:{n} -->'
def bloques(c):
    o=[]
    for b in c:
        t=b[0]
        if t=='p':o.append(bl('paragraph',f'<p>{b[1]}</p>'))
        elif t=='h2':o.append(bl('heading',f'<h2 class="wp-block-heading">{b[1]}</h2>'))
        elif t=='h3':o.append(bl('heading',f'<h3 class="wp-block-heading">{b[1]}</h3>',' {"level":3}'))
        elif t in('ul','ol'):
            li='\n'.join(bl('list-item',f'<li>{x}</li>') for x in b[1])
            o.append(bl('list',f'<{t} class="wp-block-list">\n{li}\n</{t}>',' {"ordered":true}' if t=='ol' else ''))
        elif t=='quote':o.append(bl('quote','<blockquote class="wp-block-quote">'+bl('paragraph',f'<p>{b[1]}</p>')+'</blockquote>'))
        elif t=='table':
            f=lambda r,e:'<tr>'+''.join(f'<{e}>{x}</{e}>' for x in r)+'</tr>'
            o.append(bl('table','<figure class="wp-block-table"><table class="has-fixed-layout"><thead>'+f(b[1],'th')+'</thead><tbody>'+''.join(f(r,'td') for r in b[2])+'</tbody></table></figure>'))
    return '\n\n'.join(o)
def main():
    T={}
    for t in('posts','pages'):
        pg=1
        while 1:
            d=api('GET',f'/wp/v2/{t}',per_page=50,page=pg,status='publish',context='edit')
            for x in d:x['_t']=t;T[x['id']]=x
            if len(d)<50:break
            pg+=1;time.sleep(1)
    R=[];pg=0
    while 1:
        d=api('GET','/redirection/v1/redirect',per_page=100,page=pg);R+=d['items'];pg+=1
        if len(R)>=d['total']:break
    red={nz(r['url']):nz(r['action_data']['url']) for r in R if r['enabled']}
    def fin(k):
        while k in red:k=red[k]
        return k
    K={i:nz(x['link']) for i,x in T.items()}
    vivos={i for i in T if K[i] not in red}
    C={}   # id -> dict de campos nuevos
    def reg(i):return C.setdefault(i,{'tipo':T[i]['_t'],'url':T[i]['link'],'modified':T[i]['modified_gmt'],'que':[],'despues':{}})
    raw=lambda i:C.get(i,{}).get('despues',{}).get('content',T[i]['content']['raw'])
    def titulo(i):return NOMBRE.get(i) or html.unescape(T[i]['title']['raw'])
    for i,d in((GUIA_ID,GUIA),(NOMBRES_ID,NOMBRES)):
        c=reg(i);c['que'].append('texto nuevo');c['despues'].update(title=d['title'],content=bloques(d['cuerpo']),meta={'_yoast_wpseo_title':d['yoast_title'],'_yoast_wpseo_metadesc':d['yoast_desc']},excerpt=d['yoast_desc'])
    c=reg(3246);c['que'].append('errata del título');c['despues'].setdefault('meta',{})['_yoast_wpseo_title']='Cómo Verificar si un Dominio Está Disponible: Consejos'
    # enlaces viejos en el texto
    for i in vivos:
        if i in(GUIA_ID,NOMBRES_ID) or i in ABSORBER:continue
        s=raw(i)
        def f(m):
            l=m[2]
            if ('creativeweb.com.ec' in l and 'ventas.' not in l or l.startswith('/')) and nz(l) in red:return m[1]+B+fin(nz(l))+'/'+m[3]
            return m[0]
        n=re.sub(r'(href=")([^"]+)(")',f,s)
        if n!=s:c=reg(i);c['que'].append('enlace viejo corregido');c['despues']['content']=n
    for i,n in SERIE.items():
        s=raw(i);j=s.rfind('</ul>',s.find('cw-serie-uafe'));assert s.count('cw-serie-uafe')>=1 and j>0,i
        li=''.join(bl('list-item',f'<li><a href="{T[x]["link"]}">{NOMBRE[x]}</a></li>')+'\n' for x in n if K[x] not in s[s.find('cw-serie-uafe'):])
        c=reg(i);c['que'].append('serie UAFE completa');c['despues']['content']=s[:j]+li+s[j:]
    for i,(a,sv) in REL.items():
        assert i in vivos and all(x in vivos and x not in ABSORBER and x!=i for x in a),i
        u,n=S[sv]; it=[f'<a href="{T[x]["link"]}">{titulo(x)}</a>' for x in a]+[f'<a href="{u}">{n}</a>']
        c=reg(i);c['que'].append('artículos relacionados')
        if T[i]['meta'].get('_elementor_edit_mode'):
            d=json.loads(T[i]['meta']['_elementor_data']);L=[]
            def w(ns):
                for e in ns:
                    if e.get('widgetType')=='text-editor':L.append(e)
                    w(e['elements'])
            w(d);L[-1]['settings']['editor']+='<h2>Te puede servir</h2><ul>'+''.join(f'<li>{x}</li>' for x in it)+'</ul>'
            c['despues'].setdefault('meta',{})['_elementor_data']=json.dumps(d)
        else:
            g='<!-- wp:group {"className":"cw-serie-uafe cw-relacionados"} -->\n<div class="wp-block-group cw-serie-uafe cw-relacionados">'+bloques([('h2','Te puede servir'),('ul',it)])+'</div>\n<!-- /wp:group -->'
            assert 'cw-relacionados' not in raw(i);c['despues']['content']=raw(i).rstrip()+'\n\n'+g
    # páginas Elementor
    def elem(i,fn,que,**meta):
        d=json.loads(T[i]['meta']['_elementor_data']);N={}
        def w(ns):
            for e in ns:N[e['id']]=e;w(e['elements'])
        w(d);fn(N);c=reg(i);c['que'].append(que);c['despues']['meta']={'_elementor_data':json.dumps(d),**meta}
    def serv(N):
        N['40ae623']['settings']['title']=SERVICIO['antetitulo'];N['4bc7c4e']['settings']['title']=SERVICIO['h1']
        N['db7f2ad']['settings']['editor']=SERVICIO['precio']+N['db7f2ad']['settings']['editor']
        e=N['dc5ddf2']['settings'];h='<h2>Preguntas que nos hacen siempre</h2>';assert h in e['editor']
        e['editor']=e['editor'].replace(h,h+''.join(f'\n\n<h3>{q}</h3>\n<p>{a}</p>' for q,a in SERVICIO['faq']))+SERVICIO['guias']
        s=N['25c12a7']['settings'];k='"mainEntity":[';assert s['html'].count(k)==1
        s['html']=s['html'].replace(k,k+''.join(json.dumps({'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}},ensure_ascii=False)+',' for q,a in SERVICIO['faq']))
    elem(SERV_ID,serv,'frase de búsqueda en H1 y título, precio, preguntas y guías',_yoast_wpseo_title=SERVICIO['yoast_title'],_yoast_wpseo_metadesc=SERVICIO['yoast_desc'])
    def land(N):
        e=N['e5ba218']['settings'];assert e['editor'].count('</ul>')==1
        e['editor']=e['editor'].replace('</ul>',''.join(f'<li><a href="{K[x]}/">{NOMBRE[x]}</a></li>\n' for x in(4132,4134))+'</ul>')
    elem(4063,land,'serie UAFE completa')
    for i,c in C.items():
        a={}
        for k,v in c['despues'].items():
            a[k]={m:T[i]['meta'].get(m) for m in v} if k=='meta' else T[i][k]['raw']
        c['antes']=a
    viejas=sorted(i for i in T if K[i] in red)
    plan=dict(contenido=C,
      redir_nuevas=[{'id':a,'de':K[a]+'/','a':K[d]+'/'} for a,d in ABSORBER.items()],
      redir_cadenas=[{'id':r['id'],'de':r['url'],'antes':r['action_data']['url'],'a':fin(nz(r['action_data']['url']))+'/'} for r in R if r['enabled'] and nz(r['action_data']['url']) in red],
      a_borrador=[{'id':i,'url':K[i],'motivo':'ya redirigido'} for i in viejas]+[{'id':i,'url':K[i],'motivo':'se une a otro'} for i in ABSORBER])
    assert 4098 not in C and 4094 not in C
    json.dump(plan,open(os.path.join(AQ,'cambios.json'),'w'),ensure_ascii=False,indent=1)
    # comprobaciones
    mal=[];validas={K[i] for i in vivos if i not in ABSORBER}
    ent={k:0 for k in validas}
    for i in vivos-set(ABSORBER):
        x=T[i];de=C.get(i,{}).get('despues',{})
        s=(de.get('meta',{}).get('_elementor_data') or x['meta'].get('_elementor_data') or '').replace('\\/','/').replace('\\"','"') if x['meta'].get('_elementor_edit_mode') else de.get('content',x['content']['raw'])
        for l in {nz(l) for l in re.findall(r'href="([^"]+)"',s) if ('creativeweb.com.ec' in l and 'ventas.' not in l) or re.match(r'/[a-z0-9]',l)}:
            if '/wp-content/' in l or l=='/':continue
            if l in ent:
                ent[l]+= l!=K[i]
            else:mal.append((K[i],l))
    print('contenidos',len(C),'| redirecciones nuevas',len(plan['redir_nuevas']),'| cadenas',len(plan['redir_cadenas']),'| a borrador',len(plan['a_borrador']))
    print('enlaces a algo que no existe:',mal)
    print('artículos con menos de 2 enlaces desde el texto:',[k for i,k in K.items() if k in ent and T[i]['_t']=='posts' and ent[k]<2])
if __name__=='__main__':main()
