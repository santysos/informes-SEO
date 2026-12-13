"""Página de revisión (borradores/revision.html) a partir de cambios.json y textos.py."""
import json,re,html
from preparar import AQ,B
from textos import *
P=json.load(open(AQ+'/cambios.json'));C=P['contenido']
lim=lambda s:re.sub(r'<!--.*?-->','',s,flags=re.S).replace('has-fixed-layout','').replace('<figure class="wp-block-table">','<div class="scroll">').replace('</figure>','</div>')
def rel(i):
    d=C[str(i)]['despues'];s=d.get('content') or json.loads(d['meta']['_elementor_data']).__str__()
    return re.findall(r'<a href="[^"]+">(.*?)</a>',s[s.rindex('Te puede servir'):])
import html as H
tit=lambda c,i:NOMBRE.get(i) or H.unescape(c['antes'].get('title') or c['url'].split('/')[-2].replace('-',' ').capitalize())
NOM={2730:'Correo corporativo vs correo personal',2726:'Ventajas de utilizar correos corporativos',2742:'10 razones para usar correos empresariales',2772:'El impacto en la confianza del cliente',2745:'Clave para la comunicación interna',2685:'Correos corporativos Ecuador: la clave del éxito',2776:'Correo corporativo personalizado'}
DAT={2730:(0,682),2726:(0,335),2742:(0,74),2772:(0,17),2745:(1,114),2685:(1,368),2776:(0,156)}
def union(d):return ''.join(f'<li><span>{NOM[a]}</span><small>{DAT[a][0]} {"clic" if DAT[a][0]==1 else "clics"}, {DAT[a][1]} impresiones</small></li>' for a,b in ABSORBER.items() if b==d)
filas=''.join(f'<tr><td>{html.escape(tit(C[str(i)],i))}</td><td>{"<br>".join(rel(i))}</td></tr>' for i in REL)
def ficha(d,c):return f'<dl><dt>Título en Google</dt><dd>{d["yoast_title"]}</dd><dt>Descripción</dt><dd>{d["yoast_desc"]}</dd></dl>'
cuerpo=lambda i:lim(C[str(i)]['despues']['content'])
faq=''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in SERVICIO['faq'])
web=lambda s:s.replace('href="/','href="'+B+'/')
open(AQ+'/borradores/revision.html','w').write(f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Borrador SEO Creative Web</title>
<meta name="claude:search" content="Borrador para revisar los cambios de SEO de creativeweb.com.ec: limpieza de direcciones viejas, artículos relacionados y unión de los artículos de correo corporativo. Incluye los textos nuevos completos y la lista de enlaces. Documento de lectura en blanco, negro y azul.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0c0f13);--ink:light-dark(#0b0e12,#eef1f2);--sub:light-dark(#4d565d,#a9b3b9);--zone:light-dark(#e6f4fb,#10252f);--blue:light-dark(#0071a8,#4cc3f5);--line:light-dark(#cfd8dc,#2c363c)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:24px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Outfit,system-ui,sans-serif;overflow-x:clip}}
section,header{{padding:clamp(32px,5vw,64px) max(5vw,16px)}}section>*,header>*{{max-width:1120px;margin-inline:auto}}
header{{background:#0b0e12;color:#fff}}header p{{color:#c8d1d6;max-width:1120px}}
h1{{font-size:clamp(32px,5vw,50px);line-height:1.05;font-weight:600;margin:0 auto 16px;text-wrap:balance}}h2{{font-size:clamp(25px,3vw,34px);line-height:1.1;font-weight:600;margin:0 auto 14px}}h3{{font-size:19px;line-height:1.25;margin:24px 0 6px}}
a{{color:var(--blue)}}header a{{color:#6fd0f8}}p{{margin:0 auto 14px}}section>p,section>ul,section>ol{{max-width:1120px}}
.zona{{background:var(--zone)}}
.n{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:20px;margin-top:32px}}.n b{{display:block;font-size:40px;line-height:1;font-weight:600;color:#6fd0f8}}.n span{{color:#c8d1d6}}
.u{{display:grid;grid-template-columns:minmax(0,1.2fr) 40px minmax(0,1fr);align-items:center;gap:12px;margin-bottom:28px}}.u ul{{list-style:none;margin:0;padding:0;display:grid;gap:6px}}.u li{{background:var(--bg);padding:10px 14px;border-radius:6px}}.u small{{display:block;color:var(--sub);font-size:14px}}.u i{{font-style:normal;font-size:30px;text-align:center;color:var(--blue)}}.u .d{{background:#0b0e12;color:#fff;border-radius:6px;padding:22px;font-size:20px;line-height:1.25}}
details{{border-top:1px solid var(--line);padding:6px 0}}summary{{cursor:pointer;font-size:20px;font-weight:500;padding:12px 0;min-height:44px}}article{{max-width:70ch;padding-bottom:24px}}article h2{{font-size:24px;margin:32px 0 10px}}
blockquote{{margin:22px 0;padding:18px 22px;background:var(--zone);border-radius:6px}}blockquote p{{margin:0}}
dl{{margin:0 0 20px;padding:16px 18px;background:var(--zone);border-radius:6px}}dt{{color:var(--sub);font-size:14px}}dd{{margin:0 0 8px}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;margin:0 0 16px}}th,td{{text-align:left;vertical-align:top;padding:9px 10px;border-bottom:1px solid var(--line)}}th{{font-weight:600}}li{{margin-bottom:6px}}
@media(max-width:600px){{table{{font-size:14px}}.u{{grid-template-columns:1fr}}.u i{{transform:rotate(90deg)}}}}
</style></head><body>
<header><h1>Creative Web: primero ordenar, después escribir más</h1>
<p>Borrador del 13 de diciembre de 2026. Nada de esto está publicado. Cubre los pasos 1 a 3: limpieza, artículos relacionados y correos corporativos.</p>
<div class="n"><div><b>135 a 72</b><span>direcciones en el mapa del sitio</span></div><div><b>42</b><span>artículos con «Te puede servir»</span></div><div><b>7 en 2</b><span>artículos de correo que se unen</span></div><div><b>0</b><span>cambios en la página líder de la UAFE</span></div></div></header>
<section><h2>Dos artículos de la UAFE que Google todavía no visita</h2>
<p>«Certificado de cumplimiento» (30 de noviembre) y «Usuario de SISLAFT» (7 de diciembre) tienen cero impresiones. Google descubrió el primero y no lo ha visitado; el segundo ni lo conoce. Los demás artículos de la serie no los enlazan.</p>
<p>Los sumo a la serie en cuatro artículos y en la página del paquete UAFE. Es el cambio más chico y probablemente el que más rinde, porque ese tema ya trae clientes. «Sujeto obligado UAFE» no se toca, y «Código de registro» espera al 25 de diciembre porque su título está en medición.</p></section>
<section class="zona"><h2>Siete artículos repetidos pasan a dos páginas</h2>
<p>Salen para las mismas búsquedas y juntos sumaron 2 clics en 90 días. Sus direcciones quedan redirigidas y los textos guardados como borrador, así que se puede volver atrás.</p>
<div class="u"><ul>{union(2750)}</ul><i>→</i><div class="d">{GUIA["title"]}</div></div>
<div class="u"><ul>{union(931)}</ul><i>→</i><div class="d">Página de servicio: correos corporativos para empresas en Ecuador</div></div>
<p>«Elegir el nombre» se queda como artículo propio, reescrito con ejemplos: trajo 75 clics en el último año y casi se apagó. «Proteger tu correo» y las guías de configuración también se quedan.</p></section>
<section><h2>Textos nuevos para leer</h2>
<details open><summary>Página de servicio de correos: lo que cambia</summary><article>{ficha(SERVICIO,0)}<p><strong>Título de la página:</strong> correos corporativos para empresas en Ecuador. El actual, «correo con el nombre de tu empresa», pasa a la línea pequeña de arriba.</p><p>El resto del texto se queda. Se agregan el precio, dos preguntas y los enlaces a las guías:</p>{SERVICIO['precio']}{faq}{web(SERVICIO['guias'])}</article></details>
<details><summary>{GUIA['title']}</summary><article>{ficha(GUIA,0)}{cuerpo(2750)}</article></details>
<details><summary>{NOMBRES['title']}</summary><article>{ficha(NOMBRES,0)}{cuerpo(2781)}</article></details></section>
<section class="zona"><h2>La limpieza</h2>
<ul><li><strong>56 artículos ya redirigidos siguen publicados.</strong> Por eso salen en el mapa del sitio, en el blog y en «artículo anterior / siguiente». Pasan a borrador; la redirección sigue funcionando.</li>
<li><strong>13 redirecciones dan dos saltos.</strong> Quedan directas a la página final.</li>
<li><strong>6 artículos conservan enlaces viejos en el texto.</strong> Se corrigen. El séptimo es uno de los que se unen.</li>
<li><strong>Una errata en Google:</strong> «Cómo Verificar si <em>en</em> Dominio Está Disponible».</li></ul></section>
<section><h2>Una tabla de precios que no coincide con la tienda</h2>
<p>Seis artículos de correo y el de email marketing muestran una tabla antigua que ofrece correos <strong>ilimitados desde $4,99 al mes</strong>. El plan Inicial actual incluye 10. Con la unión desaparece de los seis; queda en el de email marketing, y no la he cambiado porque es una plantilla compartida.</p></section>
<section><h2>Enlaces de «Te puede servir»</h2><p>Van al final de cada artículo: tres lecturas del mismo tema y la página que vende.</p>
<details><summary>Ver los 42 artículos y sus enlaces</summary><div class="scroll"><table><thead><tr><th>Artículo</th><th>Enlaza a</th></tr></thead><tbody>{filas}</tbody></table></div></details></section>
<section class="zona"><h2>Cómo sabremos si funcionó</h2><p>Punto de partida, del 12 de noviembre al 9 de diciembre: 148 clics, 18.077 impresiones y posición 15,5. Se mide a las 4 y a las 8 semanas, por separado: serie UAFE, correos corporativos y el resto. El artículo del «.com» queda fuera de la cuenta, porque trae miles de impresiones que no son de clientes.</p></section>
</body></html>''')
