#!/usr/bin/env python3
"""Lote A del mes 3 (enero 2027) de Multitecnología VYV: n = 1, 5, 9, 13, 17.
Escribe specs/NN-slug.json. Validar con: python3 publish_batch.py --validate"""
import json, os

AQUI = os.path.dirname(os.path.abspath(__file__))
B = "https://multitecnologiavyv.com"


def a(path, texto):
    return f'<a href="{B}{path}">{texto}</a>'


# Posts ya publicados (enlaces.json → posts)
P_DELTA_HIST = "/marcas-y-comparativas/deltatech-marca-historia/"
P_DELTA_NOMBRE = "/marcas-y-comparativas/delta-ahora-es-deltatech/"
P_CUENTA = "/compras-al-por-mayor/cuenta-comercial-precios-distribuidor/"
P_ENVIOS = "/compras-al-por-mayor/tecnologia-por-mayor-envios-ecuador/"
P_ACCESO = "/redes-y-seguridad/control-de-acceso-oficinas/"
P_POE = "/redes-y-seguridad/switch-poe-camaras-ip/"
P_IPVSANA = "/redes-y-seguridad/camaras-ip-vs-analogas/"
P_MEJORES_CAM = "/marcas-y-comparativas/mejores-camaras-de-seguridad-ecuador/"
P_CANDADO = "/componentes-y-accesorios/candado-para-laptop-clave-llave-ranura/"
P_BASE = "/componentes-y-accesorios/base-de-enfriamiento-laptop/"
P_HDMI_LAN = "/redes-y-seguridad/adaptador-hdmi-lan-extensor-hdmi/"
P_UPS = "/marcas-y-comparativas/comparativa-ups-aplus-forza-cdp-powest/"
P_RAM = "/componentes-y-accesorios/memoria-ram-ddr4-ddr5-ssd/"
P_SERVICIO = "/compras-al-por-mayor/como-abrir-servicio-tecnico-laptops/"
P_REGALOS = "/compras-al-por-mayor/regalos-corporativos-audifonos-parlantes/"

TIANDY_PARTNER = "https://es.tiandy.com/projects/multitecnolog%C3%8Da/5375.html"
TIANDY_SA = "https://es.tiandy.com/projects/south-america/"
TIANDY_ABOUT = "https://es.tiandy.com/aboutus.html"

SPECS = []

# ─────────────────────────────────────────────────────────────── n = 1
SPECS.append({
    "n": 1,
    "slug": "importador-mayorista-tecnologia-ecuador-15-anos",
    "title": "Importador mayorista de tecnología en Ecuador: 15 años",
    "focus_kw": "importador mayorista de tecnología Ecuador",
    "meta_desc": "De recorrer el país con una maleta en 2011 a importar contenedores, crear Deltatech y sumar seguridad con Tiandy y Control iD: la historia año por año.",
    "excerpt": "Quince años de Multitecnología VYV contados año por año: primeras importaciones, Deltatech, ferias, bodega propia y la nueva línea de seguridad de 2026.",
    "category": "Compras al por mayor",
    "tags": ["Multitecnología VYV", "importador de tecnología", "mayorista Quito", "15 años", "Deltatech"],
    "featured": {
        "file": "img/vyv-15-anos-importador-tecnologia.webp",
        "alt": "Celebración de los 15 años de Multitecnología VYV, importador mayorista de tecnología en Quito, con pastel y fondo de marca",
    },
    "inline_image": {
        "file": "img/vyv-15-anos-historia-linea-tiempo.webp",
        "alt": "Panel Nuestra Historia con la línea de tiempo de Multitecnología VYV de 2011 a 2026",
        "after_section": 3,
    },
    "intro_html": (
        "<p>Si compras repuestos, cables o cámaras para tu negocio, te conviene saber de dónde viene lo que vendes "
        "y quién responde cuando algo falla. Detrás de cada caja que llega a una tienda de Cuenca o a un taller de "
        "Manta hay una cadena: fábrica, importador, mayorista y, al final, tú.</p>"
        "<p>Multitecnología VYV ocupa los dos eslabones del medio desde hace 15 años. Este artículo cuenta esa historia "
        "con los hitos del panel «Nuestra Historia» que la empresa presentó en su aniversario, y explica qué cambió en "
        "cada etapa para quien compra al por mayor.</p>"
    ),
    "sections": [
        {
            "h2": "Quién es Multitecnología VYV: un importador mayorista de tecnología con sede en Quito",
            "html": (
                "<p><strong>Multitecnología VYV es un importador y mayorista de tecnología que empezó en 2011 en Quito y "
                "hoy despacha a todo Ecuador.</strong> Trae accesorios de computación, repuestos de laptop, redes y, desde "
                "2026, equipos de seguridad. Le vende a técnicos de reparación, tiendas de computación y celulares, "
                "instaladores de redes y cámaras, y empresas que compran para su propio uso.</p>"
                "<p>La oficina está en José de Armero y El Oro, en Quito. La venta es B2B: los precios de distribuidor se "
                "ven con una cuenta comercial, porque están pensados para quien revende o instala.</p>"
            ),
        },
        {
            "h2": "2011 y 2012: una maleta, el país y los primeros contenedores",
            "html": (
                "<p>El panel del aniversario abre con una frase de Viviana Celi: «Tomé una maleta, la llené de sueños, "
                "esperanza y salí a recorrer el país». Así empezó la empresa en 2011: recorriendo el país, antes de tener "
                "oficinas o bodega.</p>"
                "<p>Un año después, en 2012, llegaron las primeras importaciones en contenedor. Ese paso es el que separa a "
                "un revendedor de un importador: comprar directo afuera significa elegir el producto en origen, negociar "
                "volumen y responder por la garantía sin depender de otro intermediario dentro del país.</p>"
            ),
        },
        {
            "h2": "2013 a 2015: nace Deltatech y llegan las primeras marcas internacionales",
            "html": (
                "<p>En 2013 nació Deltatech, la marca propia de cables, adaptadores y accesorios que muchos técnicos todavía "
                "recuerdan como Delta. La historia de ese nombre está en "
                + a(P_DELTA_NOMBRE, "Delta ahora es Deltatech") + " y la de la marca en "
                + a(P_DELTA_HIST, "la historia de Deltatech") + ".</p>"
                "<p>En 2014 la empresa empezó a ir a ferias internacionales y a distribuir sus primeras marcas de afuera: "
                "LB-Link, con routers y adaptadores de red, y AMPXL, con cable UTP. En 2015, según el mismo panel, el "
                "mercado empezó a abastecerse de esos accesorios y a validar su calidad y su precio accesible.</p>"
            ),
        },
        {
            "h2": "La línea de tiempo completa y qué cambió para quien compra",
            "html": (
                "<table><thead><tr><th>Año</th><th>Hito</th><th>Qué cambió para el cliente mayorista</th></tr></thead><tbody>"
                "<tr><td>2011</td><td>Inicio de la empresa</td><td>Atención directa, visita por visita</td></tr>"
                "<tr><td>2012</td><td>Primeras importaciones en contenedor</td><td>Producto comprado en origen</td></tr>"
                "<tr><td>2013</td><td>Nace Deltatech</td><td>Una marca propia con respaldo en Quito</td></tr>"
                "<tr><td>2014</td><td>Ferias internacionales; LB-Link y AMPXL</td><td>Redes y cableado en el mismo pedido</td></tr>"
                "<tr><td>2015</td><td>El mercado adopta los accesorios</td><td>Más rotación en tiendas de todo el país</td></tr>"
                "<tr><td>2019</td><td>Inauguración de oficinas</td><td>Un lugar fijo para retirar y hacer garantías</td></tr>"
                "<tr><td>2020</td><td>Pandemia</td><td>Continuidad del abastecimiento</td></tr>"
                "<tr><td>2022</td><td>Bodega</td><td>Más stock disponible en el país</td></tr>"
                "<tr><td>2024</td><td>20 colaboradores</td><td>Asesores y bodega con más manos</td></tr>"
                "<tr><td>2026</td><td>Línea de seguridad: Tiandy y Control iD</td><td>Cámaras, grabadores y control de acceso</td></tr>"
                "</tbody></table>"
                "<p>Los hitos y los años salen del panel de la empresa; la tercera columna es nuestra lectura de lo que cada "
                "paso significa para un comprador.</p>"
            ),
        },
        {
            "h2": "2019 a 2024: oficinas, pandemia, bodega y un equipo de 20 personas",
            "html": (
                "<p>La inauguración de oficinas en 2019 le dio a los clientes un punto fijo en Quito. Al año siguiente llegó "
                "la pandemia, y el panel la resume con una línea: «la resiliencia ha sido esencial en este camino».</p>"
                "<p>En 2022 se sumó la bodega, y en 2024 el equipo llegó a 20 colaboradores. Para ti eso se traduce en algo "
                "concreto: más referencias en stock y alguien que contesta cuando preguntas si una batería o un teclado es "
                "compatible con el equipo de tu cliente.</p>"
            ),
        },
        {
            "h2": "2026: la línea de seguridad con Tiandy y Control iD",
            "html": (
                "<p>El último hito del panel es una línea nueva: seguridad. Multitecnología VYV sumó las cámaras IP y "
                "grabadores " + a("/marca/tiandy/", "Tiandy") + " y los equipos de control de acceso "
                + a("/marca/control-id/", "Control iD") + ". En el sitio oficial de Tiandy, Multitecnología figura entre "
                "sus partners de Ecuador, con la dirección de Quito.</p>"
                "<p>Para el instalador, el cambio práctico es armar un proyecto completo con un solo proveedor: cámaras, "
                "grabador, switch PoE, cable UTP y el lector biométrico de la puerta. Si te interesa esa parte, empieza por "
                "la guía de " + a(P_ACCESO, "control de acceso para oficinas") + ".</p>"
                "<p>La visión que cierra el panel es la de «ser el socio estratégico que impulsa el crecimiento de nuestros "
                "clientes». En la práctica, eso se mide en algo simple: que tu pedido llegue completo y que la garantía se "
                "resuelva sin vueltas.</p>"
            ),
        },
        {
            "h2": "Qué trae hoy el importador: las cinco líneas del catálogo",
            "html": (
                "<ul><li><strong>Repuestos de laptop:</strong> baterías, cargadores, teclados, pantallas, ventiladores y pines "
                "de carga, buscados por número de parte en " + a("/categoria-producto/repuestos-laptop/", "repuestos de laptop") + ".</li>"
                "<li><strong>Accesorios de computación:</strong> cables, convertidores, estuches, bases y hubs, buena parte con marca Deltatech.</li>"
                "<li><strong>Redes:</strong> routers LB-Link, switches, cable UTP AMPXL y herramientas de cableado.</li>"
                "<li><strong>Energía y almacenamiento:</strong> UPS y baterías APlus, SSD y memorias Kingspec.</li>"
                "<li><strong>Seguridad:</strong> cámaras y grabadores Tiandy, y control de acceso Control iD.</li></ul>"
                "<p>Cada línea se sumó en una etapa distinta de la historia, y por eso conviven repuestos de hace años con equipos de 2026.</p>"
            ),
        },
        {
            "h2": "Cómo comprarle a un importador mayorista desde cualquier ciudad",
            "html": (
                "<ol><li><strong>Abre tu cuenta comercial</strong> para ver los precios de distribuidor. Te explicamos el "
                "proceso en " + a(P_CUENTA, "cómo crear tu cuenta comercial") + ".</li>"
                "<li><strong>Identifica cada pieza por número de parte</strong> y manda foto si tienes dudas.</li>"
                "<li><strong>Junta varias reparaciones o ventas en un solo pedido</strong> para que el flete pese menos por unidad.</li>"
                "<li><strong>Confirma el flete con tu asesor</strong> antes de pagar. Los detalles están en "
                + a(P_ENVIOS, "envíos de tecnología al por mayor") + ".</li>"
                "<li><strong>Guarda la factura y el empaque</strong> hasta probar el producto con tu cliente.</li></ol>"
                "<p>Con ese orden, una tienda de Loja o un técnico de Puyo compra igual que uno que está a diez cuadras de la oficina.</p>"
            ),
        },
        {
            "h2": "Cuándo NO te conviene comprarle a un importador mayorista",
            "html": (
                "<ul><li><strong>Si necesitas una sola unidad para tu casa:</strong> la cuenta comercial está pensada para "
                "negocios que compran seguido.</li>"
                "<li><strong>Si la marca que te piden no está en el catálogo:</strong> por ejemplo, un proyecto que exige "
                "Hikvision o Dahua. Ahí busca al representante de esa marca.</li>"
                "<li><strong>Si el cliente espera la pieza en una hora y estás lejos de Quito:</strong> un proveedor de tu "
                "ciudad con stock gana por tiempo, aunque pagues más.</li></ul>"
            ),
        },
    ],
    "products": [9861, 11562, 7947, 12850, 9468, 7655],
    "cta_mid": {
        "title": "¿Quieres comprar directo al importador?",
        "text": "Cuéntanos qué vende tu negocio y te mostramos las líneas que más rotan.",
        "wa_text": "Hola, vengo del artículo de los 15 años de Multitecnología VYV y quiero conocer sus líneas",
    },
    "cta_end": {
        "title": "Precios de distribuidor desde tu ciudad",
        "text": "Crea tu cuenta comercial y arma tu primer pedido con envío a cualquier provincia.",
        "wa_text": "Hola, vengo del artículo de los 15 años de Multitecnología VYV y quiero abrir una cuenta comercial",
    },
    "faq": [
        {"q": "¿Desde cuándo existe Multitecnología VYV?",
         "a": "Desde 2011, en Quito. Las primeras importaciones en contenedor llegaron en 2012."},
        {"q": "¿Deltatech es de Multitecnología VYV?",
         "a": "Sí, es su marca propia y nació en 2013. Antes se conocía como Delta."},
        {"q": "¿Qué marcas de seguridad vende?",
         "a": "Desde 2026, cámaras IP y grabadores Tiandy y equipos de control de acceso Control iD. Multitecnología figura entre los partners de Tiandy en Ecuador en el sitio de la marca."},
        {"q": "¿Venden a negocios fuera de Quito?",
         "a": "Sí. Los pedidos se despachan a todo el país y el flete lo confirma un asesor según el peso y la ciudad de destino."},
    ],
    "fuentes": [
        "Panel «Nuestra Historia» del evento de 15 años (foto img/vyv-15-anos-historia-linea-tiempo.webp)",
        "DATOS-CLIENTE.md (plan Excel del 10-dic-2026)",
        TIANDY_PARTNER,
        TIANDY_SA,
    ],
})

# ─────────────────────────────────────────────────────────────── n = 5
SPECS.append({
    "n": 5,
    "slug": "marcas-de-tecnologia-ecuador-importadas",
    "title": "Marcas de tecnología en Ecuador: qué línea cubre cada una",
    "focus_kw": "marcas de tecnología en Ecuador",
    "meta_desc": "Deltatech, Tiandy, Control iD, Kingspec, APlus, LB-Link, VT y 1Hora: qué vende cada marca, para qué cliente sirve y cómo combinarlas en un pedido.",
    "excerpt": "El portafolio de marcas que importa Multitecnología VYV, ordenado por línea: accesorios, seguridad, almacenamiento, energía, redes y periféricos.",
    "category": "Marcas y comparativas",
    "tags": ["marcas de tecnología", "Deltatech", "Tiandy", "Control iD", "Kingspec", "LB-Link"],
    "featured": {
        "file": "img/marcas-vyv-stand-tiandy-evento.webp",
        "alt": "Clientes revisan cámaras Tiandy en el stand de marcas de tecnología del evento de Multitecnología VYV en Quito",
    },
    "inline_image": {
        "file": "img/vyv-15-anos-evento-clientes-quito.webp",
        "alt": "Clientes de Multitecnología VYV en el evento de aniversario en Quito durante una presentación de baile",
        "after_section": 2,
    },
    "intro_html": (
        "<p>Un cliente entra a tu tienda y pide «un cable bueno», «una cámara que se vea de noche» o «un disco para que "
        "la laptop arranque rápido». No te pide una marca: te pide que tú sepas cuál le sirve. Por eso conviene conocer "
        "qué cubre cada marca que tienes en la percha.</p>"
        "<p>Esta guía ordena las marcas de tecnología que importa Multitecnología VYV por línea de producto, con ejemplos "
        "reales del catálogo y el tipo de negocio que más las pide.</p>"
    ),
    "sections": [
        {
            "h2": "Qué marcas de tecnología importa Multitecnología VYV y qué cubre cada una",
            "html": (
                "<p><strong>Son ocho marcas principales: Deltatech en accesorios, Tiandy en videovigilancia, Control iD en "
                "control de acceso, Kingspec en almacenamiento y memoria, APlus en energía, LB-Link en redes inalámbricas, "
                "VT en periféricos de oficina y 1Hora en accesorios para celular.</strong> El catálogo suma además Rapoo y "
                "AOC en teclados y mouse, y AMPXL en cable UTP.</p>"
                "<table><thead><tr><th>Marca</th><th>Línea</th><th>Ejemplos en la tienda</th><th>Quién la pide</th></tr></thead><tbody>"
                "<tr><td>Deltatech</td><td>Cables y accesorios</td><td>HDMI 2.0 4K, convertidores, estuches, bases</td><td>Tiendas y técnicos</td></tr>"
                "<tr><td>Tiandy</td><td>Videovigilancia</td><td>Cámaras IP bala y domo, cámaras WiFi, NVR</td><td>Instaladores</td></tr>"
                "<tr><td>Control iD</td><td>Control de acceso</td><td>iDFace, iDFlex, iDAccess Nano</td><td>Empresas e instaladores</td></tr>"
                "<tr><td>Kingspec</td><td>Almacenamiento</td><td>SSD SATA P3, NVMe NE, RAM DDR4</td><td>Servicios técnicos</td></tr>"
                "<tr><td>APlus</td><td>Energía</td><td>UPS interactivo de 800 VA, baterías de 12 V</td><td>Oficinas y técnicos</td></tr>"
                "<tr><td>LB-Link</td><td>Redes WiFi</td><td>Router WiFi 6 de 1800 Mbps, WR450H</td><td>Tiendas e instaladores</td></tr>"
                "<tr><td>VT</td><td>Oficina y call center</td><td>Cámara web V100, audífono VT6300</td><td>Empresas</td></tr>"
                "<tr><td>1Hora</td><td>Celulares</td><td>Cargadores, cables, audífonos TWS, soportes</td><td>Tiendas de celulares</td></tr>"
                "</tbody></table>"
            ),
        },
        {
            "h2": "Deltatech, la marca propia que llega a más de 700 tiendas",
            "html": (
                "<p>" + a("/marca/deltatech/", "Deltatech") + " es la marca propia de la empresa. Según Multitecnología VYV, "
                "está registrada en el SENADI y sus productos se venden en más de 700 tiendas de tecnología del país, "
                "incluidas algunas en Galápagos. Nació en 2013, cuando todavía se llamaba Delta.</p>"
                "<p>Cubre lo que rota todos los días en una tienda: cables HDMI, convertidores de VGA a HDMI, estuches de "
                "13,3 a 17,3 pulgadas, bases de enfriamiento, pasta térmica y switches PoE. Si quieres conocer la marca a "
                "fondo, lee " + a(P_DELTA_HIST, "la historia de Deltatech") + ".</p>"
            ),
        },
        {
            "h2": "Seguridad: Tiandy para cámaras y Control iD para puertas",
            "html": (
                "<p>La línea de seguridad llegó en 2026. " + a("/marca/tiandy/", "Tiandy") + " pone las cámaras IP en sus "
                "gamas AK y SK, las cámaras WiFi para hogares y locales pequeños, y los grabadores NVR de 5, 10 y 20 canales. "
                "En el sitio oficial de Tiandy, Multitecnología aparece entre los partners de la marca en Ecuador.</p>"
                "<p>" + a("/marca/control-id/", "Control iD") + " cubre la puerta: lectores con reconocimiento facial como el "
                "iDFace, con huella como el iDFlex o el iDAccess Nano, y lectores de tarjeta. Un instalador de Ambato puede "
                "cotizar en un solo pedido las cámaras del local y el control de acceso de la bodega.</p>"
            ),
        },
        {
            "h2": "Almacenamiento y energía: Kingspec y APlus en el taller",
            "html": (
                "<p>El cambio de disco duro por SSD sigue siendo una de las reparaciones que más pide la gente con laptops "
                "lentas. " + a("/marca/kingspec/", "Kingspec") + " cubre ese trabajo con SSD SATA de 2,5 pulgadas, SSD NVMe "
                "M.2 2280 y memoria RAM DDR4 para laptop. Para elegir bien la pieza, revisa la guía de "
                + a(P_RAM, "memoria RAM DDR4, DDR5 y SSD") + ".</p>"
                "<p>" + a("/marca/aplus/", "APlus") + " pone el UPS interactivo de 800 VA con ocho tomas y puertos USB, y "
                "baterías de 12 V de 4,5 y 9 Ah para reponer las de los UPS que ya tiene el cliente. La comparación con "
                "otras marcas está en " + a(P_UPS, "la comparativa de UPS") + ".</p>"
            ),
        },
        {
            "h2": "Redes, oficina y celulares: LB-Link, VT y 1Hora",
            "html": (
                "<ul><li><strong>" + a("/marca/lb-link/", "LB-Link") + ":</strong> distribuida desde 2014, fue de las primeras "
                "marcas internacionales del portafolio. Hoy aporta el router WiFi 6 de 1800 Mbps y el WR450H de 300 Mbps.</li>"
                "<li><strong>" + a("/marca/vt/", "VT") + ":</strong> periféricos para oficina, como la cámara web V100 de 1080p "
                "con micrófono y el audífono monoaural VT6300 para call center.</li>"
                "<li><strong>" + a("/marca/1hora/", "1Hora") + ":</strong> la línea de celulares, con cargadores de 20 W PD, "
                "combos de cargador y cable, cables tipo C y V8, audífonos TWS, parlantes y soportes.</li>"
                "<li><strong>Rapoo, AOC y AMPXL:</strong> teclados y mouse para oficina, y las bobinas de cable UTP de 305 m "
                "que acompañan las instalaciones de red.</li></ul>"
            ),
        },
        {
            "h2": "Qué marcas recomendar según el tipo de negocio",
            "html": (
                "<p>No todas las marcas le sirven a todos. Esta es la combinación que suele encajar en cada perfil:</p>"
                "<ul><li><strong>Servicio técnico de laptops:</strong> SSD y RAM Kingspec para las actualizaciones, pasta térmica "
                "Deltatech para el mantenimiento y baterías APlus para los UPS que llegan muertos. Si estás empezando, mira "
                + a(P_SERVICIO, "cómo abrir un servicio técnico de laptops") + ".</li>"
                "<li><strong>Tienda de celulares:</strong> 1Hora en cargadores, cables y audífonos, y Deltatech en cables OTG y adaptadores.</li>"
                "<li><strong>Instalador de cámaras y redes:</strong> Tiandy, switches PoE Deltatech, cable UTP AMPXL y Control iD para la puerta.</li>"
                "<li><strong>Empresa que compra para su oficina:</strong> combos de teclado y mouse Rapoo o AOC, cámara web y "
                "audífonos VT, y un UPS APlus por puesto crítico.</li></ul>"
            ),
        },
        {
            "h2": "Cómo armar un pedido mezclando marcas",
            "html": (
                "<ol><li><strong>Parte de tu cliente, no de la marca:</strong> anota qué te piden más en la semana.</li>"
                "<li><strong>Asigna una marca a cada necesidad</strong> con la tabla de arriba.</li>"
                "<li><strong>Junta líneas en un solo envío:</strong> cables Deltatech, cargadores 1Hora y un router LB-Link "
                "viajan en la misma caja.</li>"
                "<li><strong>Revisa precios con tu cuenta comercial.</strong> Si aún no la tienes, mira "
                + a(P_CUENTA, "cómo crearla") + ".</li>"
                "<li><strong>Pide asesoría para seguridad:</strong> en cámaras y control de acceso conviene confirmar "
                "canales, distancias y consumo antes de facturar.</li></ol>"
                "<p>Una tienda de Riobamba que vende celulares y laptops puede cubrir casi toda su percha de accesorios con "
                "tres de estas marcas.</p>"
            ),
        },
        {
            "h2": "Cuándo NO te conviene una de estas marcas",
            "html": (
                "<ul><li><strong>Si el proyecto exige otra marca por contrato:</strong> en licitaciones con marca definida "
                "no hay margen para sustituir.</li>"
                "<li><strong>Si el cliente ya tiene un sistema de cámaras completo de otra marca:</strong> sumar una cámara "
                "suelta puede funcionar por ONVIF, pero perderías funciones de analítica. Ahí conviene seguir con lo que tiene "
                "o cambiar el sistema entero.</li>"
                "<li><strong>Si buscas un producto de gama profesional que no está en el catálogo:</strong> pregunta antes, "
                "porque no todas las gamas de cada marca se importan.</li></ul>"
            ),
        },
    ],
    "products": [9861, 12850, 9467, 7616, 7655, 11562],
    "cta_mid": {
        "title": "¿No sabes qué marca ofrecer?",
        "text": "Cuéntanos qué te piden tus clientes y te recomendamos la línea que encaja.",
        "wa_text": "Hola, vengo del artículo de marcas de tecnología y quiero saber qué marcas me convienen",
    },
    "cta_end": {
        "title": "Todas las marcas en un solo pedido",
        "text": "Con tu cuenta comercial ves precios de distribuidor en accesorios, seguridad, redes y energía.",
        "wa_text": "Hola, vengo del artículo de marcas de tecnología y quiero abrir una cuenta comercial",
    },
    "faq": [
        {"q": "¿Deltatech es una marca importada o propia?",
         "a": "Es la marca propia de Multitecnología VYV. Según la empresa, está registrada en el SENADI y se vende en más de 700 tiendas del país."},
        {"q": "¿Dónde compro cámaras Tiandy en Ecuador?",
         "a": "Multitecnología VYV vende Tiandy desde 2026 y figura entre los partners de la marca en Ecuador en el sitio oficial de Tiandy. Los precios de distribuidor se ven con cuenta comercial."},
        {"q": "¿Qué marca de SSD venden?",
         "a": "Kingspec, en versiones SATA de 2,5 pulgadas y NVMe M.2 2280, además de memoria RAM DDR4 para laptop."},
        {"q": "¿Puedo mezclar marcas en un mismo pedido?",
         "a": "Sí. Un mismo envío puede llevar accesorios Deltatech, cargadores 1Hora, routers LB-Link y equipos de seguridad, y el flete se calcula sobre el pedido completo."},
    ],
    "fuentes": [
        "Panel «Nuestra Historia» del evento de 15 años (foto img/vyv-15-anos-historia-linea-tiempo.webp)",
        "DATOS-CLIENTE.md (Deltatech registrada en SENADI y presente en más de 700 tiendas: dato del cliente)",
        TIANDY_PARTNER,
        B + "/producto/router-lb-link-wifi6-1800-mbps/",
        B + "/producto/disco-solido-kingspec-p3-512gb-2-5-pulg-sata/",
        B + "/producto/web-cam-v100/",
    ],
})

# ─────────────────────────────────────────────────────────────── n = 9
SPECS.append({
    "n": 9,
    "slug": "tiandy-ecuador-marca-videovigilancia",
    "title": "Tiandy Ecuador: quién es la marca y por qué elegirla",
    "focus_kw": "Tiandy Ecuador",
    "meta_desc": "Fabricante desde 1994, gamas AK, SK y LK, cámaras WiFi y NVR con analítica: qué ofrece Tiandy, dónde comprarla en Ecuador y cuándo te conviene otra marca.",
    "excerpt": "Quién es Tiandy, cómo se organizan sus gamas de cámaras y grabadores, qué dice la ficha de cada modelo y cuándo elegirla para un proyecto en Ecuador.",
    "category": "Redes y seguridad",
    "tags": ["Tiandy", "videovigilancia", "cámaras IP", "NVR", "instaladores de cámaras"],
    "featured": {
        "file": "img/tiandy-ecuador-camaras-nvr.webp",
        "alt": "Cámaras IP Tiandy tipo bala y domo junto a un NVR y un monitor con imagen en vivo",
    },
    "inline_image": {
        "file": "img/tiandy-ecuador-camara-bala.webp",
        "alt": "Mano sosteniendo una cámara bala Tiandy durante una demostración en Quito",
        "after_section": 2,
    },
    "intro_html": (
        "<p>Si instalas cámaras, ya te habrán preguntado por Tiandy: «¿es buena?», «¿tiene repuesto aquí?», «¿quién la "
        "respalda?». Es una marca que en Ecuador se conoce menos que otras de videovigilancia, y por eso el cliente duda "
        "antes de firmar.</p>"
        "<p>Aquí tienes lo que puedes verificar: quién es el fabricante, cómo ordena sus gamas, qué dicen las fichas de los "
        "modelos que hay en stock en Quito y en qué casos te conviene otra opción.</p>"
    ),
    "sections": [
        {
            "h2": "Quién es Tiandy: un fabricante de videovigilancia fundado en 1994",
            "html": (
                "<p><strong>Tiandy Technologies es un fabricante chino de cámaras, grabadores y software de seguridad fundado "
                "en 1994, con sede en Tianjin.</strong> En su sitio oficial dice atender clientes en más de 80 países y "
                "regiones y se presenta como la séptima empresa de seguridad más grande del mundo; ese ranking es de la propia "
                "marca.</p>"
                "<p>Entre los proyectos que menciona están los Juegos Olímpicos, el aeropuerto de Heathrow en Londres y la "
                "estación de ferrocarril de El Cairo. Fabrica y vende con su propio nombre cámaras, grabadores, domos PTZ, "
                "software de gestión y control de acceso.</p>"
            ),
        },
        {
            "h2": "Tiandy en Ecuador: dónde comprar y quién responde",
            "html": (
                "<p>En la sección de partners del sitio de Tiandy para Sudamérica, Multitecnología figura en Ecuador, con la "
                "dirección José de Armero y El Oro, en Quito, y el mismo WhatsApp de ventas. No es el único partner del país "
                "que aparece en esa lista, así que pregunta siempre a tu proveedor si es uno de ellos.</p>"
                "<p>Multitecnología VYV sumó la línea en 2026. Para el instalador eso significa comprar cámaras, grabador y "
                "accesorios a un importador con bodega en Quito, y tramitar la garantía sin enviar nada al exterior. Todo el "
                "stock está en " + a("/marca/tiandy/", "la página de la marca Tiandy") + ".</p>"
            ),
        },
        {
            "h2": "Las gamas de Tiandy: AK, SK, LK y Tian",
            "html": (
                "<p>Tiandy ordena sus cámaras y grabadores por nivel. Así lo describe su catálogo:</p>"
                "<table><thead><tr><th>Gama</th><th>Cómo la define Tiandy</th><th>Ejemplo en stock</th><th>Dónde encaja</th></tr></thead><tbody>"
                "<tr><td>AK</td><td>Cámara y NVR de nivel básico</td><td>Bala Color Maker 4 MP TC-C341N</td><td>Locales y casas</td></tr>"
                "<tr><td>SK</td><td>Para pymes</td><td>Bala SK IA 4 MP TC-C34QN y NVR SK de 5 canales</td><td>Negocios que quieren alertas</td></tr>"
                "<tr><td>LK</td><td>Profesional</td><td>Consulta disponibilidad</td><td>Proyectos grandes</td></tr>"
                "<tr><td>Tian</td><td>Cámara inalámbrica</td><td>WiFi PT 4 MP con audio en dos vías</td><td>Interiores sin cableado</td></tr>"
                "</tbody></table>"
                "<p>La gama Starlight, como la domo antivandálica TC-C32KS con protección IK08, cubre entradas y pasillos donde "
                "la cámara está al alcance de la mano.</p>"
            ),
        },
        {
            "h2": "Lo que dicen las fichas: imagen nocturna, consumo e IA",
            "html": (
                "<ul><li><strong>Imagen de noche:</strong> la bala AK TC-C341N combina dos LED infrarrojos de hasta 30 m con dos "
                "LED de luz blanca de hasta 15 m, y la ficha declara 0,02 lux en color.</li>"
                "<li><strong>Consumo bajo:</strong> esa misma cámara consume como máximo 2,5 W por PoE 802.3af, y la SK TC-C34QN, "
                "3 W. Con eso calculas el switch, como explicamos en " + a(P_POE, "switch PoE para cámaras IP") + ".</li>"
                "<li><strong>Analítica:</strong> la SK detecta personas y vehículos, y el NVR SK R3105 suma cruce de línea, "
                "perímetro y objetos abandonados por cámara.</li>"
                "<li><strong>Intemperie:</strong> las balas traen IP67 y trabajan de -30 °C a 60 °C, útil tanto en el páramo "
                "como en la humedad de Guayaquil o Santo Domingo.</li>"
                "<li><strong>Compatibilidad:</strong> ONVIF perfil S y T, y gestión con la app EasyLive Plus.</li></ul>"
            ),
        },
        {
            "h2": "Cámaras WiFi Tiandy: para el cliente que no quiere cables",
            "html": (
                "<p>No todos los clientes aceptan pasar cable UTP por la casa o el local. Para ellos está la línea inalámbrica. "
                "La cámara WiFi PT de interior, de 4 MP y lente de 4 mm, gira por control remoto, tiene infrarrojo de 15 m, "
                "audio en dos vías y ranura para tarjeta de hasta 256 GB. Para exteriores, la bala WiFi de 2 MP trae IP67, lente "
                "de 2,8 mm e iluminación Color Maker con infrarrojo.</p>"
                "<p>Un local pequeño en Ibarra o un departamento en Quito queda cubierto con dos o tres de estas cámaras y el "
                "celular del dueño. Según Multitecnología VYV, si están en la misma red también se pueden centralizar en un NVR Tiandy.</p>"
            ),
        },
        {
            "h2": "Grabadores Tiandy: de 5 a 20 canales",
            "html": (
                "<p>El NVR SK R3105 es el de entrada: 5 canales, cámaras de hasta 8 MP, salida HDMI en 4K y VGA, un disco SATA de "
                "hasta 8 TB y analítica por cámara. Para negocios con más puntos hay modelos de 10 canales, como el TC-R3110, y de "
                "20 canales, como el R3120.</p>"
                "<p>Elegir el grabador por la cantidad de cámaras de hoy es un error común. Si el cliente tiene cuatro puntos y un "
                "patio sin cubrir, el de 5 canales ya queda justo; el de 10 le da espacio para crecer sin cambiar de equipo.</p>"
            ),
        },
        {
            "h2": "Por qué elegir Tiandy para un proyecto en Ecuador",
            "html": (
                "<p>La razón de fondo es el sistema completo: cámara, grabador y app de una misma marca, con la analítica "
                "funcionando de punta a punta. Si mezclas marcas, la imagen llega, pero las alertas de cruce de línea o de "
                "personas suelen quedarse en el camino.</p>"
                "<p>La segunda razón es el costo de operación. Una cámara de 2,5 W permite usar un switch PoE más pequeño, y "
                "la compresión S+265 reduce el espacio en disco. Si todavía dudas entre tecnologías, revisa "
                + a(P_IPVSANA, "cámaras IP vs analógicas") + " y la guía de " + a(P_MEJORES_CAM, "cámaras de seguridad en Ecuador") + ".</p>"
            ),
        },
        {
            "h2": "Cómo armar tu primer sistema Tiandy",
            "html": (
                "<ol><li><strong>Cuenta los puntos</strong> y deja uno libre en el grabador para la cámara que el cliente "
                "pedirá después.</li>"
                "<li><strong>Elige la gama:</strong> AK si solo quiere ver y grabar; SK si quiere alertas.</li>"
                "<li><strong>Elige el NVR</strong> de 5, 10 o 20 canales según los puntos.</li>"
                "<li><strong>Suma el switch PoE y el cable UTP</strong> según distancias.</li>"
                "<li><strong>Configura la app EasyLive Plus</strong> en el celular del cliente antes de irte.</li></ol>"
                "<p>Deja anotados el usuario, la contraseña y la capacidad del disco. Cuando el cliente llame en seis meses "
                "porque no encuentra una grabación, sabrás en un minuto cuántos días guarda su equipo.</p>"
            ),
        },
        {
            "h2": "Cuándo NO te conviene Tiandy",
            "html": (
                "<ul><li><strong>Si el cliente ya tiene un sistema completo de otra marca</strong> y solo quiere una cámara "
                "más: compra la misma marca que ya tiene.</li>"
                "<li><strong>Si la licitación pide una marca específica:</strong> no hay margen para sustituir.</li>"
                "<li><strong>Si el proyecto necesita la gama LK profesional con entrega inmediata:</strong> confirma stock "
                "antes de cotizar.</li></ul>"
            ),
        },
    ],
    "products": [12850, 12826, 12815, 13920, 12803, 12817],
    "cta_mid": {
        "title": "¿Tienes un proyecto de cámaras?",
        "text": "Mándanos los puntos y las distancias y te armamos el sistema Tiandy completo.",
        "wa_text": "Hola, vengo del artículo de Tiandy Ecuador y quiero cotizar un sistema de cámaras",
    },
    "cta_end": {
        "title": "Tiandy con precio de distribuidor",
        "text": "Crea tu cuenta comercial y mira los precios de cámaras, grabadores y accesorios.",
        "wa_text": "Hola, vengo del artículo de Tiandy Ecuador y quiero abrir una cuenta comercial",
    },
    "faq": [
        {"q": "¿Tiandy es una marca china?",
         "a": "Sí. Tiandy Technologies se fundó en 1994 y tiene su sede en Tianjin, China, según su sitio oficial."},
        {"q": "¿Dónde compro Tiandy en Ecuador?",
         "a": "Multitecnología VYV, en Quito, figura entre los partners de Tiandy en Ecuador en el sitio de la marca y despacha a todo el país."},
        {"q": "¿Qué diferencia hay entre Tiandy AK y SK?",
         "a": "Tiandy define la gama AK como básica y la SK como pensada para pymes. En la práctica, la SK suma analítica como la detección de personas y vehículos."},
        {"q": "¿Las cámaras Tiandy funcionan con grabadores de otra marca?",
         "a": "Las fichas declaran compatibilidad ONVIF perfil S y T, así que la imagen suele llegar. Las funciones de analítica pueden perderse al mezclar marcas."},
    ],
    "fuentes": [
        TIANDY_ABOUT,
        TIANDY_SA,
        TIANDY_PARTNER,
        B + "/producto/camara-ip-ak-color-maker-tipo-bala-4mp-2-8mm-ir-30m-fhd-mic-poe-ip67-tc-c341n-1ana-tiandy/",
        B + "/producto/camara-ip-sk-color-maker-tipo-bala-4mp-2-8mm-ir-30m-mic-poe-tc-c34qn-2gna-tiandy/",
        B + "/producto/nvr-sk-5-canales-ip-vga-hdmi-rj45-2xusb-onvif-r3105-tiandy/",
    ],
})

# ─────────────────────────────────────────────────────────────── n = 13
SPECS.append({
    "n": 13,
    "slug": "accesorios-de-computacion-para-empresas-deltatech",
    "title": "Accesorios de computación para empresas: guía Deltatech",
    "focus_kw": "accesorios de computación para empresas",
    "meta_desc": "Qué accesorios Deltatech piden bancos, aseguradoras, retail, universidades y colegios para auditorios, salas de reuniones y puestos con laptop.",
    "excerpt": "Candados, soportes, bases, convertidores y cables para auditorios y salas de reuniones: cómo compran accesorios las empresas de Ecuador y qué pedir por área.",
    "category": "Compras al por mayor",
    "tags": ["accesorios para empresas", "Deltatech", "compras corporativas", "salas de reuniones", "candado para laptop"],
    "featured": {
        "file": "img/deltatech-accesorios-empresas.webp",
        "alt": "Asesor muestra accesorios de computación Deltatech para empresas a un cliente junto a un cable HDMI 2.0 4K",
    },
    "inline_image": {
        "file": "img/deltatech-sector-corporativo-clientes.webp",
        "alt": "Clientes corporativos posan con un marco Yo prefiero Deltatech en un evento en Quito",
        "after_section": 3,
    },
    "intro_html": (
        "<p>En una empresa, el accesorio que falta se nota en el peor momento: el proyector del auditorio no reconoce la "
        "laptop nueva, el cable de la sala de reuniones no llega a la mesa o una laptop desaparece de un escritorio en "
        "recepción. Son compras pequeñas que nadie planifica hasta que fallan.</p>"
        "<p>Esta guía va para quien compra tecnología en un banco, una aseguradora, una cadena de tiendas o un colegio, y "
        "para el proveedor que les vende. Ordena los accesorios Deltatech que más piden las empresas según el espacio donde "
        "se usan.</p>"
    ),
    "sections": [
        {
            "h2": "Qué accesorios de computación compran las empresas y para qué",
            "html": (
                "<p><strong>Las empresas compran accesorios por espacio: conectividad de video para auditorios y salas de "
                "reuniones, seguridad y ergonomía para los puestos con laptop, y repuestos para mantener los equipos.</strong> "
                "Según Multitecnología VYV, los accesorios " + a("/marca/deltatech/", "Deltatech") + " llegan a bancos, "
                "aseguradoras, retail, telefonía, cadenas de restaurantes, universidades y colegios.</p>"
                "<p>La diferencia con una venta de mostrador es el volumen y la repetición: la empresa no compra un candado, "
                "compra cuarenta, y vuelve a pedir el mismo modelo el año siguiente para que todo quede igual.</p>"
            ),
        },
        {
            "h2": "Qué pide cada sector",
            "html": (
                "<table><thead><tr><th>Sector</th><th>Espacio</th><th>Accesorios Deltatech</th></tr></thead><tbody>"
                "<tr><td>Bancos y aseguradoras</td><td>Agencias y puestos de atención</td><td>Candados para laptop, soportes, extensores USB</td></tr>"
                "<tr><td>Retail y telefonía</td><td>Cajas y puntos de venta</td><td>Extensores USB por cable de red, cables HDMI, bases</td></tr>"
                "<tr><td>Cadenas de restaurantes</td><td>Caja y cocina</td><td>Extensores USB, cables de impresora, convertidores</td></tr>"
                "<tr><td>Universidades</td><td>Auditorios y laboratorios</td><td>HDMI de fibra óptica, convertidores HDMI a VGA</td></tr>"
                "<tr><td>Colegios</td><td>Aulas con proyector</td><td>Convertidores HDMI a VGA con audio, cables HDMI</td></tr>"
                "<tr><td>Oficinas corporativas</td><td>Salas de reuniones</td><td>Cables HDMI 2.0, soportes giratorios, estuches</td></tr>"
                "</tbody></table>"
                "<p>La tabla cruza los sectores que atiende la marca con el catálogo; ajústala a lo que pida cada cliente.</p>"
                "<p>Un patrón se repite en todos: la compra corporativa premia la uniformidad. Un banco no quiere cinco modelos "
                "de candado ni tres tipos de convertidor por sala; quiere uno, el mismo en cada agencia, para que el técnico "
                "lleve una sola pieza de repuesto y el área de compras repita el pedido sin cotizar de nuevo. Por eso conviene "
                "elegir referencias que el proveedor tenga en stock de forma continua, no la oferta del mes.</p>"
            ),
        },
        {
            "h2": "Auditorios y salas de reuniones: que la presentación arranque a la primera",
            "html": (
                "<p>El problema típico es mezclar laptops nuevas, que solo traen HDMI o USB-C, con proyectores que todavía usan "
                "VGA. El " + a("/producto/cable-convertidor-hdmi-a-vga-video-y-audio-l20cm-delta/", "convertidor HDMI a VGA con audio")
                + " resuelve la mayoría de salas sin cambiar el proyector.</p>"
                "<p>En auditorios grandes, donde el proyector está a 30 o 50 metros de la mesa, un cable de cobre ya no lleva "
                "bien la señal. Para esas distancias está el "
                + a("/producto/cable-hdmi-de-fibra-optica/", "HDMI de fibra óptica") + ", que su ficha da para 4K a 60 Hz en "
                "largos de 50 a 100 m. Otras salidas, como el envío por cable de red, están en "
                + a(P_HDMI_LAN, "adaptador HDMI por LAN y extensor HDMI") + ".</p>"
            ),
        },
        {
            "h2": "Puestos con laptop: candados, soportes y bases de enfriamiento",
            "html": (
                "<ul><li><strong>Candados:</strong> en agencias y recepciones, una laptop sin candado es una invitación. El "
                "candado con clave para laptops delgadas usa ranura de 3,0 × 7,0 mm; antes de comprar en volumen, revisa la "
                "ranura de los equipos con la guía de " + a(P_CANDADO, "candado para laptop") + ".</li>"
                "<li><strong>Soportes giratorios:</strong> suben la pantalla a la altura de los ojos y facilitan girar la laptop "
                "hacia el cliente en un punto de atención.</li>"
                "<li><strong>Bases de enfriamiento:</strong> para laptops que pasan la jornada encendidas, como las de diseño o "
                "las de caja. Cuándo hacen falta está en " + a(P_BASE, "base de enfriamiento para laptop") + ".</li>"
                "<li><strong>Estuches:</strong> de 13,3 a 17,3 pulgadas, para el equipo que sale a visitas.</li></ul>"
            ),
        },
        {
            "h2": "Cajas y bodegas: cuando el periférico está lejos de la PC",
            "html": (
                "<p>En retail y restaurantes, el lector de código de barras o el teclado de la caja a veces queda lejos de la "
                "computadora. El extensor USB por cable de red lleva la señal a 40 o 100 m por un cable UTP común, sin mover "
                "la PC.</p>"
                "<p>Una cadena con locales en Quito, Guayaquil y Cuenca puede estandarizar el mismo extensor en todas sus "
                "cajas y tener uno de repuesto en cada ciudad. Así, el técnico de turno cambia la pieza en minutos.</p>"
            ),
        },
        {
            "h2": "El área de TI: repuestos para no depender del técnico externo",
            "html": (
                "<p>Muchas empresas tienen su propio equipo de sistemas que mantiene las computadoras. Para ese equipo, un "
                "pequeño stock de piezas ahorra días de espera: pasta térmica para el mantenimiento anual, cables SATA y de poder, "
                "baterías de 12 V para los UPS y un par de convertidores de video de repuesto.</p>"
                "<p>Una universidad con campus en Quito e Ibarra, por ejemplo, puede tener el mismo kit en cada sede. Cuando el "
                "proyector de un aula falla a las siete de la mañana, el técnico cambia el convertidor y la clase empieza a tiempo.</p>"
            ),
        },
        {
            "h2": "Qué pedirle al proveedor cuando compras para una empresa",
            "html": (
                "<ul><li><strong>Factura a nombre de la empresa</strong> y detalle de cada referencia, para el inventario.</li>"
                "<li><strong>Garantía escrita por producto:</strong> el plazo puede variar entre líneas.</li>"
                "<li><strong>Disponibilidad del mismo modelo</strong> para reposiciones durante el año.</li>"
                "<li><strong>Ficha técnica</strong> de los equipos de video, para que TI confirme resolución y distancia.</li>"
                "<li><strong>Entrega coordinada</strong> si tienes sucursales en varias provincias.</li></ul>"
                "<p>Si el pedido incluye detalles para clientes o empleados, como audífonos o parlantes, revisa también la guía de "
                + a(P_REGALOS, "regalos corporativos") + ".</p>"
            ),
        },
        {
            "h2": "Cómo compra una empresa sus accesorios sin quedarse corta",
            "html": (
                "<ol><li><strong>Haz un inventario por espacio:</strong> cuántas salas, cuántos proyectores, cuántos puestos con laptop.</li>"
                "<li><strong>Revisa las conexiones reales</strong> de proyectores y laptops antes de pedir.</li>"
                "<li><strong>Estandariza un modelo por necesidad</strong> para que los repuestos sean intercambiables.</li>"
                "<li><strong>Compra un 10 % extra</strong> de lo que más se pierde o se daña, como cables y convertidores.</li>"
                "<li><strong>Abre una cuenta comercial</strong> para comprar con precio de distribuidor y repetir pedidos. Te "
                "explicamos cómo en " + a(P_CUENTA, "cuenta comercial") + ".</li></ol>"
            ),
        },
        {
            "h2": "Cuándo NO te conviene comprar estos accesorios al por mayor",
            "html": (
                "<ul><li><strong>Si el área de compras exige una marca definida</strong> en la licitación o en el contrato marco.</li>"
                "<li><strong>Si la sala necesita un sistema de videoconferencia completo:</strong> ahí hace falta un integrador "
                "de audio y video, no accesorios sueltos.</li>"
                "<li><strong>Si son solo dos o tres piezas urgentes:</strong> para eso, una tienda cercana resuelve más rápido.</li></ul>"
            ),
        },
    ],
    "products": [6735, 6805, 6802, 6761, 9823, 6845],
    "cta_mid": {
        "title": "¿Compras accesorios para tu empresa?",
        "text": "Mándanos cuántas salas y puestos tienes y te armamos la lista por espacio.",
        "wa_text": "Hola, vengo del artículo de accesorios para empresas y quiero cotizar para mi empresa",
    },
    "cta_end": {
        "title": "Precios corporativos en Deltatech",
        "text": "Con una cuenta comercial ves precios de distribuidor y repites pedidos con el mismo modelo.",
        "wa_text": "Hola, vengo del artículo de accesorios para empresas y quiero abrir una cuenta comercial",
    },
    "faq": [
        {"q": "¿Qué sectores compran accesorios Deltatech?",
         "a": "Según Multitecnología VYV, bancos, aseguradoras, retail, telefonía, cadenas de restaurantes, universidades y colegios."},
        {"q": "¿Cómo conecto una laptop nueva a un proyector VGA?",
         "a": "Con un convertidor HDMI a VGA. Si la sala necesita sonido, elige el modelo con salida de audio."},
        {"q": "¿Qué cable uso en un auditorio grande?",
         "a": "Para 30 metros o más, un HDMI de fibra óptica. La ficha del modelo Deltatech indica 4K a 60 Hz en largos de 50 a 100 m."},
        {"q": "¿Puede una empresa comprar con precio de distribuidor?",
         "a": "Sí. Las empresas que compran para su propio uso pueden abrir una cuenta comercial y ver los precios de distribuidor."},
    ],
    "fuentes": [
        "DATOS-CLIENTE.md (sectores y usos de Deltatech en empresas: dato del cliente, sin nombres de empresas)",
        B + "/producto/cable-hdmi-de-fibra-optica/",
        B + "/producto/cable-convertidor-hdmi-a-vga-video-y-audio-l20cm-delta/",
        B + "/producto/candado-para-laptop-delgada-con-clave-ranura-3-0x7-0-mm-delta-l1-80m/",
        B + "/producto/extensor-de-senal-usb-2-0-con-cable-de-red-alcance-100-m-delta/",
        B + "/producto/soporte-de-laptop-giratorio-silver/",
    ],
})

# ─────────────────────────────────────────────────────────────── n = 17
SPECS.append({
    "n": 17,
    "slug": "importador-directo-vs-distribuidor",
    "title": "Importador directo vs distribuidor: qué gana tu tienda",
    "focus_kw": "importador directo vs distribuidor",
    "meta_desc": "Comprar al importador o a un distribuidor cambia tu margen, tu stock y la garantía. Compara los tres caminos y elige según el tamaño de tu tienda en Ecuador.",
    "excerpt": "Importar tú mismo, comprar al importador o al distribuidor de tu ciudad: cómo cambia el margen, el stock, la garantía y el capital de una tienda de tecnología.",
    "category": "Compras al por mayor",
    "tags": ["importador directo", "distribuidor", "margen de ganancia", "tienda de tecnología", "compras al por mayor"],
    "featured": {
        "pexels_query": "shipping containers port cranes",
        "alt": "Contenedores en un puerto, el inicio de la cadena entre importador directo y distribuidor",
    },
    "inline_image": {
        "pexels_query": "small electronics store owner shelves",
        "alt": "Dueño de una tienda de tecnología revisando su stock en las perchas",
        "after_section": 3,
    },
    "intro_html": (
        "<p>Cada producto que vendes pasó por varias manos antes de llegar a tu percha. Cuantas más manos, más margen se "
        "queda en el camino y más tarda la garantía en resolverse. Pero saltarse eslabones también tiene costo: capital "
        "parado, trámites y riesgo.</p>"
        "<p>Esta guía compara los tres caminos que tiene una tienda de tecnología en Ecuador: importar por su cuenta, "
        "comprarle al importador directo o comprarle a un distribuidor. La idea es que elijas con números de tu negocio, "
        "no por costumbre.</p>"
    ),
    "sections": [
        {
            "h2": "Importador directo vs distribuidor: la diferencia en una frase",
            "html": (
                "<p><strong>El importador compra en fábrica y trae el producto al país; el distribuidor le compra a un "
                "importador y revende.</strong> Comprarle al importador te quita un eslabón: más margen para ti, información "
                "técnica de primera mano y garantía sin intermediarios. El distribuidor local te da cercanía y, a veces, "
                "crédito o entrega el mismo día.</p>"
                "<p>Hay un tercer camino, importar tú mismo, que solo cierra cuando compras volúmenes grandes de pocas referencias.</p>"
                "<p>En la práctica, casi ninguna tienda usa un solo camino. Lo habitual es mezclar: el importador para lo que "
                "rota, el distribuidor local para la urgencia, y la importación propia solo para algún producto estrella que se "
                "vende por cajas. La pregunta útil no es cuál es mejor en general, sino a quién conviene comprarle cada línea "
                "de tu percha.</p>"
            ),
        },
        {
            "h2": "Los tres caminos comparados",
            "html": (
                "<table><thead><tr><th>Criterio</th><th>Importar tú mismo</th><th>Comprar al importador</th><th>Comprar al distribuidor</th></tr></thead><tbody>"
                "<tr><td>Margen</td><td>El más alto, si todo sale bien</td><td>Alto</td><td>Menor: hay un eslabón más</td></tr>"
                "<tr><td>Pedido mínimo</td><td>Lo fija la fábrica</td><td>Moderado</td><td>Bajo</td></tr>"
                "<tr><td>Tiempo de llegada</td><td>Semanas o meses</td><td>Días, desde stock en el país</td><td>Horas o días</td></tr>"
                "<tr><td>Capital inmovilizado</td><td>Alto</td><td>Medio</td><td>Bajo</td></tr>"
                "<tr><td>Garantía</td><td>Tú la gestionas con la fábrica</td><td>La responde quien importó</td><td>Pasa por dos manos</td></tr>"
                "<tr><td>Surtido</td><td>Pocas referencias</td><td>Amplio</td><td>Depende de a quién compre</td></tr>"
                "<tr><td>Trámites</td><td>Aduana, flete y nacionalización</td><td>Ninguno</td><td>Ninguno</td></tr>"
                "</tbody></table>"
            ),
        },
        {
            "h2": "Margen: de dónde sale la diferencia",
            "html": (
                "<p>Cada eslabón necesita ganar para existir. Si tu proveedor le compra a un importador de Quito, en el precio "
                "que te cobra van su margen, su flete y su costo de bodega. Al subir un nivel, esa capa desaparece y el espacio "
                "queda para ti.</p>"
                "<p>En accesorios que rotan mucho, como cables HDMI, cargadores o estuches, la diferencia por unidad parece "
                "pequeña. Multiplicada por cientos de unidades al mes es la que decide si la línea te deja ganancia. Por eso las "
                "tiendas que venden volumen suelen comprar al importador lo que más rota y dejar lo ocasional al distribuidor "
                "de su ciudad.</p>"
            ),
        },
        {
            "h2": "Stock y tiempo: el importador carga el riesgo por ti",
            "html": (
                "<p>Importar por tu cuenta significa pagar hoy algo que llega en semanas, con trámites de aduana y riesgo de "
                "que el modelo cambie en el camino. El importador ya hizo esa apuesta: el producto está en su bodega y tú "
                "compras lo que vas a vender este mes.</p>"
                "<p>Multitecnología VYV importa en contenedor desde 2012 y suma bodega desde 2022. Una tienda de Ambato "
                "o de Ibarra recibe en días lo que a ella le tomaría meses traer, sin inmovilizar capital en un contenedor. "
                "Cómo se despacha a cada provincia está en " + a(P_ENVIOS, "envíos de tecnología al por mayor") + ".</p>"
            ),
        },
        {
            "h2": "Garantía e información técnica: hablar con quien trajo el producto",
            "html": (
                "<p>Cuando un producto falla, la garantía viaja hacia atrás por la cadena. Con un distribuidor de por medio, "
                "tu reclamo pasa por él antes de llegar al importador; cada paso suma días. Comprando al importador, el "
                "reclamo se resuelve con quien eligió el producto en origen.</p>"
                "<p>Lo mismo pasa con la información: quien importa conoce la ficha, las compatibilidades y las variantes. Por "
                "ejemplo, puede decirte si el " + a("/producto/switch-poe-8-puertos-10-100-deltatech/", "switch PoE de 8 puertos")
                + " alcanza para las cámaras de tu cliente, o qué " + a("/categoria-producto/accesorios-computadoras/estuches-laptop/", "estuche")
                + " corresponde a cada tamaño de laptop.</p>"
            ),
        },
        {
            "h2": "El costo escondido de importar por tu cuenta",
            "html": (
                "<p>El precio de fábrica es solo el comienzo. Al producto hay que sumarle el flete internacional, el seguro, el "
                "agente de aduana, los tributos de nacionalización y el transporte desde el puerto o el aeropuerto hasta tu "
                "local. Y todo eso se paga antes de vender la primera unidad.</p>"
                "<p>Después vienen los riesgos que no aparecen en la cotización: una carga retenida por un documento, un lote con "
                "fallas que no puedes devolver fácil o un modelo que la fábrica descontinúa cuando recién lo estás haciendo "
                "conocido. Para una tienda de Cuenca con un solo local, absorber uno de esos golpes puede costar el margen de varios meses.</p>"
            ),
        },
        {
            "h2": "Qué preguntar antes de cambiar de proveedor",
            "html": (
                "<ul><li><strong>¿Importa directamente o le compra a otro?</strong> Pregunta por las marcas que trae y desde cuándo.</li>"
                "<li><strong>¿Tiene stock en el país?</strong> Un importador sin bodega te hace esperar como si importaras tú.</li>"
                "<li><strong>¿Cómo funciona la garantía?</strong> Plazo, procedimiento y si revisa por foto y video antes de pedir el envío.</li>"
                "<li><strong>¿Cuánto cuesta el flete a tu ciudad?</strong> Pídelo junto con la cotización.</li>"
                "<li><strong>¿Hay asesoría técnica?</strong> Alguien que confirme compatibilidades antes de facturar vale tanto como el precio.</li></ul>"
            ),
        },
        {
            "h2": "Cómo decidir a quién comprarle cada línea",
            "html": (
                "<ol><li><strong>Lista tus 20 productos más vendidos</strong> de los últimos tres meses.</li>"
                "<li><strong>Separa lo que rota cada semana</strong> de lo que vendes una vez al mes.</li>"
                "<li><strong>Compra al importador lo que rota</strong>, en pedidos quincenales o mensuales para repartir el flete.</li>"
                "<li><strong>Deja lo ocasional y lo urgente</strong> al distribuidor más cercano.</li>"
                "<li><strong>Revisa el margen real</strong> cada trimestre: precio de venta menos costo puesto en tu local, flete incluido.</li></ol>"
                "<p>Para empezar con el importador necesitas una cuenta comercial; los pasos están en "
                + a(P_CUENTA, "cómo crear tu cuenta comercial") + ".</p>"
            ),
        },
        {
            "h2": "Cuándo NO te conviene comprarle al importador",
            "html": (
                "<ul><li><strong>Si vendes muy poco de una línea:</strong> el flete de un pedido pequeño puede comerse la "
                "diferencia de precio.</li>"
                "<li><strong>Si vives del crédito del proveedor local:</strong> pregunta las condiciones antes de cambiar, "
                "porque el capital de trabajo también cuesta.</li>"
                "<li><strong>Si estás en Galápagos o en un cantón alejado</strong> y necesitas la pieza hoy: el distribuidor "
                "de tu zona gana por tiempo.</li></ul>"
            ),
        },
    ],
    "products": [9861, 10423, 6809, 7980, 12939, 12444],
    "cta_mid": {
        "title": "¿Quieres comparar tu costo actual?",
        "text": "Mándanos tus productos más vendidos y te decimos cuáles puedes traer directo del importador.",
        "wa_text": "Hola, vengo del artículo de importador directo vs distribuidor y quiero comparar precios para mi tienda",
    },
    "cta_end": {
        "title": "Compra al importador desde tu ciudad",
        "text": "Crea tu cuenta comercial y arma tu primer pedido con lo que más rota en tu tienda.",
        "wa_text": "Hola, vengo del artículo de importador directo vs distribuidor y quiero abrir una cuenta comercial",
    },
    "faq": [
        {"q": "¿Qué diferencia hay entre un importador y un distribuidor?",
         "a": "El importador compra en fábrica y trae el producto al país. El distribuidor le compra al importador y revende, con su propio margen encima."},
        {"q": "¿Me conviene importar por mi cuenta?",
         "a": "Solo si compras volúmenes grandes de pocas referencias y puedes inmovilizar capital por semanas. Para la mayoría de tiendas, comprar al importador da casi el mismo margen sin trámites."},
        {"q": "¿Puedo comprarle al importador si mi tienda es pequeña?",
         "a": "Sí, con una cuenta comercial. Conviene juntar varias líneas en un mismo pedido para que el flete pese menos."},
        {"q": "¿Quién responde la garantía si compro al importador?",
         "a": "El mismo importador, sin intermediarios. Guarda la factura y el empaque hasta probar el producto."},
    ],
    "fuentes": [
        "DATOS-CLIENTE.md (primeras importaciones en contenedor 2012, bodega 2022)",
        B + "/compras-al-por-mayor/cuenta-comercial-precios-distribuidor/",
        B + "/compras-al-por-mayor/tecnologia-por-mayor-envios-ecuador/",
    ],
})


def fusionar(n, hijo, padre, nuevo_h2=None):
    """Mete la sección `hijo` como H3 dentro de `padre` para dejar 5-7 H2 por artículo."""
    sp = next(x for x in SPECS if x["n"] == n)
    secs = sp["sections"]
    h = next(x for x in secs if x["h2"] == hijo)
    p = next(x for x in secs if x["h2"] == padre)
    p["html"] += f"<h3>{h['h2']}</h3>" + h["html"]
    if nuevo_h2:
        p["h2"] = nuevo_h2
    secs.remove(h)


fusionar(1, "2013 a 2015: nace Deltatech y llegan las primeras marcas internacionales",
         "2011 y 2012: una maleta, el país y los primeros contenedores",
         "2011 a 2015: una maleta, los primeros contenedores y Deltatech")
fusionar(1, "Qué trae hoy el importador: las cinco líneas del catálogo", "2026: la línea de seguridad con Tiandy y Control iD")
fusionar(5, "Redes, oficina y celulares: LB-Link, VT y 1Hora", "Almacenamiento y energía: Kingspec y APlus en el taller",
         "Kingspec, APlus, LB-Link, VT y 1Hora: taller, redes y oficina")
fusionar(9, "Cámaras WiFi Tiandy: para el cliente que no quiere cables", "Las gamas de Tiandy: AK, SK, LK y Tian")
fusionar(9, "Grabadores Tiandy: de 5 a 20 canales", "Cómo armar tu primer sistema Tiandy")
fusionar(13, "Cajas y bodegas: cuando el periférico está lejos de la PC", "Puestos con laptop: candados, soportes y bases de enfriamiento",
         "Puestos con laptop, cajas y bodegas: seguridad y alcance")
fusionar(13, "El área de TI: repuestos para no depender del técnico externo", "Qué pide cada sector")
fusionar(13, "Qué pedirle al proveedor cuando compras para una empresa", "Cómo compra una empresa sus accesorios sin quedarse corta")
fusionar(17, "El costo escondido de importar por tu cuenta", "Stock y tiempo: el importador carga el riesgo por ti")
fusionar(17, "Qué preguntar antes de cambiar de proveedor", "Cómo decidir a quién comprarle cada línea")


def main():
    os.makedirs(os.path.join(AQUI, "specs"), exist_ok=True)
    for s in SPECS:
        ruta = os.path.join(AQUI, "specs", f"{s['n']:02d}-{s['slug']}.json")
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(s, f, ensure_ascii=False, indent=2)
        print("escrito", os.path.relpath(ruta, AQUI), len(s["title"]), "car. título", len(s["meta_desc"]), "car. meta")


if __name__ == "__main__":
    main()
