"""Valida y programa los 15 artículos de Cosmos (17 al 31-dic-2026, 08:00).
python3 publicar.py            -> solo valida
python3 publicar.py --publicar -> crea los que falten (busca el slug antes; no duplica)"""
import sys,re,json,glob,os,html,time
SP='/private/tmp/claude-501/s/530322692457/scratchpad';sys.path.insert(0,SP)
from cosapi import call,UA
import urllib.request
AQ=os.path.dirname(os.path.abspath(__file__));W='https://www.bienesraicescosmos.com'
CAT={25:'guias-de-compra',26:'inversiones',27:'mercado-inmobiliario',28:'tips-para-propietarios',29:'ciudades-de-imbabura',30:'legal-y-tramites'}
def leer(f):
    c,b=open(f).read().split('\n---\n',1);d=dict(l.split(': ',1) for l in c.strip().split('\n'))
    d['slug']=os.path.basename(f)[3:-3];d['cat']=int(d['cat']);d['cuerpo']=b.strip();d['url']=f"/{CAT[d['cat']]}/{d['slug']}/";return d
PO=[leer(f) for f in sorted(glob.glob(AQ+'/posts/*.md'))]
def inl(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:f'<a href="{W if m[2][0]=="/" else ""}{m[2]}">{m[1]}</a>',t)
    return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
P=lambda t:f'<!-- wp:paragraph -->\n<p>{inl(t)}</p>\n<!-- /wp:paragraph -->'
def H(t,n): return f'<!-- wp:heading{"" if n==2 else " {\"level\":3}"} -->\n<h{n} class="wp-block-heading">{inl(t)}</h{n}>\n<!-- /wp:heading -->'
def L(it,o):
    li='\n'.join(f'<!-- wp:list-item -->\n<li>{inl(i)}</li>\n<!-- /wp:list-item -->' for i in it);g='ol' if o else 'ul'
    return f'<!-- wp:list{" {\"ordered\":true}" if o else ""} -->\n<{g} class="wp-block-list">{li}</{g}>\n<!-- /wp:list -->'
def T(f):
    r=[[c.strip() for c in x.strip().strip('|').split('|')] for x in f]
    if f[0].startswith('| |'): r[0]=['']+[c.strip() for c in f[0].strip()[3:].strip('|').split('|')]
    assert len({len(x) for x in r})==1,f[0]
    th='<thead><tr>'+''.join(f'<th>{inl(c)}</th>' for c in r[0])+'</tr></thead>'
    tb='<tbody>'+''.join('<tr>'+''.join(f'<td>{inl(c)}</td>' for c in x)+'</tr>' for x in r[2:])+'</tbody>'
    return f'<!-- wp:table -->\n<figure class="wp-block-table"><table>{th}{tb}</table></figure>\n<!-- /wp:table -->'
def bloques(d):
    o=[];faq=[]
    for b in re.split(r'\n\s*\n',re.sub(r'(?m)^(#{2,3} .*)$',r'\1\n',d['cuerpo'])):
        l=b.strip().split('\n')
        if not l[0]: continue
        if l[0].startswith('### '): o.append(H(l[0][4:],3))
        elif l[0].startswith('## '): o.append(H(l[0][3:],2))
        elif l[0].startswith('|'): o.append(T(l))
        elif l[0].startswith('> '): o.append(f'<!-- wp:quote -->\n<blockquote class="wp-block-quote">{P(" ".join(x[2:] for x in l))}</blockquote>\n<!-- /wp:quote -->')
        elif re.match(r'- ',l[0]): o.append(L([x[2:] for x in l],0))
        elif re.match(r'\d+\. ',l[0]): o.append(L([re.sub(r'^\d+\. ','',x) for x in l],1))
        else: o.append(P(' '.join(l)))
    q=d['cuerpo'].split('## Preguntas frecuentes')[1]
    for m in re.finditer(r'### (.+)\n(.+)',q):
        faq.append({"@type":"Question","name":m[1],"acceptedAnswer":{"@type":"Answer","text":re.sub(r'<[^>]+>','',inl(m[2]))}})
    ms=urllib.parse.quote(f'Hola, leí el artículo «{d["titulo"]}» y quiero hacer una consulta.')
    o.append(H('¿Tiene una consulta sobre su caso?',2))
    o.append(P('Cosmos Bienes Raíces atiende en la García Moreno 356 y Roca, en Otavalo. Escríbanos y le responde una persona que conoce la zona.'))
    o.append(f'<!-- wp:buttons -->\n<div class="wp-block-buttons"><!-- wp:button -->\n<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="https://wa.me/593988539308?text={ms}" target="_blank" rel="noreferrer noopener">Escribir por WhatsApp</a></div>\n<!-- /wp:button --></div>\n<!-- /wp:buttons -->')
    o.append('<!-- wp:html -->\n<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":faq},ensure_ascii=False)+'</script>\n<!-- /wp:html -->')
    return '\n\n'.join(o),faq
MALAS='en el mundo actual|en la era digital|hoy en día|en la actualidad|cabe destacar|cabe mencionar|es importante|sin lugar a dudas|en resumen|en conclusión|en definitiva|no solo|ahora bien|dicho esto|ya sea|la mejor opción|amplia experiencia|amplia gama|integrales|a la vanguardia|líder en|sinergia|valor agregado|hogar de sus sueños'
def validar():
    viejos={p['link'].replace(W,'') for p in json.load(open(AQ+'/antes/posts.json'))}
    pr={p['slug']:p for p in json.load(open(AQ+'/antes/propiedades.json'))};me=json.load(open(SP+'/cosprop.json'))
    e=0;nu={p['url']:p['fecha'] for p in PO}
    for d in PO:
        x=[]
        if len(d['seo'])>60:x.append(f'seo {len(d["seo"])}')
        if not 138<=len(d['meta'])<=160:x.append(f'meta {len(d["meta"])}')
        t=d['cuerpo'];m=re.findall(MALAS,t.lower());x+=m
        if re.search(r'\b(tú|tus?|tienes|puedes|vos|podés|tenés|revisa tu)\b',t.lower()):x.append('tuteo')
        for u in re.findall(r'\]\((/[^)]*)\)',t):
            if u in nu:
                if nu[u]>=d['fecha']:x.append('futuro '+u)
            elif u.startswith('/propiedad/'):
                s=u.split('/')[2]
                if s not in pr:x.append('no existe '+u);continue
                q=me[str(pr[s]['id'])]
                if q.get('estado_publicacion')!='disponible':x.append('no disponible '+s)
                ln=next(l for l in t.split('\n') if u in l);n=re.sub(r'(?<=\d)\.(?=\d{3})','',ln)
                if q['precio'] not in n:x.append(f'precio {s} {q["precio"]}')
                for k in('area_total','area_construida'):
                    if '|' in ln and q.get(k) and not re.search(rf'\b{q[k]}\b',n):x.append(f'({k} {s} {q[k]})')
            elif u.count('/')==3 and not u.startswith(('/ciudad/','/tipo','/oper')) and u not in viejos:x.append('no existe '+u)
        b,f=bloques(d)
        if len(f)!=4:x.append(f'faq {len(f)}')
        if '**' in b or '](' in b:x.append('markdown suelto')
        w=len(re.findall(r'\w+',re.sub(r'\]\([^)]*\)','',t)))
        print(d['fecha'],w,d['slug'],x);e+=len([i for i in x if i[0]!='('])
    return e
def existe(slug):
    for s in('publish','future','draft','pending','private'):
        r=call('GET','/wp/v2/posts',params={'slug':slug,'status':s,'_fields':'id,slug,status,date'})
        if r:return r[0]
def media(d):
    k,v=d['foto'].split(':',1)
    if k=='propiedad':
        pid=int(v);return next(p['featured_media'] for p in json.load(open(AQ+'/antes/propiedades.json')) if p['id']==pid)
    return int(v)  # foto que ya está en la biblioteca: el servidor bloquea subidas por API (406)
if __name__=='__main__':
    e=validar();print('errores',e)
    if '--publicar' in sys.argv and not e:
        out=[]
        for d in PO:
            x=existe(d['slug'])
            if not x:
                b,_=bloques(d);m=media(d)
                body={'title':d['titulo'],'slug':d['slug'],'status':'future','date':d['fecha']+'T08:00:00','author':1,'categories':[d['cat']],'content':b,'excerpt':d['meta'],'featured_media':m,
                 'meta':{'_yoast_wpseo_title':d['seo'],'_yoast_wpseo_metadesc':d['meta'],'_yoast_wpseo_focuskw':d['clave']}}
                try:x=call('POST','/wp/v2/posts',body)
                except RuntimeError:raise
                except Exception as er:
                    print('corte, reviso',er);time.sleep(60);x=existe(d['slug'])
                    if not x:raise
                time.sleep(25)
            out.append({'id':x['id'],'slug':d['slug'],'fecha':x['date'],'url':W+d['url']});print(x['id'],x['status'],x['date'],d['slug'],flush=True)
        json.dump(out,open(AQ+'/publicados.json','w'),ensure_ascii=False,indent=1)
