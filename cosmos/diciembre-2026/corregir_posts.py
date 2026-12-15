"""Post 63 (requisitos para vender) y 71 (BIESS): correcciones del 14-dic-2026. Copia previa en antes/posts.json."""
import sys,re
sys.path.insert(0,'.')
from publicar import call,P,H,T,L,W
g=lambda i:call('GET',f'/wp/v2/posts/{i}',params={'context':'edit'})['content']['raw']
c=g(71);n=c.replace('https://chatgpt.com/propiedades/',W+'/propiedades/').replace('https://chatgpt.com/servicios/',W+'/servicios/')
print('71',c.count('chatgpt.com'),n.count('chatgpt.com'))
if n!=c: call('POST','/wp/v2/posts/71',{'content':n})
c=g(63)
bl='\n\n'.join([H('Lista rápida: qué pide la venta y quién lo entrega',2),
P('Para vender una casa o un terreno en Ecuador necesita la **escritura inscrita**, el **certificado de gravámenes actualizado**, el **impuesto predial pagado**, el certificado de no adeudar al municipio, el certificado catastral y la cédula de todos los dueños. Con eso el municipio liquida los impuestos y la notaría puede preparar la escritura.'),
T(['| Documento | Dónde se obtiene | Costo o dato útil |','|---|---|---|',
'| Escritura con razón de inscripción | La tiene el dueño; si se perdió, pida una copia certificada | Es la base de todo el trámite |',
'| Certificado de gravámenes | Registro de la Propiedad del cantón | $7 en Ibarra; en Otavalo, 3 % del salario básico ($14,46 en 2026) |',
'| Impuesto predial pagado | Municipio | El notario pide el del año anterior |',
'| Certificado de no adeudar | Municipio | En Otavalo lo piden a comprador y vendedor |',
'| Avalúo y certificado catastral | Municipio | Sirve para calcular la alcabala |',
'| Cédula y papeleta de votación | Cada dueño | Si es casado, también su cónyuge |']),
P('**¿Y los impuestos?** La alcabala es el 1 % y por costumbre la paga el comprador. La plusvalía la paga el vendedor: hasta el 10 % de la ganancia en inmuebles urbanos, con una rebaja del 5 % por cada año que fue dueño y sin cobro después de veinte.'),
H('¿Cambia algo si lo que vende es un terreno?',3),
P('Los documentos son los mismos. Añada dos: el informe de uso de suelo, porque el comprador querrá saber si puede construir, y un levantamiento con las medidas reales si los linderos no están claros. Si va a vender solo una parte, antes necesita que el municipio autorice la división.')])
m='<!-- wp:spacer {"height":"20px"} -->'
if 'Lista rápida: qué pide' not in c:
    i=c.index(m);c=c[:i]+bl+'\n\n'+c[i:]
k=len(re.findall(r'negociación\.4',c));c=c.replace('negociación.4','negociación.');print('63 negociación.4:',k)
call('POST','/wp/v2/posts/63',{'content':c,'meta':{'_yoast_wpseo_title':'Requisitos para vender una casa o terreno en Ecuador (2026)','_yoast_wpseo_metadesc':'Escritura, certificado de gravámenes, predial pagado y cédulas: la lista completa, dónde se saca cada documento, cuánto cuesta y qué impuestos paga.'}})
