"""Artículos repetidos que se unen y lo que se traspasa a la página que queda (en usted, sin precios ni plazos de garantía)."""
UNIR={8185:7991,8288:8230,9289:8901,8577:8112,9551:8516,9018:9396,9151:9687,8092:8282,8018:8282,12436:8509,8523:8509}
def h(n,t):return f'<!-- wp:heading{"" if n==2 else chr(32)+chr(123)+chr(34)+"level"+chr(34)+":"+str(n)+chr(125)} -->\n<h{n} class="wp-block-heading">{t}</h{n}>\n<!-- /wp:heading -->'
def p(t):return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
def ul(*L):return '<!-- wp:list -->\n<ul class="wp-block-list">\n'+''.join(f'<!-- wp:list-item -->\n<li>{x}</li>\n<!-- /wp:list-item -->\n' for x in L)+'</ul>\n<!-- /wp:list -->'
def tabla(c,*F):
    return '<!-- wp:table -->\n<figure class="wp-block-table"><table><thead><tr>'+''.join(f'<th>{x}</th>' for x in c)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in f)+'</tr>' for f in F)+'</tbody></table></figure>\n<!-- /wp:table -->'
S='https://www.comercialhidrobo.com'
# id destino: (encabezado existente delante del cual se inserta, bloques)
ADD={
8230:('¿Por qué es importante revisar la ficha técnica?',[
 h(2,'Cómo leer una ficha técnica y comparar dos autos'),
 p('La ficha sirve de verdad cuando se pone al lado de otra. Pida la de cada modelo que le interesa y compare siempre la misma versión: un dato de la versión más equipada no vale para la de entrada.'),
 ul('<strong>Empiece por su uso.</strong> Si maneja en ciudad, mire primero consumo, largo y tipo de caja. Si sube a zonas altas o viaja cargado, mire el torque y la tracción.',
    '<strong>Compare las mismas unidades.</strong> Una marca publica el consumo en km/l y otra en litros por cada 100 km; conviértalos antes de decidir.',
    '<strong>Potencia y torque no son lo mismo.</strong> La potencia se nota al acelerar en carretera; el torque, al arrancar en una cuesta o con el auto lleno.',
    '<strong>Revise qué viene de serie.</strong> Airbags, control de estabilidad y asistencias de frenado pueden cambiar de una versión a otra.',
    '<strong>Mida el espacio con sus cosas.</strong> Los litros del maletero ayudan a comparar, pero lo que decide es si entran su coche de bebé o sus herramientas.'),
 p('Si un dato no aparece en la ficha, pregúntelo antes de firmar. En el concesionario le mostramos la ficha de la versión exacta que está cotizando.')]),
8901:('Equipamiento tecnológico',[
 h(2,'La Nissan Frontier en la Sierra y fuera de carretera'),
 p('En el norte del país una camioneta pasa de la Panamericana a un camino de tierra en pocos minutos. Estas son las ayudas que importan en ese uso; confirme con el asesor cuáles trae la versión que le interesa:'),
 ul('<strong>Cambio de tracción con un control.</strong> En las versiones 4x4 se pasa de 2WD a 4H con un giro; la 4LO queda para lodo, piedra o pendientes fuertes.',
    '<strong>Asistente de arranque en pendientes.</strong> Evita que la camioneta se vaya hacia atrás al salir en una cuesta.',
    '<strong>Control de descenso.</strong> Mantiene la velocidad baja al bajar sin que usted frene todo el tiempo.',
    '<strong>Bloqueo de diferencial trasero.</strong> Ayuda a salir cuando una de las ruedas pierde agarre.'),
 p('Para ciudad, carretera y trabajo liviano, la versión 4x2 suele ser suficiente. Si entra seguido a fincas, obras o páramo, vale la pena mirar las 4x4.')]),
8112:('Servicio postventa de calidad',[
 h(2,'Cómo cuidar su auto nuevo entre un mantenimiento y otro'),
 p('El taller se encarga de lo mecánico. Estos hábitos dependen de usted y son los que se notan cuando llega el momento de vender el auto:'),
 ul('<strong>Maneje suave.</strong> Las aceleraciones y frenadas bruscas gastan antes los frenos, las llantas y la suspensión.',
    '<strong>Cuide la pintura.</strong> Lávelo con frecuencia, encérelo y, si puede, parquéelo bajo techo o a la sombra.',
    '<strong>Revise la presión de las llantas.</strong> Hágalo una vez al mes y antes de un viaje largo.',
    '<strong>No deje pasar los avisos del tablero.</strong> Una luz encendida revisada a tiempo suele costar menos que la avería.',
    '<strong>Guarde las facturas y el registro de servicios.</strong> Un historial completo respalda la garantía y el precio de reventa.')]),
8516:('¿Cómo elegir el mejor seguro para tu auto nuevo?',[
 h(2,'Qué es el deducible y cómo cambia lo que usted paga'),
 p('El deducible es la parte del daño que paga usted antes de que responda la aseguradora. Por ejemplo, con un deducible del 10 % y un daño de 2.000 dólares, usted pone 200 y el seguro cubre el resto.'),
 ul('<strong>Deducible bajo:</strong> la póliza cuesta más cada año, pero un choque le sale menos.',
    '<strong>Deducible alto:</strong> la póliza cuesta menos, pero necesita tener ese dinero a la mano si algo pasa.'),
 p('Entre el seguro a terceros y el de todo riesgo existe uno intermedio, la cobertura limitada: suele responder por robo total, pérdida total por accidente e incendio, pero no por los daños menores. Antes de firmar pregunte por cada exclusión, si incluye asistencia en la vía y si entregan un auto de reemplazo.')]),
9396:('¿Por qué elegir el Chery Arrizo 5 Pro Max 2025 en Ecuador?',[
 h(2,'Garantía, financiamiento y servicio del Arrizo 5 Pro Max'),
 p(f'Además del precio, pregunte por tres cosas antes de decidir: qué respalda la marca, cómo se paga y dónde se le hace el servicio. Las condiciones de la cobertura están explicadas en <a href="{S}/chery/garantia-chery-ecuador-cobertura/">garantía Chery en Ecuador</a>.'),
 ul('<strong>Garantía:</strong> se conserva con los mantenimientos a tiempo en taller autorizado. Pida por escrito el plazo que aplica a la versión que compra.',
    '<strong>Financiamiento:</strong> puede comprarlo a crédito y entregar su auto usado como parte de pago.',
    '<strong>Servicio:</strong> el mantenimiento y los repuestos originales los atiende Comercial Hidrobo, concesionario de la marca.')]),
9687:('El impacto del kilometraje y uso diario',[
 h(2,'¿Y las marcas chinas? Qué mirar antes de comprar pensando en revender'),
 p('Hace algunos años una marca china se depreciaba más rápido. Modelos como el Tiggo y el Arrizo de Chery han ganado confianza en el mercado de usados, aunque Toyota, Nissan y Mazda siguen siendo las más buscadas. Para cualquier marca, estos cuatro puntos pesan al vender:'),
 ul('<strong>Garantía vigente:</strong> un auto que todavía la tiene se vende más rápido, porque el comprador asume menos riesgo.',
    '<strong>Repuestos y taller cerca:</strong> si el comprador sabe dónde darle servicio, paga con más tranquilidad.',
    '<strong>Historial completo:</strong> los mantenimientos con factura valen más que la palabra del vendedor.',
    '<strong>Estado a la vista:</strong> pintura original, tapicería limpia y sin golpes.')]),
8282:('¿Cómo hacer un reclamo bajo la garantía de fábrica?',[
 h(2,'Qué puede hacerle perder la garantía de fábrica'),
 p('La garantía es un compromiso del fabricante: repara sin costo las fallas de fabricación o ensamblaje durante un tiempo o un kilometraje determinado, lo que se cumpla primero. A cambio, el dueño tiene que cumplir algunas condiciones. Estas son las causas más comunes por las que se pierde:'),
 ul('Saltarse o atrasar los mantenimientos, o hacerlos fuera de un taller autorizado.',
    'Instalar piezas que no son originales o modificar el vehículo sin autorización.',
    'Usarlo en competencias o con sobrecarga.',
    'No tener los comprobantes de los servicios realizados.'),
 p('El plazo cambia según la marca, el modelo y hasta la versión. Pida que se lo entreguen por escrito al comprar y guárdelo con el manual. Un auto con garantía vigente también se vende mejor.')]),
8509:('¿Por qué elegir un crédito vehicular a través de Comercial Hidrobo?',[
 h(2,'Cuánto termina pagando: el plazo importa más que la cuota'),
 p('Alargar el plazo baja la cuota de cada mes, pero sube el total, porque usted paga intereses durante más tiempo. Antes de firmar pregunte cuánto habrá pagado por el auto al final del crédito.'),
 tabla(('Plazo','Cuota mensual','Total pagado'),('Corto (24 meses)','Más alta','Menos intereses'),('Medio (36 a 48 meses)','Media','Punto intermedio'),('Largo (60 meses o más)','Más baja','Más intereses')),
 p('Una regla sana es elegir el plazo más corto que pueda sostener sin ahogarse. Si la cuota se lleva más del 30 % de sus ingresos, o si la entrada lo deja sin ahorros, conviene esperar y juntar un poco más.'),
 h(2,'¿Banco, cooperativa o crédito en el concesionario?'),
 ul('<strong>Banco:</strong> suele ofrecer mejores condiciones a quien tiene buen historial, con un trámite más largo.',
    '<strong>Cooperativa:</strong> puede dar una tasa competitiva; revise los requisitos para socios.',
    '<strong>Concesionario:</strong> el trámite se hace donde compra el auto, normalmente con una entidad aliada, y suele ser más rápido.'),
 p('Compare las ofertas con el mismo monto y el mismo plazo, y pida el cuadro completo: entrada, número de cuotas, total a pagar, comisiones y seguro.'),
 h(2,'Documentos para pedir el crédito'),
 ul('Cédula y papeleta de votación.','Comprobante de ingresos: rol de pagos si trabaja en relación de dependencia, o declaraciones y facturas si es independiente.','RUC al día, si tiene negocio propio.','Planilla de un servicio básico reciente.'),
 p('El seguro es un costo que muchos olvidan. Casi todos los créditos lo exigen mientras dura la deuda: pregunte si va incluido en la cuota, qué cubre y si puede elegir la aseguradora.')]),
}
