import sys,json,time;sys.path.insert(0,'/private/tmp/claude-501/s/530322692457/scratchpad')
from cosapi import *
for i in(5,7):
    try: call('DELETE',f'/code-snippets/v1/snippets/{i}')
    except Exception as e: print(i,str(e)[:120])
CSS='''<style>
.cbr-lst-hero{max-width:1140px;margin:0 auto;padding:0 20px;color:#fff;font-family:Montserrat,sans-serif}
.cbr-lst-hero h1{font-size:40px;line-height:1.15;font-weight:800;color:#fff;margin:8px 0 12px}
.cbr-lst-miga,.cbr-lst-miga a{font-size:13px;color:#D5DCE4!important;margin:0}
.cbr-lst-intro{max-width:760px}.cbr-lst-intro p{color:#E6EBF0;font-size:16px;line-height:1.7;margin:0}
.cbr-lst-intro a{color:#fff!important;text-decoration:underline}
.cbr-lst-pag{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:32px 0 0}
.cbr-lst-pag .page-numbers{min-width:42px;padding:9px 14px;border-radius:10px;background:#F5F6F8;color:#1A2B3C;font-weight:700;text-align:center}
.cbr-lst-pag .current{background:#C74E31;color:#fff}
.cbr-lst-enl{max-width:1140px;margin:0 auto;padding:0 20px;font-family:Montserrat,sans-serif}
.cbr-lst-enl h2{font-size:20px;font-weight:800;color:#1A2B3C;margin:0 0 12px}
.cbr-lst-enl p{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 26px}
.cbr-lst-enl a{padding:9px 16px;border-radius:999px;background:#fff;border:1px solid #D9DFE6;color:#1A2B3C!important;font-size:14px;font-weight:600}
.cbr-lst-enl a:hover{border-color:#E2583A;color:#C74E31!important}
@media(max-width:767px){.cbr-lst-hero h1{font-size:28px}}
</style>'''
px=lambda t,r,b,l:{"unit":"px","top":str(t),"right":str(r),"bottom":str(b),"left":str(l),"isLinked":False}
def sc(i,s): return {"id":i,"elType":"widget","widgetType":"shortcode","settings":{"shortcode":s},"elements":[]}
def con(i,st,el): return {"id":i,"elType":"container","isInner":False,"settings":{"flex_direction":"column",**st},"elements":el}
pag=json.load(open('antes/pag-19.json'))['meta']['_elementor_data'];pag=json.loads(pag) if isinstance(pag,str) else pag
def busca(e,i):
    for x in e:
        if x['id']==i:return x
        y=busca(x.get('elements',[]),i)
        if y:return y
g=dict(busca(pag,'pp00006')['settings'])
for k in('posts_query','use_load_more','load_more_type','load_more_id','loader_spinner','loader_color','meta_query_relation'): g.pop(k,None)
g.update(is_archive_template='yes',posts_num=24,not_found_message='Por ahora no hay propiedades en esta sección. Escríbanos por WhatsApp y le avisamos cuando entre una.')
data=[con('cl00001',{"content_width":"full","background_background":"classic","background_color":"#0d1b2a","padding":px(52,0,48,0)},[{"id":"cl00002","elType":"widget","widgetType":"html","settings":{"html":CSS},"elements":[]},sc('cl00003','[cosmos_listado_titulo]')]),
 con('cl00004',{"content_width":"boxed","boxed_width":{"unit":"px","size":1140},"padding":px(48,20,48,20)},[{"id":"cl00005","elType":"widget","widgetType":"jet-listing-grid","settings":g,"elements":[]},sc('cl00006','[cosmos_listado_paginas]')]),
 con('cl00007',{"content_width":"full","background_background":"classic","background_color":"#F5F6F8","padding":px(44,0,30,0)},[sc('cl00008','[cosmos_listado_enlaces]')])]
r=call('POST','/wp/v2/elementor_library',{"title":"Listados de ciudad y tipo (Cosmos)","status":"publish","meta":{"_elementor_edit_mode":"builder","_elementor_template_type":"archive"}});T=r['id'];print('plantilla',T,r['meta'].get('_elementor_template_type'))
time.sleep(3);r=call('POST',f'/wp/v2/elementor_library/{T}',{"meta":{"_elementor_data":json.dumps(data,ensure_ascii=False)}})
time.sleep(3)
print(call('PUT',f'/elementor/v1/site-editor/templates-conditions/{T}',{"conditions":[{"type":"include","name":"archive","sub_name":x,"sub_id":""} for x in('ciudad-propiedad','tipo-propiedad','tipo-operacion')]}))
try: call('DELETE','/elementor/v1/cache')
except Exception as e: print('cache',str(e)[:80])
print(sql(f"select meta_key,left(meta_value,200) v from wp0i_postmeta where post_id={T}"))
