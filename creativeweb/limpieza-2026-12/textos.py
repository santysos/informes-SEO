"""Textos nuevos (borrador). Formato corto que preparar.py convierte a bloques de WordPress."""
B='https://www.creativeweb.com.ec'
SERV=f'{B}/servicios/correos-corporativos-empresariales/'
WA='https://wa.me/593999174980?text='
GUIA_ID, NOMBRES_ID, SERV_ID = 2750, 2781, 931

GUIA=dict(
 title='Qué es un correo corporativo: ejemplos, ventajas y precio en Ecuador',
 yoast_title='Qué es un correo corporativo: ejemplos y precio en Ecuador',
 yoast_desc='Es un correo con el nombre de tu empresa, como ventas@tuempresa.com. Mira en qué se diferencia de Gmail, cuánto cuesta al año y cuándo no te hace falta.',
 cuerpo=[
('p','Un correo corporativo es una dirección que termina en el nombre de tu empresa, y no en el de un proveedor gratuito: <strong>ventas@tuempresa.com</strong> en lugar de tuempresa.ventas@gmail.com. Lo que va después de la arroba se llama dominio, y es tuyo mientras lo renueves.'),
('p','Se usa igual que cualquier correo. Lo abres en el celular, en Gmail, en Outlook o en el navegador. Lo que cambia es quién manda sobre la cuenta: la empresa, y no la persona que la abrió.'),
('h2','Ejemplos de correos corporativos'),
('p','Hay dos tipos, y casi todas las empresas terminan usando ambos:'),
('ul',['<strong>Con el nombre de una persona:</strong> maria.perez@tuempresa.com. Para quien trata con clientes, firma documentos o responde a su nombre.',
 '<strong>Con el nombre de un área:</strong> ventas@, info@, contabilidad@ o soporte@tuempresa.com. Sigue funcionando aunque cambie quien lo atiende.']),
('p',f'Si estás por crear los tuyos, en <a href="{B}/como-elegir-el-nombre-perfecto-para-tu-correo-corporativo/">esta guía de nombres para correos corporativos</a> hay ejemplos por área y por tipo de negocio.'),
('h2','Correo corporativo o correo personal: en qué se diferencian'),
('table',['','Correo gratuito','Correo corporativo'],[
 ['Dirección','tuempresa.ventas@gmail.com','ventas@tuempresa.com'],
 ['Dueño de la cuenta','La persona que la creó','La empresa'],
 ['Si alguien renuncia','Puede irse con los mensajes y los contactos','Cambias la clave y la cuenta se queda'],
 ['Cuentas por área','Hay que abrir una por una, con un teléfono de respaldo','Las creas tú desde un solo panel'],
 ['Si algo falla','Un formulario de ayuda','Con nosotros, una persona por WhatsApp'],
 ['Costo','Gratis','Desde $59,99 + IVA al año, si ya tienes dominio']]),
('p','La fila que más pesa es la segunda. Mientras nadie se va, las dos opciones parecen iguales. El día que sale el vendedor que llevaba tres años escribiendo desde su Gmail, descubres que las cotizaciones, los acuerdos y los números de los clientes estaban en una cuenta que no es tuya.'),
('h2','Qué ganas al usar el dominio de tu empresa'),
('h3','Tu cotización no empieza en desventaja'),
('p','Imagina a una hostería en Otavalo que recibe dos propuestas para el mismo trabajo. Una llega desde gerencia@empresa.com y la otra desde una cuenta gratuita con números al final. Puede que el precio sea el mismo, pero la segunda tiene que explicar quién es antes de hablar de nada.'),
('h3','El correo también te presenta'),
('p','Quien recibe tu mensaje ve el nombre de tu negocio y sabe qué página visitar. Con una cuenta gratuita, cada correo que envías le hace publicidad al proveedor.'),
('h3','Cada quien tiene su cuenta'),
('p','Cuando cinco personas comparten una sola clave, nadie sabe quién contestó, quién borró ni quién prometió el descuento. Con una cuenta por persona y otra por área, eso queda claro, también dentro del equipo.'),
('h3','Es más difícil que te suplanten'),
('p','Si tus clientes saben que siempre escribes desde @tuempresa.com, un mensaje que llega desde otra dirección pidiendo un depósito llama la atención. No evita todos los engaños. Si el correo mueve pagos en tu negocio, revisa también <a href="'+B+'/correo-empresarial-buenas-practicas-para-proteger-tu-informacion/">cómo proteger tu correo de empresa</a>.'),
('quote','La UAFE no acepta cualquier correo de empresa para registrar al oficial de cumplimiento: pide uno con su nombre y apellido, y rechaza los de área, como cumplimiento@ o gerencia@.'),
('p',f'Es un buen ejemplo de que el correo ya no es solo imagen. Si tu negocio tiene que registrarse, el detalle está en <a href="{B}/que-correo-pide-la-uafe/">qué correo pide la UAFE</a>.'),
('h2','Cuánto cuesta un correo corporativo en Ecuador'),
('p','Pagas dos cosas, una vez al año: el dominio y el plan donde viven las cuentas. Estos son nuestros precios, sin IVA:'),
('table',['Plan anual','Cuentas de correo','Plan','Con dominio .com ($21,99)'],[
 ['Inicial','10','$59,99','$81,98'],['Webmaster','20','$83,88','$105,87'],['Pymes','Sin límite','$95,88','$117,87']]),
('p','En los tres planes nosotros creamos la primera cuenta contigo y la dejamos funcionando en tu celular y tu computadora. Si el dominio que quieres termina en .ec o .com.ec, cuesta $48,99 + IVA al año en lugar de $21,99.'),
('h2','Cuándo no te hace falta'),
('p','Si vendes por tu cuenta, cierras todo por WhatsApp y nadie te ha pedido un correo, puedes esperar. Tampoco corre prisa si todavía no decides el nombre del negocio: cambiar de dominio después significa avisar a todos tus contactos.'),
('p','En cambio, conviene hacerlo ya si envías cotizaciones a empresas, si más de una persona responde mensajes o si una entidad te exige un correo con el nombre de tu negocio.'),
('h2','Cómo tener el tuyo, paso a paso'),
('ol',['<strong>Elige el dominio.</strong> Corto, fácil de dictar por teléfono y sin guiones. Puedes <a href="'+B+'/servicios/comprar-dominio-ecuador/">buscar si está libre</a>.',
 '<strong>Haz la lista de cuentas.</strong> Una por persona que escriba hacia afuera y una por área. Para cinco personas suelen salir entre ocho y diez.',
 '<strong>Elige el plan</strong> según esa lista.',
 '<strong>Trae tus correos anteriores</strong>, si los tienes. Los copiamos antes de apagar la cuenta vieja.',
 '<strong>Configúralo en tus equipos.</strong> Lo hacemos contigo. Si prefieres hacerlo solo, tienes la guía para <a href="'+B+'/configurar-cuenta-correo-corporativo-gmail/">usarlo desde Gmail</a> y la del <a href="'+B+'/pasos-para-configurar-correos-corporativos-en-dispositivos-moviles/">celular</a>.']),
('h2','Preguntas frecuentes'),
('h3','¿Correo corporativo, empresarial e institucional son lo mismo?'),
('p','En la práctica sí: los tres llevan el dominio de la organización. «Institucional» se usa más en entidades públicas, colegios y trámites, y «corporativo» o «empresarial» en negocios.'),
('h3','¿Puedo tener un correo corporativo sin página web?'),
('p','Sí. Solo necesitas el dominio y el plan. Si más adelante quieres la página, usas el mismo dominio y los correos siguen igual.'),
('h3','¿Puedo leerlo desde Gmail?'),
('p','Sí. La cuenta se agrega a la aplicación de Gmail y la ves junto a las demás. Al responder, eliges desde qué dirección sale el mensaje.'),
('h3','¿En cuánto tiempo queda listo?'),
('p','Si ya tienes el dominio, el mismo día. Si hay que registrarlo o traerlo de otro proveedor, entre uno y tres días hábiles.'),
('p',f'¿Quieres que lo dejemos funcionando? Mira los <a href="{SERV}">correos corporativos para empresas en Ecuador</a> o <a href="{WA}Hola%2C%20vengo%20del%20art%C3%ADculo%20sobre%20correo%20corporativo%20y%20quiero%20uno%20para%20mi%20empresa">escríbenos por WhatsApp</a> con el nombre de tu empresa y cuántas cuentas necesitas.'),
])

NOMBRES=dict(
 title='Nombres para correos corporativos: ejemplos por área, cargo y negocio',
 yoast_title='Nombres para correos corporativos: ejemplos por área y cargo',
 yoast_desc='Ejemplos de correos de empresas para copiar: ventas, contabilidad, gerencia, tiendas, consultorios y hosterías. Con el formato que conviene y el que no.',
 cuerpo=[
('p','Para una persona, usa <strong>nombre.apellido@tuempresa.com</strong>. Para un área, usa una sola palabra que diga qué hace: <strong>ventas@</strong>, <strong>contabilidad@</strong>, <strong>soporte@</strong>. Con esas dos reglas resuelves casi todos los casos.'),
('p','Vale la pena decidirlo con calma, porque la dirección termina impresa en tarjetas, facturas y letreros. Abajo tienes ejemplos para copiar y los errores que más cuesta corregir después.'),
('h2','Ejemplos de correos corporativos por área'),
('table',['Para qué','Ejemplo','Quién lo revisa'],[
 ['Contacto general','info@tuempresa.com','Recepción o administración'],
 ['Ventas y cotizaciones','ventas@tuempresa.com','Equipo comercial'],
 ['Facturas y pagos','contabilidad@tuempresa.com','Contador o asistente'],
 ['Cobros','cobranzas@tuempresa.com','Administración'],
 ['Ayuda después de la venta','soporte@tuempresa.com','Servicio al cliente'],
 ['Compras a proveedores','compras@tuempresa.com','Bodega o administración'],
 ['Hojas de vida','empleo@tuempresa.com','Talento humano'],
 ['Pedidos de la tienda en línea','pedidos@tuempresa.com','Despacho']]),
('p','No abras las ocho el primer día. Empieza con las que alguien va a revisar a diario: una dirección publicada que nadie lee da peor imagen que no tenerla.'),
('h2','Ejemplos con nombre y apellido'),
('p','El formato importa menos que usar siempre el mismo. Estas son las opciones para una persona que se llama María José Pérez:'),
('table',['Formato','Ejemplo','Cuándo sirve'],[
 ['Nombre y apellido','maria.perez@tuempresa.com','Casi siempre. Es claro y alcanza aunque el equipo crezca'],
 ['Solo nombre','maria@tuempresa.com','Equipos pequeños, hasta que entra otra María'],
 ['Inicial y apellido','mperez@tuempresa.com','Equipos grandes. Cuesta más dictarlo por teléfono'],
 ['Solo iniciales','mjp@tuempresa.com','Mejor evitarlo: nadie lo recuerda']]),
('p','Si dos personas se llaman igual, agrega el segundo nombre o el segundo apellido. Un número al final, como maria.perez2@, hace que los mensajes terminen llegando a la otra persona.'),
('quote','Si el correo es para registrar al oficial de cumplimiento en la UAFE, tiene que llevar su nombre y apellido. Las direcciones de área, como cumplimiento@ o gerencia@, las rechazan.'),
('p',f'En ese caso revisa antes <a href="{B}/que-correo-pide-la-uafe/">qué correo pide la UAFE</a>, para no repetir el trámite.'),
('h2','Ideas según tu tipo de negocio'),
('ul',['<strong>Tienda o almacén:</strong> ventas@, pedidos@, cambios@.',
 '<strong>Consultorio o clínica:</strong> citas@, resultados@, administracion@.',
 '<strong>Hostería o restaurante</strong>, en Otavalo, Cotacachi o donde estés: reservas@, eventos@, hola@.',
 '<strong>Estudio contable o jurídico:</strong> el nombre de cada profesional, más recepcion@.',
 '<strong>Taller o servicio técnico:</strong> citas@, repuestos@, garantias@.',
 '<strong>Taller artesanal que exporta:</strong> orders@ o sales@, si tus clientes escriben en inglés.']),
('p','Si tu marca es cercana, hola@ funciona tan bien como info@. Lo que no conviene es inventar una palabra que el cliente tenga que preguntar.'),
('h2','Errores que cuesta corregir después'),
('ul',['<strong>Tildes y eñes.</strong> Escribe munoz@ y no muñoz@: muchos formularios no las aceptan.',
 '<strong>Guiones bajos y números.</strong> Por teléfono se entienden mal.',
 '<strong>Abreviaturas internas.</strong> «mktg@» la entiende tu equipo, no tu cliente. Usa marketing@.',
 '<strong>Poner el nombre de una persona en el letrero.</strong> Cuando esa persona sale, el letrero queda mal. Ahí va info@ o ventas@.',
 '<strong>Una sola cuenta para todos.</strong> Es cómodo hasta que hay que saber quién respondió.']),
('h2','Antes de crear las cuentas, revisa el dominio'),
('p',f'Lo que va después de la arroba pesa más que lo que va antes. Busca un nombre corto, sin guiones, que puedas dictar una sola vez. <a href="{B}/como-verificar-si-un-dominio-esta-disponible-consejos-y-herramientas/">Aquí explicamos cómo saber si está disponible</a>.'),
('p','Si el .com está ocupado, en Ecuador suele convenir más el .ec o el .com.ec que un .net: tus clientes los reconocen y es menos probable que escriban mal la dirección.'),
('h2','Preguntas frecuentes'),
('h3','¿Cuántas cuentas necesito?'),
('p','Cuenta las personas que escriben hacia afuera y súmales las áreas. Una empresa de cinco personas suele necesitar entre ocho y diez.'),
('h3','¿Puedo cambiar el nombre de una cuenta después?'),
('p','Sí. Se crea la nueva y se deja la anterior reenviando los mensajes, para que no se pierda nada mientras avisas a tus contactos.'),
('h3','¿Dos direcciones pueden llegar a la misma bandeja?'),
('p','Sí. Puedes publicar ventas@ e info@ y recibir todo en un solo lugar, sin pagar otra cuenta.'),
('h3','¿Uso info@ o contacto@?'),
('p','Cualquiera de las dos. Elige una y ponla igual en la página, en Google y en las facturas.'),
('p',f'Cuando tengas la lista, nosotros creamos las cuentas contigo: mira los <a href="{SERV}">correos corporativos para empresas</a> o <a href="{WA}Hola%2C%20vengo%20del%20art%C3%ADculo%20de%20nombres%20para%20correos%20y%20quiero%20crear%20los%20de%20mi%20empresa">envíanos la lista por WhatsApp</a>.'),
])

# Página de servicio: cambios puntuales, el resto del texto se queda igual
SERVICIO=dict(
 yoast_title='Correos corporativos para empresas en Ecuador, con soporte',
 yoast_desc='Correos con el nombre de tu empresa desde $81,98 + IVA al año, dominio .com incluido. Los dejamos funcionando contigo y te atendemos por WhatsApp.',
 antetitulo='correo con el nombre de tu empresa',
 h1='correos corporativos <span class="l2">para empresas en Ecuador</span>',
 precio='''
<h2>Cuánto cuesta un correo corporativo en Ecuador</h2>
<p>Pagas dos cosas, una vez al año: el dominio, que es lo que va después de la arroba, y el plan
donde viven tus cuentas. Con un dominio .com ($21,99) queda así, más IVA:</p>
<ul>
<li><strong>Inicial, hasta 10 correos:</strong> $81,98 al año ($59,99 si ya tienes dominio).</li>
<li><strong>Webmaster, hasta 20 correos:</strong> $105,87 al año ($83,88 si ya tienes dominio).</li>
<li><strong>Pymes, correos sin límite:</strong> $117,87 al año ($95,88 si ya tienes dominio).</li>
</ul>
<p>Si prefieres un dominio .ec o .com.ec, cuesta $48,99 + IVA al año en lugar de $21,99.</p>
''',
 faq=[('¿Qué es un correo corporativo?','Es una dirección que termina en el nombre de tu empresa, como ventas@tuempresa.com, en lugar de una cuenta gratuita. La cuenta es de la empresa y no de la persona que la usa.'),
      ('¿Cuánto cuesta al año?','Desde $81,98 + IVA con el dominio .com incluido y hasta 10 correos. Si ya tienes dominio, desde $59,99 + IVA.')],
 guias='''
<h2>Guías para elegir y configurar tu correo</h2>
<ul>
<li><a href="/que-es-un-correo-corporativo-y-como-impacta-en-la-imagen-de-tu-empresa/">Qué es un correo corporativo: ejemplos, ventajas y precio</a></li>
<li><a href="/como-elegir-el-nombre-perfecto-para-tu-correo-corporativo/">Nombres para correos corporativos: ejemplos por área y cargo</a></li>
<li><a href="/configurar-cuenta-correo-corporativo-gmail/">Cómo usar tu correo corporativo desde Gmail</a></li>
<li><a href="/pasos-para-configurar-correos-corporativos-en-dispositivos-moviles/">Cómo configurarlo en el celular</a></li>
<li><a href="/correo-empresarial-buenas-practicas-para-proteger-tu-informacion/">Cómo proteger el correo de tu empresa</a></li>
</ul>
''')

ABSORBER={2730:GUIA_ID,2726:GUIA_ID,2742:GUIA_ID,2772:GUIA_ID,2745:GUIA_ID,2685:SERV_ID,2776:SERV_ID}

S=dict(correo=(SERV,'Correos corporativos para empresas en Ecuador'),
 dominio=(B+'/servicios/comprar-dominio-ecuador/','Compra tu dominio .com o .ec'),
 web=(B+'/servicios/paginas-web/','Páginas web para negocios en Ecuador'),
 tienda=(B+'/servicios/tiendas-online-ecuador/','Tiendas en línea en Ecuador'),
 hosting=(B+'/servicios/hosting-web-ecuador/','Planes de hosting en Ecuador'),
 seo=(B+'/servicios/seo-posicionamiento-web/','Posicionamiento en Google para tu negocio'))
# id: ([tres artículos], página que vende)
REL={
 2750:([2781,1014,2763],'correo'), 2781:([2750,3246,1014],'correo'), 2763:([2750,3539,3518],'correo'),
 1014:([2758,2750,1646],'correo'), 2758:([1014,1959,1872],'correo'), 1872:([1014,1959,1047],'correo'),
 1959:([2758,1014,1646],'correo'), 1047:([1872,2758,1014],'correo'), 1646:([1014,2763,3492],'correo'),
 3165:([3331,3246,3159],'dominio'), 3246:([3331,3238,2781],'dominio'), 3159:([3211,3246,3165],'dominio'),
 3211:([3159,3507,3238],'hosting'), 3331:([3246,3238,3165],'dominio'), 3238:([3346,2781,3353],'dominio'),
 3346:([3353,3368,3478],'web'), 3353:([3346,3368,3478],'web'), 3368:([3346,2600,3353],'tienda'),
 3094:([3346,3353,3587],'web'), 3107:([3094,3573,3578],'web'), 3573:([3559,3591,3578],'web'),
 3578:([3094,3107,2600],'web'), 3587:([3094,2980,3411],'web'), 2600:([3368,3346,3533],'tienda'),
 3591:([3346,3411,3368],'web'), 3466:([3411,3565,3456],'seo'), 3478:([3353,3346,3411],'web'),
 3507:([3501,3492,3211],'hosting'), 3501:([3526,3507,3518],'hosting'), 3492:([3533,3518,3507],'hosting'),
 3518:([3526,3492,3533],'hosting'), 3526:([3518,3539,3501],'hosting'), 3533:([3492,3539,1570],'hosting'),
 3539:([2763,3526,3533],'hosting'), 2980:([3094,3507,3587],'seo'), 1570:([3533,3507,2980],'hosting'),
 3411:([3554,3565,3466],'seo'), 3554:([3411,3559,1548],'seo'), 3565:([3411,3466,1548],'seo'),
 3456:([3466,3559,2750],'seo'), 3559:([3554,3591,3573],'web'), 1548:([3565,2980,3466],'seo')}
# La serie de la UAFE: solo sumar los dos artículos que Google no conoce. 4098 no se toca; 4094 después del 25-dic.
SERIE={4095:[4132,4134],4096:[4132,4134],4097:[4132,4134],4099:[4132,4134],4132:[4134]}
NOMBRE={4132:'Certificado de cumplimiento UAFE si firmaste un contrato con el Estado',4134:'Usuario de SISLAFT: cómo obtenerlo y cómo recuperarlo',
 2750:'Qué es un correo corporativo: ejemplos, ventajas y precio',2781:'Nombres para correos corporativos: ejemplos por área y cargo',
 3165:'Qué significa .com y otras extensiones de dominio',1872:'Cómo configurar tu correo en un celular Android',
 1959:'Cómo configurar tu correo en un iPhone',3331:'Dominio .com en Ecuador: por qué conviene a tu negocio',
 1570:'Cómo corregir el error de tiempo de ejecución en WordPress',3107:'Tendencias del desarrollo web',
 2600:'Cómo agregar un producto en WooCommerce',3238:'Qué hacer después de comprar un dominio'}
