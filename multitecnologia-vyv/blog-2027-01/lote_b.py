#!/usr/bin/env python3
"""Lote B (cámaras Tiandy) del mes 3 de Multitecnología VYV: n = 2, 6, 10, 14, 18.
Escribe specs/NN-slug.json. Datos técnicos: fichas de producto de la tienda (TC-…) y fichas oficiales Tiandy.
"""
import json, math, os

AQUI = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(AQUI, "specs"), exist_ok=True)
U = "https://multitecnologiavyv.com"
PROD = {p["id"]: p["url"] for p in json.load(open(os.path.join(AQUI, "productos.json")))}


def a(pid, texto):
    return f'<a href="{PROD[pid]}">{texto}</a>'


POST_IPVSAN = f'<a href="{U}/redes-y-seguridad/camaras-ip-vs-analogas/">'
POST_POE = f'<a href="{U}/redes-y-seguridad/switch-poe-camaras-ip/">'
POST_MEJORES = f'<a href="{U}/marcas-y-comparativas/mejores-camaras-de-seguridad-ecuador/">'
POST_CUENTA = f'<a href="{U}/compras-al-por-mayor/cuenta-comercial-precios-distribuidor/">'
POST_ENVIOS = f'<a href="{U}/compras-al-por-mayor/tecnologia-por-mayor-envios-ecuador/">'
CAT_IP = f'<a href="{U}/categoria-producto/vigilancia-y-seguridad/div-camaras-ip/">'
CAT_WIFI = f'<a href="{U}/categoria-producto/vigilancia-y-seguridad/camaras-wifi/">'
MARCA = f'<a href="{U}/marca/tiandy/">'

FICHAS_TIENDA = "Fichas de producto en la tienda"

specs = []

# ─── n=2 Portafolio de cámaras IP Tiandy ─────────────────────────────────────
specs.append({
    "n": 2,
    "slug": "camaras-ip-tiandy-domo-bala-turret-ptz",
    "title": "Cámaras IP Tiandy: domo, bala, turret o PTZ, cuál usar",
    "focus_kw": "cámaras IP Tiandy",
    "meta_desc": "Cómo elegir entre las cámaras IP Tiandy de formato bala, domo, turret y PTZ según el lugar, con modelos reales del portafolio y las gamas AK, SK y LK.",
    "excerpt": "Guía del portafolio de cámaras IP Tiandy por formato: bala, domo, turret, PTZ y modelos especiales, con el lugar donde rinde cada una y los modelos en stock.",
    "category": "Redes y seguridad",
    "tags": ["Tiandy", "cámaras IP", "cámara domo", "cámara bala", "cámara turret"],
    "featured": {"file": "img/camaras-ip-tiandy-domo-turret.webp",
                 "alt": "Cámaras IP Tiandy tipo turret y bala sobre una mesa con un NVR, cable de red azul y folletos de la línea AK"},
    "inline_image": {"pexels_query": "dome security camera ceiling office",
                     "alt": "Cámara de seguridad tipo domo instalada en el techo de una oficina", "after_section": 2},
    "intro_html": (
        "<p>Cuando un cliente pide «unas cámaras», casi nunca sabe qué formato necesita. Pregunta por precio y por si se ve de noche. "
        "La decisión del formato la tomas tú, y de ella dependen la altura de montaje, la protección contra golpes y lo que la cámara alcanza a ver.</p>"
        "<p>Esta guía ordena el portafolio de <strong>cámaras IP Tiandy</strong> por formato: bala, domo, turret, PTZ y los modelos especiales "
        "de doble lente, panorámica y ojo de pez. Usamos los modelos que tenemos en stock en Quito, con los datos de su ficha, para que elijas "
        "según el lugar y no según la foto del catálogo.</p>"),
    "sections": [
        {"h2": "La respuesta corta: el lugar decide el formato",
         "html": "<p>Bala para fachadas, patios y parqueaderos, donde la cámara se ve y disuade. Domo para techos interiores y lugares al alcance de la mano, "
                 "porque la cúpula protege contra golpes. Turret para aleros y pasillos, cuando quieres el tamaño de un domo sin la cúpula que refleja el infrarrojo. "
                 "PTZ cuando una persona va a mover la cámara y acercar la imagen en un área grande.</p>"
                 "<p>Dentro de cada formato, Tiandy separa sus cámaras en gamas: <strong>AK</strong> para entrada, <strong>SK</strong> para pequeña y mediana empresa "
                 "y <strong>LK</strong> para proyectos profesionales. El formato responde «dónde va»; la gama responde «cuánta analítica y resolución hace falta».</p>"},
        {"h2": "Bala: la cámara que se ve desde la calle",
         "html": "<p>La bala es el formato más instalado en exteriores. Su visera protege el lente de la lluvia y su forma alargada deja espacio para infrarrojos de mayor alcance. "
                 f"La {a(9488, 'TC-C321N de la gama AK')} trae 2 MP e infrarrojo de 30 m; la {a(9495, 'TC-C34QN Color Maker de la gama SK')} sube a 4 MP y 50 m de infrarrojo.</p>"
                 "<p>Úsala en fachadas, parqueaderos y cerramientos. Tiene un punto débil: queda a la vista y al alcance de quien quiera girarla, "
                 "así que móntala alto y con el cable protegido dentro de la pared o en tubería.</p>"},
        {"h2": "Domo y turret: parecidos por fuera, distintos de noche",
         "html": "<p>El <strong>domo</strong> esconde la lente detrás de una cúpula transparente. No se sabe hacia dónde apunta y aguanta golpes: "
                 f"la {a(9503, 'TC-C34KN antivandálica de 4 MP')} trae protección IP66 y es la que va en cajas, recepciones y pasillos de colegios.</p>"
                 "<p>La <strong>turret</strong> tiene la lente en una esfera sobre una base, sin cúpula. Como no hay plástico delante, el infrarrojo no rebota "
                 f"en la cúpula ni se ensucia la imagen nocturna con polvo o telarañas sobre ella. Tiandy clasifica la {a(12748, 'TC-C34XN Color Maker de 4 MP')} como turret. "
                 "Es la que conviene bajo aleros, en garajes y en pasillos donde nadie la alcanza con la mano.</p>"
                 "<ul><li><strong>Domo:</strong> al alcance del público, interiores, cuando importa que no se vea la dirección.</li>"
                 "<li><strong>Turret:</strong> fuera del alcance, cuando la imagen nocturna pesa más que la resistencia al golpe.</li></ul>"},
        {"h2": "Tabla para elegir el formato en obra",
         "html": "<table><thead><tr><th>Formato</th><th>Dónde rinde</th><th>Qué cuidar</th><th>Modelo Tiandy de referencia</th></tr></thead><tbody>"
                 "<tr><td>Bala</td><td>Fachadas, parqueaderos, patios</td><td>Altura de montaje y cable protegido</td><td>TC-C321N (AK), TC-C34QN (SK)</td></tr>"
                 "<tr><td>Domo</td><td>Cajas, recepciones, aulas</td><td>Reflejo del IR si la cúpula se raya o ensucia</td><td>TC-C34KN, TC-C32KS</td></tr>"
                 "<tr><td>Turret</td><td>Aleros, garajes, pasillos</td><td>Montarla fuera del alcance de la mano</td><td>TC-C34XN Color Maker</td></tr>"
                 "<tr><td>PTZ</td><td>Áreas grandes con operador</td><td>Energía PoE de mayor potencia y soporte firme</td><td>TC-H324S de 25X</td></tr>"
                 "<tr><td>Doble lente</td><td>Entradas con dos direcciones</td><td>Canales del NVR: cuenta como más de una imagen</td><td>TC-C38RN (2 × 4 MP)</td></tr>"
                 "<tr><td>Ojo de pez</td><td>Locales pequeños desde el centro del techo</td><td>Imagen deformada en los bordes</td><td>TC-C35VN de 1,4 mm</td></tr>"
                 "</tbody></table>"},
        {"h2": "PTZ y modelos especiales: cuándo salir de los tres formatos básicos",
         "html": f"<p>La PTZ gira, sube y acerca la imagen con zoom óptico. La {a(9492, 'TC-H324S')} trae zoom óptico de 25X e infrarrojo de hasta 150 m según su ficha. "
                 "Le dedicamos una guía completa sobre cuándo conviene y cómo elegir el zoom, porque mal ubicada sale cara y graba poco.</p>"
                 f"<p>Los modelos especiales resuelven casos puntuales: la {a(12678, 'cámara doble TC-C38RN')} trae dos lentes de 4 MP en un mismo cuerpo para cubrir dos direcciones "
                 f"desde un solo punto; la {a(9490, 'ojo de pez TC-C35VN')}, con lente de 1,4 mm, ve un local entero desde el centro del techo. "
                 f"Para ver todo el portafolio, revisa las {CAT_IP}cámaras IP de la tienda</a> o la página de la {MARCA}marca Tiandy</a>.</p>"},
        {"h2": "Cómo elegir formato y gama en cinco pasos",
         "html": "<ol><li><strong>Recorre el sitio con el cliente</strong> y marca cada punto: interior o exterior, altura posible y si queda al alcance del público.</li>"
                 "<li><strong>Define qué necesita ver</strong> en cada punto: presencia de personas, rostros en la puerta o placas en la entrada del parqueadero.</li>"
                 "<li><strong>Elige el formato</strong> con la tabla de arriba.</li>"
                 "<li><strong>Elige la gama:</strong> AK si basta con ver y grabar; SK si el cliente quiere alertas de cruce de línea o perímetro; LK para pliegos corporativos.</li>"
                 "<li><strong>Suma canales y energía</strong> en el NVR y el switch antes de cotizar.</li></ol>"
                 f"<p>Si el cliente todavía duda entre IP y análogo, la comparación está en {POST_IPVSAN}cámaras IP vs análogas</a>. "
                 "Despachamos desde Quito y enviamos a Guayaquil, Cuenca, Ambato y el resto del país.</p>"},
        {"h2": "Cuándo NO te conviene cada formato",
         "html": "<ul><li><strong>Bala en un local con techo bajo:</strong> queda al alcance y cualquiera la gira; ahí va un domo.</li>"
                 "<li><strong>Domo bajo la lluvia sin alero:</strong> las gotas sobre la cúpula arruinan la imagen nocturna; usa bala o turret.</li>"
                 "<li><strong>Turret en una caja de atención al público:</strong> se puede tapar o mover con la mano.</li>"
                 "<li><strong>PTZ sin nadie que la opere</strong> ni rondas programadas: mientras mira a un lado, el otro queda sin grabar.</li>"
                 "<li><strong>Ojo de pez para reconocer rostros</strong> lejos del centro: la deformación de los bordes no da detalle.</li></ul>"},
    ],
    "products": [9488, 9495, 9503, 12748, 9492, 12678],
    "cta_mid": {"title": "¿Armando una cotización con varios formatos?",
                "text": "Cuéntanos el sitio y te sugerimos el formato y la gama Tiandy para cada punto, con stock en Quito.",
                "wa_text": "Hola, vengo del artículo de cámaras IP Tiandy y quiero ayuda para elegir formatos"},
    "cta_end": {"title": "Cámaras IP Tiandy con precio de distribuidor",
                "text": "Crea tu cuenta comercial y ve los precios de bala, domo, turret y PTZ para tus proyectos.",
                "wa_text": "Hola, vengo del artículo de cámaras IP Tiandy, ¿me ayudan con una cotización?"},
    "faq": [
        {"q": "¿Qué diferencia hay entre una cámara domo y una turret?",
         "a": "El domo tiene la lente detrás de una cúpula transparente que resiste golpes y oculta la dirección. La turret no tiene cúpula, así que el infrarrojo no rebota y la imagen nocturna sale más limpia."},
        {"q": "¿Qué cámara Tiandy va mejor en exteriores?",
         "a": "La bala es la más usada en fachadas y parqueaderos, por su visera y su infrarrojo de mayor alcance. Revisa que la ficha indique IP66 o IP67 para lluvia y polvo."},
        {"q": "¿Qué significan AK, SK y LK en Tiandy?",
         "a": "Son las gamas de Tiandy: AK de entrada, SK para pequeña y mediana empresa y LK para proyectos profesionales. Cada gama tiene modelos en varios formatos."},
        {"q": "¿Puedo mezclar formatos en un mismo NVR?",
         "a": "Sí. El NVR recibe cámaras IP sin importar su forma; lo que cuenta son los canales, la resolución que decodifica y el ancho de banda de entrada."},
    ],
    "fuentes": [PROD[9488], PROD[9495], PROD[9503], PROD[12748], PROD[9492], PROD[12678], PROD[9490],
                "https://en.tiandy.com/ak-network-camera/",
                "https://ms.tiandy.com/spark/63692780.html",
                "https://www.tiandyecuador.com/productostiandy"],
})

# ─── n=6 Cámaras varifocales ─────────────────────────────────────────────────
specs.append({
    "n": 6,
    "slug": "camara-varifocal-vs-lente-fijo",
    "title": "Cámara varifocal: cuándo usarla en lugar de un lente fijo",
    "focus_kw": "cámara varifocal",
    "meta_desc": "Cuándo una cámara varifocal motorizada rinde más que un lente fijo de 2,8 mm: distancia, detalle por metro y los tres modelos Tiandy con lente motorizado.",
    "excerpt": "Qué resuelve una cámara varifocal, cómo calcular el detalle que necesitas a cierta distancia y cuándo un lente fijo alcanza. Con los modelos motorizados Tiandy.",
    "category": "Redes y seguridad",
    "tags": ["cámara varifocal", "lente motorizado", "Tiandy", "cámaras IP", "DORI"],
    "featured": {"pexels_query": "bullet security camera parking lot",
                 "alt": "Cámara de seguridad tipo bala vigilando un parqueadero"},
    "inline_image": {"pexels_query": "security camera lens close up",
                     "alt": "Primer plano del lente de una cámara de seguridad", "after_section": 2},
    "intro_html": (
        "<p>La queja más común después de entregar un sistema no es que la cámara no grabe. Es que grabó al ladrón y no se le ve la cara. "
        "Casi siempre el problema es la lente: una de 2,8 mm abarca mucho ángulo, pero a 15 metros una persona ocupa muy pocos píxeles.</p>"
        "<p>La <strong>cámara varifocal</strong> resuelve eso: cambias la distancia focal y cierras el encuadre sobre la zona que importa. "
        "Aquí explicamos cuándo vale la pena, cómo calcularlo con números y qué modelos Tiandy con lente motorizado tenemos en stock en Quito.</p>"),
    "sections": [
        {"h2": "La respuesta corta: varifocal cuando lo importante está lejos",
         "html": "<p>Si lo que necesitas ver está a menos de 6 u 8 metros, como la puerta de un local o una caja, una lente fija de 2,8 o 4 mm alcanza. "
                 "Si está más lejos, como el portón de una bodega, la entrada de un parqueadero o el fondo de un patio, la varifocal te deja acercar el encuadre "
                 "sin perder resolución, porque el acercamiento es óptico.</p>"
                 "<p>Las varifocales Tiandy que vendemos son <strong>motorizadas</strong>: el zoom y el enfoque se ajustan desde el NVR o el navegador, sin subir a la escalera "
                 "con un destornillador. Eso ahorra una visita cuando el cliente pide cambiar el encuadre.</p>"},
        {"h2": "El cálculo que decide: píxeles por metro",
         "html": "<p>La norma IEC 62676-4 define cuánto detalle hace falta según el objetivo, medido en píxeles por metro del ancho de la escena: "
                 "25 para detectar, unos 63 para observar, 125 para reconocer a alguien conocido y 250 para identificar a un desconocido.</p>"
                 "<p>La cuenta es simple: divide los píxeles horizontales de la cámara entre los píxeles por metro que necesitas. Una cámara de 2 MP (1.920 píxeles de ancho) "
                 "identifica en una escena de hasta 7,7 m de ancho. Con lente de 2,8 mm, la escena mide eso a pocos metros de la cámara; más lejos, se abre y el detalle cae.</p>"
                 "<table><thead><tr><th>Resolución horizontal</th><th>Ancho máximo para identificar (250 px/m)</th><th>Ancho máximo para reconocer (125 px/m)</th></tr></thead><tbody>"
                 "<tr><td>1.920 px (2 MP)</td><td>7,7 m</td><td>15,4 m</td></tr>"
                 "<tr><td>2.560 px (4 MP)</td><td>10,2 m</td><td>20,5 m</td></tr>"
                 "<tr><td>2.880 px (5 MP, 2880 × 1620)</td><td>11,5 m</td><td>23 m</td></tr>"
                 "</tbody></table>"
                 "<p>La varifocal sirve para llevar el ancho de la escena a esa medida en el punto donde va a pasar la persona.</p>"},
        {"h2": "Los modelos Tiandy con lente motorizado en stock",
         "html": "<p>Tenemos tres varifocales motorizadas Tiandy en stock. Estos son sus datos según la ficha de cada producto:</p>"
                 f"<ul><li>{a(9500, 'TC-C32UN')}: bala de 2 MP, lente motorizado de 2,8 a 12 mm, infrarrojo de 80 m, micrófono, microSD de hasta 512 GB, IP67 y consumo máximo de 7 W.</li>"
                 f"<li>{a(9506, 'TC-C35US')}: bala de 5 MP con carcasa metálica, lente motorizado de 2,7 a 13,5 mm, infrarrojo de 80 m, clasificación de personas y vehículos, IP67 y operación de -40 °C a 65 °C.</li>"
                 f"<li>{a(9507, 'TC-C35TS')}: 5 MP (2880 × 1620), lente de 2,7 a 13,5 mm, infrarrojo de 80 m, captura de rostros, IP67 y carcasa de metal.</li></ul>"
                 f"<p>Hay un cuarto modelo con lente de 2,8 a 12 mm, la {a(10389, 'TC-C34LQ de lectura de placas')}, pensada para la entrada vehicular y no para vigilancia general.</p>"},
        {"h2": "Dónde rinde una varifocal y dónde sobra",
         "html": "<p>Funciona en sitios donde la distancia de la cámara al punto de paso es larga y fija: el portón de una bodega en el sur de Quito, el acceso de una hacienda en Cayambe, "
                 "la rampa de un parqueadero en Guayaquil. En todos esos casos el lente fijo graba un plano general donde nadie es reconocible.</p>"
                 "<p>Sobra en un local de 5 metros de fondo o en una oficina: ahí cualquier lente cerrado deja puntos ciegos a los costados. "
                 f"Para esos casos van los domos de lente fijo que comparamos en {POST_MEJORES}mejores cámaras de seguridad en Ecuador</a>.</p>"},
        {"h2": "Cómo ajustar una varifocal en obra",
         "html": "<ol><li><strong>Mide la distancia</strong> de la cámara al punto donde la persona o el vehículo va a pasar.</li>"
                 "<li><strong>Calcula el ancho de escena</strong> que necesitas con la tabla de arriba.</li>"
                 "<li><strong>Instala y conecta</strong> con PoE; el lente motorizado se mueve con la cámara ya alimentada.</li>"
                 "<li><strong>Ajusta el zoom desde el NVR o el navegador</strong> hasta que el ancho del encuadre en ese punto coincida con tu cálculo.</li>"
                 "<li><strong>Usa el enfoque automático</strong> y revisa la imagen de noche, con el infrarrojo encendido: a veces el foco cambia.</li>"
                 "<li><strong>Graba una prueba</strong> con alguien caminando por el punto y revisa el video, no la vista en vivo.</li></ol>"
                 f"<p>Si vas a alimentar varias desde un switch, revisa el cálculo de potencia en {POST_POE}switch PoE para cámaras IP</a>.</p>"},
        {"h2": "Cuándo NO te conviene una cámara varifocal",
         "html": "<ul><li><strong>Necesitas ver todo el ambiente</strong> y no un punto: al cerrar el zoom pierdes los costados.</li>"
                 "<li><strong>El punto de interés cambia</strong> durante el día: ahí entra una PTZ con operador.</li>"
                 "<li><strong>La escena está a menos de 6 metros:</strong> una lente fija de 4 mm hace el trabajo.</li>"
                 "<li><strong>El cliente quiere leer placas:</strong> usa la cámara LPR, que está pensada para eso.</li></ul>"},
    ],
    "products": [9500, 9506, 9507, 10389, 9510],
    "cta_mid": {"title": "¿No sabes qué lente poner?",
                "text": "Mándanos la distancia y lo que necesitas ver, y te decimos si va fija o varifocal.",
                "wa_text": "Hola, vengo del artículo de cámara varifocal y quiero ayuda para elegir el lente"},
    "cta_end": {"title": "Varifocales Tiandy en stock en Quito",
                "text": "Crea tu cuenta comercial y ve precios de distribuidor en cámaras motorizadas de 2 y 5 MP.",
                "wa_text": "Hola, vengo del artículo de cámara varifocal, ¿me cotizan los modelos motorizados?"},
    "faq": [
        {"q": "¿Qué es una cámara varifocal?",
         "a": "Es una cámara con lente de distancia focal ajustable, por ejemplo de 2,8 a 12 mm. Permite abrir o cerrar el encuadre con zoom óptico, sin perder resolución."},
        {"q": "¿Qué diferencia hay entre varifocal y motorizada?",
         "a": "En la varifocal manual ajustas zoom y foco a mano en la cámara. En la motorizada lo haces desde el NVR o el navegador, con enfoque automático."},
        {"q": "¿Una varifocal reemplaza a una PTZ?",
         "a": "No. La varifocal se ajusta una vez y queda fija en ese encuadre. La PTZ gira y cambia de zona en cualquier momento."},
        {"q": "¿Cuántos megapíxeles necesito para identificar rostros a distancia?",
         "a": "Depende del ancho de la escena: para identificar se piden 250 píxeles por metro. Una cámara de 2 MP identifica en una escena de hasta 7,7 m de ancho."},
    ],
    "fuentes": [PROD[9500], PROD[9506], PROD[9507], PROD[10389],
                "https://whitepapers.axis.com/en/pixel-density-based-on-iec-62676-4-2014"],
})

# ─── n=10 Cámaras WiFi con NVR ───────────────────────────────────────────────
specs.append({
    "n": 10,
    "slug": "camara-wifi-con-nvr-tiandy",
    "title": "Cámara WiFi con NVR: cómo integrar cámaras Tiandy",
    "focus_kw": "cámara WiFi con NVR",
    "meta_desc": "Cómo conectar una cámara WiFi Tiandy a un NVR Tiandy en la misma red: requisitos, señal de 2,4 GHz, ancho de banda, energía y respaldo en microSD.",
    "excerpt": "Paso a paso para centralizar cámaras WiFi Tiandy en un NVR Tiandy: misma red, cobertura de 2,4 GHz, ancho de banda del grabador y cuándo es mejor tirar cable.",
    "category": "Redes y seguridad",
    "tags": ["cámara WiFi", "NVR", "Tiandy", "EasyLive Plus", "videovigilancia"],
    "featured": {"pexels_query": "wifi security camera home wall",
                 "alt": "Cámara de seguridad WiFi instalada en la pared de una casa"},
    "inline_image": {"pexels_query": "network video recorder monitor surveillance",
                     "alt": "Monitor con varias cámaras de vigilancia grabadas por un NVR", "after_section": 2},
    "intro_html": (
        "<p>El cliente compró dos cámaras WiFi para la casa, después tres para el negocio, y ahora tiene cinco apps, cinco microSD y ninguna grabación ordenada. "
        "La pregunta llega por WhatsApp: ¿se pueden juntar todas en un grabador?</p>"
        "<p>Con Tiandy, sí. Las cámaras WiFi de la marca se agregan a un NVR Tiandy siempre que estén en la misma red. Aquí va cómo integrar una "
        "<strong>cámara WiFi con NVR</strong>, qué revisar en la red antes de prometerlo y cuándo es mejor tender cable.</p>"),
    "sections": [
        {"h2": "La respuesta corta: misma red, un canal por cámara",
         "html": "<p>La cámara WiFi se conecta al router; el NVR se conecta al mismo router por cable. Desde el NVR buscas la cámara en la red local, la agregas con su usuario y clave, "
                 "y queda grabando en el disco duro como cualquier cámara IP. Cada cámara WiFi ocupa un canal del NVR, igual que una cableada.</p>"
                 "<p>Lo que cambia es el camino: la imagen viaja por el aire hasta el router y de ahí al grabador. Si la señal WiFi es débil, el NVR graba cortes. "
                 "Por eso el trabajo real está en la red, no en el grabador.</p>"},
        {"h2": "Qué cámaras WiFi Tiandy tenemos y qué trae cada una",
         "html": "<table><thead><tr><th>Modelo</th><th>Uso</th><th>Datos de la ficha</th></tr></thead><tbody>"
                 f"<tr><td>{a(12777, 'TC-C32QN WiFi bala')}</td><td>Exterior</td><td>2 MP, IR 50 m y luz blanca 15 m, IP67, puerto RJ45, ONVIF S/T, 12 V con 7,5 W máximo, microSD 512 GB</td></tr>"
                 f"<tr><td>{a(12772, 'TC-H333D PT exterior')}</td><td>Exterior con giro</td><td>3 MP (2304 × 1296), IR 30 m, luz blanca 15 m, IP66, WiFi o RJ45, auto-tracking</td></tr>"
                 f"<tr><td>{a(12766, 'TC-H322N PT interior')}</td><td>Interior</td><td>2 MP, giro de 350° horizontal y 90° vertical, IR 15 m, audio de dos vías</td></tr>"
                 f"<tr><td>{a(12750, 'TC-H322A tipo astronauta')}</td><td>Interior</td><td>2 MP, lente de 4 mm, 74°, alimentación 5 V por USB tipo C</td></tr>"
                 "</tbody></table>"
                 "<p>Todas trabajan en la banda de 2,4 GHz (802.11 b/g/n) y se configuran con la app EasyLive Plus. "
                 f"El resto del catálogo está en {CAT_WIFI}cámaras WiFi</a>.</p>"},
        {"h2": "Antes de prometer: revisa la señal y el ancho de banda",
         "html": "<p>La ficha de la TC-C32QN indica una tasa de bits de hasta 4 Mbps. Cinco cámaras así suman 20 Mbps que tienen que pasar por el aire de forma continua, día y noche. "
                 "La velocidad nominal del router («300 Mbps») no es lo que llega a cada cámara: las paredes, la distancia y los equipos vecinos en 2,4 GHz la reducen.</p>"
                 "<ul><li><strong>Mide la señal</strong> en el punto exacto donde va la cámara, con el celular conectado a la misma red.</li>"
                 "<li><strong>Cuenta las paredes:</strong> en casas de Quito con muros de bloque o ladrillo, dos paredes ya bajan mucho la señal.</li>"
                 "<li><strong>Revisa el NVR:</strong> el ancho de banda de entrada debe superar la suma de todas las cámaras. Un NVR AK recibe hasta 60 Mbps según su ficha.</li></ul>"},
        {"h2": "Cómo agregar una cámara WiFi Tiandy al NVR",
         "html": "<ol><li><strong>Configura la cámara en la app EasyLive Plus</strong> y conéctala al WiFi del cliente.</li>"
                 "<li><strong>Reserva su IP en el router</strong> para que no cambie al reiniciarse y el NVR no la pierda.</li>"
                 "<li><strong>Conecta el NVR al mismo router</strong> por cable, en la misma red local.</li>"
                 "<li><strong>Busca dispositivos desde el NVR</strong>, elige la cámara y escribe su usuario y clave.</li>"
                 "<li><strong>Configura la grabación</strong>: continua o por movimiento, y el flujo principal en H.265 para ahorrar disco.</li>"
                 "<li><strong>Deja la microSD puesta</strong> como respaldo: la TC-C32QN lista ANR, que completa en el NVR lo grabado en la tarjeta durante un corte de red.</li></ol>"
                 f"<p>Para un sistema de cuatro canales, el {a(9510, 'NVR AK R3104')} admite hasta cuatro cámaras IP y discos de hasta 8 TB.</p>"},
        {"h2": "Energía: inalámbrica no significa sin cable",
         "html": "<p>La cámara WiFi no necesita cable de datos, pero sí energía. La bala exterior pide 12 V y la astronauta, 5 V por USB tipo C con su adaptador. "
                 "En un local de Ambato o una casa en Ibarra, eso suele decidir la ubicación más que la señal: la cámara va donde hay un tomacorriente cerca.</p>"
                 "<p>Si de todos modos vas a llevar energía con cable hasta la cámara, evalúa tender UTP: una cámara PoE lleva datos y energía por el mismo cable "
                 f"y no depende del WiFi. La comparación está en {POST_IPVSAN}cámaras IP vs análogas</a> y el cálculo de puertos en {POST_POE}switch PoE para cámaras IP</a>.</p>"},
        {"h2": "Cuándo NO te conviene una cámara WiFi con NVR",
         "html": "<ul><li><strong>Bodegas o galpones grandes:</strong> la distancia al router hace que la señal no alcance; tiende cable.</li>"
                 "<li><strong>Más de cuatro o cinco cámaras en el mismo router:</strong> el tráfico continuo satura la red del cliente.</li>"
                 "<li><strong>Sitios donde la grabación tiene que ser continua sin cortes</strong>, como cajas o accesos: ahí va cable.</li>"
                 "<li><strong>Exteriores sin tomacorriente</strong> cerca: si igual hay que tender cable, mejor que sea UTP con PoE.</li></ul>"},
    ],
    "products": [12777, 12772, 12766, 12750, 9510, 11563],
    "cta_mid": {"title": "¿Tu cliente tiene cámaras WiFi sueltas?",
                "text": "Te ayudamos a elegir el NVR Tiandy para centralizarlas y te decimos qué revisar en la red.",
                "wa_text": "Hola, vengo del artículo de cámara WiFi con NVR y quiero centralizar cámaras Tiandy"},
    "cta_end": {"title": "Cámaras WiFi y NVR Tiandy en Quito",
                "text": "Crea tu cuenta comercial y ve precios de distribuidor en cámaras WiFi, NVR y routers.",
                "wa_text": "Hola, vengo del artículo de cámara WiFi con NVR, ¿me ayudan con una cotización?"},
    "faq": [
        {"q": "¿Se puede conectar una cámara WiFi a un NVR?",
         "a": "Sí, si la cámara y el NVR están en la misma red local. Con Tiandy, las cámaras WiFi de la marca se agregan a un NVR Tiandy como cualquier cámara IP."},
        {"q": "¿La cámara WiFi ocupa un puerto PoE del NVR?",
         "a": "No ocupa el puerto, porque llega por la red a través del router. Sí ocupa uno de los canales del grabador."},
        {"q": "¿Qué pasa si se cae el WiFi?",
         "a": "El NVR deja de recibir imagen de esa cámara mientras dure el corte. Si la cámara tiene microSD y soporta ANR, guarda ese tramo y lo completa al volver la red."},
        {"q": "¿Las cámaras WiFi Tiandy funcionan en 5 GHz?",
         "a": "Las que tenemos en stock indican WiFi de 2,4 GHz en su ficha. Asegúrate de que el router del cliente tenga esa banda activa."},
    ],
    "fuentes": [PROD[12777], PROD[12772], PROD[12766], PROD[12750], PROD[9510], "https://www.tiandyecuador.com/productostiandy"],
})

# ─── n=14 Cámaras PTZ ────────────────────────────────────────────────────────
def hfov(ancho, d):
    return 2 * math.degrees(math.atan(ancho / 2 / d))


filas = ""
for d in (20, 50, 100, 150):
    filas += (f"<tr><td>{d} m</td><td>{hfov(1920/250, d):.1f}°</td><td>{hfov(1920/125, d):.1f}°</td></tr>")
filas = filas.replace(".", ",")

specs.append({
    "n": 14,
    "slug": "camara-ptz-como-elegir-zoom",
    "title": "Cámara PTZ: cuándo conviene una y cómo elegir el zoom",
    "focus_kw": "cámara PTZ",
    "meta_desc": "Cuándo una cámara PTZ se justifica, cómo calcular el zoom que necesitas para identificar a cierta distancia y qué energía PoE pide. Con modelos Tiandy.",
    "excerpt": "Guía de cámaras PTZ: en qué proyectos se justifican, el cálculo del ángulo que necesitas para identificar a 50 o 100 metros, la energía PoE y los modelos Tiandy.",
    "category": "Redes y seguridad",
    "tags": ["cámara PTZ", "zoom óptico", "Tiandy", "PoE", "videovigilancia"],
    "featured": {"pexels_query": "ptz security camera on pole",
                 "alt": "Cámara PTZ de seguridad montada en lo alto de un poste"},
    "inline_image": {"pexels_query": "security monitoring control room screens",
                     "alt": "Operador frente a pantallas de un centro de monitoreo", "after_section": 2},
    "intro_html": (
        "<p>La PTZ es la cámara que todos quieren en la cotización y pocos saben aprovechar. Gira, sube y acerca con zoom óptico, pero solo mira hacia un lado a la vez. "
        "Si nadie la opera ni tiene rondas programadas, graba el cielo mientras pasa algo abajo.</p>"
        "<p>Esta guía de <strong>cámara PTZ</strong> es para el instalador que tiene que justificar una: en qué proyectos se paga sola, cómo calcular el zoom con números "
        "y qué pide de energía. Los ejemplos son modelos Tiandy que tenemos en Quito.</p>"),
    "sections": [
        {"h2": "La respuesta corta: PTZ cuando hay área grande y alguien mirando",
         "html": "<p>Una PTZ se justifica en parqueaderos grandes, patios de maniobra, conjuntos habitacionales con guardianía y centros de monitoreo, "
                 "donde un operador sigue lo que pasa y acerca la imagen. También sirve con rondas automáticas por puntos predefinidos, aunque con huecos entre punto y punto.</p>"
                 "<p>La regla práctica: la PTZ <strong>complementa</strong> a las cámaras fijas, no las reemplaza. Las fijas graban todo el tiempo cada zona; la PTZ acerca cuando hace falta.</p>"},
        {"h2": "Los modelos PTZ de Tiandy en stock",
         "html": f"<p>La {a(9492, 'TC-H324S')} es la PTZ de referencia: 2 MP a 30 cuadros por segundo, zoom óptico de 25X, infrarrojo de hasta 150 m, microSD de hasta 512 GB, "
                 "detección de hasta 32 rostros en la escena y clasificación de personas y vehículos. Opera de -30 °C a 65 °C, es IP66 y se alimenta con 12 V o PoE IEEE 802.3at.</p>"
                 f"<p>Para proyectos más grandes está la {a(9494, 'TC-H366V panorámica')}: combina una vista panorámica de 3840 × 1568 con una PTZ de 4 MP y zoom de 25X, "
                 "y se alimenta con PoE IEEE 802.3bt. La panorámica graba el área completa mientras la PTZ acerca, así que cubre el hueco que deja una PTZ sola.</p>"},
        {"h2": "Cómo calcular el zoom: el ángulo que necesitas",
         "html": "<p>La norma IEC 62676-4 pide 250 píxeles por metro para identificar a una persona y 125 para reconocerla. Con 1.920 píxeles horizontales, "
                 "la escena puede medir 7,7 m de ancho para identificar y 15,4 m para reconocer. De ahí sale el ángulo horizontal que la cámara tiene que cerrar a cada distancia:</p>"
                 "<table><thead><tr><th>Distancia al objetivo</th><th>Ángulo para identificar (2 MP)</th><th>Ángulo para reconocer (2 MP)</th></tr></thead><tbody>"
                 + filas +
                 "</tbody></table>"
                 "<p>Compara esa columna con el ángulo horizontal en tele que trae la ficha de la PTZ. Si el ángulo mínimo de la cámara es mayor que el de la tabla, "
                 "a esa distancia no vas a identificar. El alcance del infrarrojo es otro dato: 150 m de IR no significan identificar a 150 m.</p>"
                 "<p>Un ejemplo: el guardia de un conjunto en Cumbayá necesita identificar a quien llega al portón, a 100 m de la cámara. Según la tabla, la PTZ de 2 MP tiene que cerrar su ángulo a unos 4,4°. Si solo necesita reconocer a los residentes, basta con 8,8°. Ese dato, y no el número de aumentos, es el que defines antes de elegir el modelo.</p>"},
        {"h2": "Energía y montaje: lo que se olvida en la cotización",
         "html": "<p>Una PTZ consume mucho más que una cámara fija, por los motores y el infrarrojo. La TC-H324S pide PoE 802.3at (PoE+), así que el puerto del switch "
                 "tiene que entregar esa potencia; un puerto 802.3af de una cámara fija no alcanza. La panorámica pide 802.3bt, que pocos switches tienen: "
                 "revisa la ficha del switch antes de cotizar o usa la fuente de 12 V cuando la ficha lo permita.</p>"
                 f"<p>Los detalles del cálculo de potencia están en {POST_POE}switch PoE para cámaras IP</a>. En montaje, usa poste o brazo firme: "
                 "con el zoom al máximo, cualquier vibración del viento en una loma de Quito o en la costa de Manta se ve como imagen temblando.</p>"},
        {"h2": "Cómo dejar una PTZ funcionando bien",
         "html": "<ol><li><strong>Define los puntos predefinidos</strong> (presets) con el cliente: portón, caja, rampa, zona de carga.</li>"
                 "<li><strong>Programa una ronda</strong> con tiempos de permanencia razonables en cada punto.</li>"
                 "<li><strong>Activa la clasificación de personas y vehículos</strong> para que las alertas no salten por árboles o sombras.</li>"
                 "<li><strong>Configura la posición de reposo</strong>: a dónde vuelve la cámara cuando el operador la suelta.</li>"
                 "<li><strong>Pon la microSD</strong> como respaldo del NVR.</li>"
                 "<li><strong>Capacita al operador</strong> en el joystick o en la app; sin eso, la PTZ queda quieta en un punto.</li></ol>"
                 f"<p>Para el resto de cámaras del proyecto, revisa las {CAT_IP}cámaras IP Tiandy</a> en la tienda.</p>"},
        {"h2": "Cuándo NO te conviene una cámara PTZ",
         "html": "<ul><li><strong>Nadie la va a operar</strong> y el cliente necesita grabar todo el tiempo cada zona: usa varias fijas.</li>"
                 "<li><strong>El área es pequeña</strong>, como un local o una oficina: una fija de lente amplio ve todo sin moverse.</li>"
                 "<li><strong>El punto a vigilar está fijo y lejos:</strong> una varifocal motorizada lo resuelve con menos energía.</li>"
                 "<li><strong>La red no tiene PoE+</strong> ni hay forma de llevar 12 V al poste.</li></ul>"},
    ],
    "products": [9492, 9494, 9500, 7976, 12822],
    "cta_mid": {"title": "¿Te pidieron una PTZ?",
                "text": "Dinos la distancia y lo que hay que ver, y te ayudamos a comprobar si la PTZ alcanza.",
                "wa_text": "Hola, vengo del artículo de cámara PTZ y quiero ayuda para elegir el zoom"},
    "cta_end": {"title": "Cámaras PTZ Tiandy en stock",
                "text": "Crea tu cuenta comercial y ve precios de distribuidor en PTZ, NVR y switches PoE.",
                "wa_text": "Hola, vengo del artículo de cámara PTZ, ¿me ayudan con una cotización?"},
    "faq": [
        {"q": "¿Qué significa PTZ?",
         "a": "Pan, tilt y zoom: la cámara gira en horizontal, sube y baja, y acerca la imagen con zoom óptico. Se controla desde el NVR, la app o un joystick."},
        {"q": "¿Qué zoom necesito en una cámara PTZ?",
         "a": "Depende de la distancia y del detalle. Calcula el ángulo que necesitas con la regla de píxeles por metro y compáralo con el ángulo en tele de la ficha."},
        {"q": "¿Una PTZ se puede alimentar por PoE?",
         "a": "Sí, si el switch entrega la potencia que pide. La TC-H324S pide PoE 802.3at, más que una cámara fija, y también acepta 12 V."},
        {"q": "¿La PTZ graba todo lo que pasa?",
         "a": "Graba lo que tiene en el encuadre en cada momento. Por eso conviene combinarla con cámaras fijas o con un modelo panorámico."},
    ],
    "fuentes": [PROD[9492], PROD[9494], "https://whitepapers.axis.com/en/pixel-density-based-on-iec-62676-4-2014",
                "https://www.tiandyecuador.com/productostiandy"],
})

# ─── n=18 NVR: canales y disco ───────────────────────────────────────────────
def dias(n, mbps, tb):
    gb_dia = n * mbps * 10.8
    return gb_dia, int(tb * 1000 // gb_dia)


casos = [(4, 2, 8), (8, 2, 8), (8, 4, 8), (10, 4, 10), (20, 4, 10), (20, 4, 20)]
filas18 = ""
for n, m, tb in casos:
    g, d = dias(n, m, tb)
    gtxt = f"{g:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")
    filas18 += f"<tr><td>{n}</td><td>{m} Mbps</td><td>{gtxt} GB</td><td>{tb} TB</td><td>{d} días</td></tr>"

specs.append({
    "n": 18,
    "slug": "como-elegir-nvr-canales-disco-duro",
    "title": "Cómo elegir NVR: cuántos canales y cuánto disco duro",
    "focus_kw": "cómo elegir NVR",
    "meta_desc": "Cómo elegir NVR: canales, ancho de banda de entrada y el cálculo del disco duro según bitrate y días de grabación, con tabla de supuestos y modelos Tiandy.",
    "excerpt": "Cómo elegir un NVR por canales y ancho de banda, y cómo calcular el disco duro con la fórmula bitrate por horas, con una tabla de días de grabación.",
    "category": "Redes y seguridad",
    "tags": ["NVR", "disco duro", "Tiandy", "grabación", "cámaras IP"],
    "featured": {"pexels_query": "network video recorder security system",
                 "alt": "Grabador de video en red conectado a un sistema de cámaras"},
    "inline_image": {"pexels_query": "hard disk drive close up",
                     "alt": "Disco duro abierto visto de cerca", "after_section": 3},
    "intro_html": (
        "<p>El cliente pregunta cuántos días guarda el grabador y la respuesta honesta es «depende». Depende de cuántas cámaras, de su resolución, de la compresión "
        "y de si graban todo el día o solo con movimiento. Con esos datos, la cuenta se hace en un minuto.</p>"
        "<p>Esta guía explica <strong>cómo elegir NVR</strong> por canales y ancho de banda, y cómo calcular el disco duro con una fórmula que puedes repetir en cada cotización. "
        "Los supuestos van declarados: los números finales dependen de la configuración real de las cámaras.</p>"),
    "sections": [
        {"h2": "La respuesta corta: canales con margen, ancho de banda y disco",
         "html": "<p>Elige el NVR con al menos un 25 % más de canales que las cámaras de hoy, porque el cliente casi siempre amplía. Después revisa que el ancho de banda de entrada "
                 "supere la suma de los bitrates de todas las cámaras. Por último, calcula el disco según los días que el cliente quiere guardar.</p>"
                 "<p>El error más común es mirar solo los canales. Un NVR de 20 canales con 100 Mbps de entrada no recibe 20 cámaras que envían 8 Mbps cada una.</p>"},
        {"h2": "Los NVR Tiandy por canales, entrada y disco",
         "html": "<table><thead><tr><th>Modelo</th><th>Canales</th><th>Entrada</th><th>Discos</th></tr></thead><tbody>"
                 f"<tr><td>{a(9510, 'R3104 AK')}</td><td>4 (4 PoE)</td><td>60 Mbps</td><td>1, hasta 8 TB</td></tr>"
                 f"<tr><td>{a(12803, 'R3105 SK IA')}</td><td>5</td><td>60 Mbps</td><td>1, hasta 8 TB</td></tr>"
                 f"<tr><td>{a(12817, 'R3110 IA')}</td><td>10</td><td>60 Mbps</td><td>1, hasta 10 TB</td></tr>"
                 f"<tr><td>{a(12822, 'R3120-2MC IA')}</td><td>20</td><td>100 Mbps</td><td>1, hasta 10 TB</td></tr>"
                 f"<tr><td>{a(9509, 'R3220-4HA')}</td><td>20</td><td>160 Mbps</td><td>2, hasta 10 TB cada uno</td></tr>"
                 f"<tr><td>{a(9512, 'R3240-4HB IA')}</td><td>40</td><td>400 Mbps (200 con IA activa)</td><td>2</td></tr>"
                 "</tbody></table>"
                 "<p>Datos tomados de la ficha de cada producto. Fíjate en el R3240: con las funciones de inteligencia artificial encendidas, su entrada baja a la mitad.</p>"},
        {"h2": "La fórmula del disco: bitrate por horas",
         "html": "<p>Un megabit por segundo durante un día ocupa 1 × 86.400 segundos ÷ 8 = 10.800 megabytes, unos <strong>10,8 GB por día</strong>. Entonces:</p>"
                 "<ul><li><strong>GB por día</strong> = número de cámaras × bitrate en Mbps × 10,8.</li>"
                 "<li><strong>Días de grabación</strong> = capacidad del disco en GB ÷ GB por día.</li>"
                 "<li><strong>Disco necesario</strong> = GB por día × días que pide el cliente.</li></ul>"
                 "<p>El bitrate sale de la configuración de cada cámara, no de un catálogo. Como referencia, la ficha de la cámara WiFi Tiandy TC-C32QN indica de 32 kbps a 4 Mbps. "
                 "Después de instalar, revisa en el NVR el bitrate real que llega de cada cámara y rehace la cuenta.</p>"},
        {"h2": "Tabla de días de grabación con supuestos declarados",
         "html": "<p>Supuestos: grabación continua las 24 horas, bitrate constante, 1 TB = 1.000 GB y sin descontar el espacio que se pierde al formatear. "
                 "2 Mbps es un valor de trabajo para 2 MP en H.265 y 4 Mbps para 4 MP; no son cifras del fabricante.</p>"
                 "<table><thead><tr><th>Cámaras</th><th>Bitrate por cámara</th><th>GB por día</th><th>Disco</th><th>Días aprox.</th></tr></thead><tbody>"
                 + filas18 +
                 "</tbody></table>"
                 "<p>Si las cámaras graban solo con movimiento, los días suben, pero no se puede saber cuánto sin medir: una bodega de noche casi no graba y una caja de supermercado graba todo el día.</p>"},
        {"h2": "Cómo elegir el NVR paso a paso",
         "html": "<ol><li><strong>Cuenta las cámaras</strong> de hoy y las que el cliente piensa sumar.</li>"
                 "<li><strong>Define resolución y compresión</strong> de cada una; usa H.265 o S+265 en el flujo principal.</li>"
                 "<li><strong>Suma los bitrates</strong> y compáralos con la entrada del NVR, dejando margen.</li>"
                 "<li><strong>Pregunta cuántos días</strong> quiere guardar el cliente y calcula el disco con la fórmula.</li>"
                 "<li><strong>Revisa el máximo por bahía</strong> del NVR: si el disco calculado no cabe, sube a un modelo de dos bahías.</li>"
                 "<li><strong>Verifica la decodificación</strong> si el cliente quiere ver muchas cámaras a la vez en un monitor.</li></ol>"
                 f"<p>Si el NVR no trae PoE, suma un switch; el cálculo está en {POST_POE}switch PoE para cámaras IP</a>. "
                 f"Enviamos los NVR desde Quito a Cuenca, Loja, Guayaquil y el resto del país, como contamos en {POST_ENVIOS}envíos de tecnología por mayor</a>.</p>"},
        {"h2": "Cuándo NO te conviene el NVR más grande",
         "html": "<ul><li><strong>El cliente tiene cuatro cámaras y no piensa crecer:</strong> un NVR de 20 canales es gasto sin uso.</li>"
                 "<li><strong>Necesitas más días, no más canales:</strong> busca un modelo con dos bahías en lugar de más canales.</li>"
                 "<li><strong>Las cámaras están en sitios separados:</strong> a veces conviene un NVR pequeño por sede en lugar de uno central.</li>"
                 "<li><strong>No vas a usar la analítica:</strong> los modelos con IA cuestan más y, en algunos, la IA reduce la entrada.</li></ul>"},
    ],
    "products": [9510, 12803, 12817, 12822, 9509, 9512],
    "cta_mid": {"title": "¿Calculando el disco de un proyecto?",
                "text": "Mándanos cuántas cámaras, resolución y días, y te ayudamos a elegir el NVR Tiandy.",
                "wa_text": "Hola, vengo del artículo de cómo elegir NVR y quiero ayuda con el cálculo"},
    "cta_end": {"title": "NVR Tiandy de 4 a 40 canales",
                "text": "Crea tu cuenta comercial y ve precios de distribuidor en grabadores Tiandy.",
                "wa_text": "Hola, vengo del artículo de cómo elegir NVR, ¿me ayudan con una cotización?"},
    "faq": [
        {"q": "¿Cuántos días graba un disco de 8 TB?",
         "a": "Depende del bitrate. Con cuatro cámaras a 2 Mbps en grabación continua, unos 92 días; con ocho cámaras a 4 Mbps, unos 23 días."},
        {"q": "¿Qué es el ancho de banda de entrada de un NVR?",
         "a": "Es el máximo de video que el grabador puede recibir de todas las cámaras juntas. La suma de los bitrates tiene que quedar por debajo de esa cifra."},
        {"q": "¿Cuántos canales necesito?",
         "a": "Uno por cámara, más un margen para ampliar. Las cámaras de doble lente o panorámicas pueden ocupar más de un canal."},
        {"q": "¿Grabar por movimiento ahorra disco?",
         "a": "Sí, porque solo graba cuando pasa algo. Cuánto ahorra depende del sitio, así que conviene medirlo después de una semana de uso."},
    ],
    "fuentes": [PROD[9510], PROD[12803], PROD[12817], PROD[12822], PROD[9509], PROD[9512], PROD[12777],
                "https://en.tiandy.com/ak-nvr/63693200.html"],
})

# ─── Secciones adicionales (se insertan antes de «Cuándo NO…») ───────────────
EXTRA = {
    2: [{"h2": "Color Maker, Starlight y Polar Day: qué dicen los nombres",
         "html": "<p>Además del formato, en el nombre de cada cámara Tiandy aparece la tecnología de imagen nocturna. Conviene leerla antes de cotizar:</p>"
                 f"<ul><li><strong>Color Maker:</strong> modelos que combinan infrarrojo con luz blanca de apoyo para dar imagen a color en la noche, como la {a(9486, 'TC-C321N Color Maker')} de la gama AK.</li>"
                 f"<li><strong>Starlight:</strong> sensores pensados para poca luz, como la {a(12807, 'TC-C324S de 2 MP con IR de 50 m')}.</li>"
                 "<li><strong>Polar Day:</strong> el nombre que Tiandy usa en modelos para muy baja luz; la ficha de la PTZ panorámica TC-H366V indica 0,0001 lux.</li></ul>"
                 "<p>En un parqueadero de Quito con alumbrado público, Color Maker suele dar color sin encender la luz blanca. En una finca sin luz, el infrarrojo hace el trabajo y la imagen sale en blanco y negro.</p>"}],
    6: [{"h2": "Lo que cambia al cerrar el zoom: luz, foco e infrarrojo",
         "html": "<p>Cerrar el zoom tiene un costo que conviene conocer antes de prometer resultados. En las lentes varifocales, la apertura se cierra a medida que aumenta la distancia focal: "
                 "entra menos luz y, de noche, la imagen se oscurece o sube el ruido. Por eso las tres varifocales Tiandy traen infrarrojo de 80 m, más del doble de los 30 m de una cámara fija de entrada.</p>"
                 "<p>También cambia la profundidad de campo. Con la lente cerrada, solo un tramo de la escena queda nítido; lo que está mucho más cerca o más lejos sale desenfocado. "
                 "Enfoca en el punto exacto por donde pasa la persona, no en el fondo.</p>"
                 "<ul><li><strong>Bodega con alumbrado:</strong> la imagen nocturna se mantiene en color o con poco ruido.</li>"
                 "<li><strong>Campo abierto sin luz,</strong> como un cerramiento en Machachi: depende del infrarrojo; prueba la imagen a la distancia real antes de entregar.</li>"
                 "<li><strong>Cámara contra la luz</strong> de un portón abierto: revisa el ajuste de contraluz desde la interfaz.</li></ul>"}],
    10: [{"h2": "Una red aparte para las cámaras: cuándo vale la pena",
          "html": "<p>Si el negocio del cliente usa el mismo router para la caja, las computadoras y el WiFi de los clientes, las cámaras compiten con todo ese tráfico. "
                  "En una cafetería de Cuenca o un local en el centro de Quito, a la hora pico la imagen se corta justo cuando más gente hay.</p>"
                  f"<p>Una solución sencilla es poner un router o punto de acceso dedicado solo a las cámaras y al NVR, como el {a(11563, 'router LB-Link WR450H')}, "
                  "conectado por cable a la red principal. Así el tráfico de video queda separado y es más fácil revisar fallas.</p>"
                  "<ul><li><strong>Nombre de red propio</strong> para las cámaras, con clave distinta a la de los clientes.</li>"
                  "<li><strong>Router cerca de las cámaras</strong> y NVR por cable a ese router.</li>"
                  "<li><strong>Canal de 2,4 GHz menos ocupado</strong>: revísalo con una app de análisis WiFi en el celular.</li></ul>"},
         {"h2": "Una sola app para ver todo: el NVR como centro",
          "html": "<p>La ventaja que más valora el cliente aparece después de la instalación. En lugar de abrir cada cámara por separado en el celular, agrega el NVR a EasyLive Plus "
                  "y ve todas las cámaras, WiFi y cableadas, desde un solo equipo. Las fichas de los NVR Tiandy indican acceso P2P y compatibilidad con EasyLive Plus.</p>"
                  "<p>La grabación también queda en un solo disco duro, con búsqueda por fecha y hora. Si un día se pierde la microSD de una cámara, el video sigue en el NVR.</p>"}],
    14: [{"h2": "Zoom óptico contra zoom digital",
          "html": "<p>El número que importa en una PTZ es el zoom <strong>óptico</strong>: el lente se mueve y la cámara capta más detalle del objeto lejano con todos sus píxeles. "
                  "El zoom digital solo amplía la imagen ya captada; los píxeles se ven más grandes, pero no aparece información nueva.</p>"
                  "<p>Cuando compares fichas, separa los dos valores. La TC-H324S indica 25X ópticos; ese es el dato que usas en el cálculo de la tabla. "
                  "Un zoom digital alto sirve para mirar en vivo, no para identificar a alguien en una grabación.</p>"},
         {"h2": "Dónde ubicarla: altura y punto ciego",
          "html": "<p>Mientras más alto va la PTZ, más lejos ve y más difícil es dañarla. Pero toda PTZ montada en altura tiene una zona justo debajo que ve mal o en ángulo muy cerrado.</p>"
                  "<ul><li><strong>Cubre la base con una cámara fija</strong>, para que nadie se acerque al poste sin quedar grabado.</li>"
                  "<li><strong>Evita árboles y letreros</strong> en la línea de visión de los puntos predefinidos: con el zoom al máximo, una rama tapa toda la imagen.</li>"
                  "<li><strong>Piensa en la lluvia:</strong> en la Costa y en el Oriente, ubícala donde el agua no se acumule sobre el domo.</li>"
                  "<li><strong>Deja acceso para mantenimiento</strong>: limpiar el domo cada cierto tiempo mantiene la imagen nocturna.</li></ul>"}],
    18: [{"h2": "Decodificación: cuántas cámaras ves a la vez",
          "html": "<p>Grabar y mostrar son trabajos distintos. Un NVR puede grabar sus 20 canales y aun así mostrar en el monitor menos cámaras en alta resolución al mismo tiempo. "
                  "Ese límite se llama capacidad de decodificación y está en la ficha:</p>"
                  "<ul><li><strong>R3104 AK:</strong> 1 canal a 6 MP o 4 canales a 1080p a 30 cuadros por segundo.</li>"
                  "<li><strong>R3120-2MC:</strong> 2 canales a 8 MP o 8 canales a 1080p.</li>"
                  "<li><strong>R3240-4HB:</strong> 4 canales a 16 MP o 32 canales a 1080p.</li></ul>"
                  "<p>Si el cliente es un conjunto en Quito con un guardia mirando el monitor todo el día, este dato pesa tanto como los canales. "
                  "Para una casa que revisa desde el celular, pesa menos: la app usa el flujo secundario, más liviano.</p>"},
         {"h2": "Qué disco poner en el NVR",
          "html": "<p>El NVR escribe sin parar las 24 horas, así que necesita un disco hecho para ese trabajo: los fabricantes de discos tienen líneas específicas para videovigilancia. "
                  "Un disco de computadora de escritorio no está pensado para escritura continua.</p>"
                  "<ul><li><strong>Respeta el máximo por bahía</strong> que indica la ficha: 8 TB en el R3104 y el R3105, 10 TB en el R3110, el R3120-2MC y el R3220.</li>"
                  "<li><strong>Formatea el disco desde el NVR</strong> antes de empezar a grabar.</li>"
                  "<li><strong>Activa la sobrescritura</strong> para que, al llenarse, borre lo más antiguo y siga grabando.</li>"
                  "<li><strong>Revisa el estado del disco</strong> en cada visita de mantenimiento; un disco dañado deja al cliente sin grabación sin que nadie lo note.</li></ul>"}],
}
for s in specs:
    for sec in EXTRA.get(s["n"], []):
        s["sections"].insert(len(s["sections"]) - 1, sec)

for s in specs:
    ruta =os.path.join(AQUI, "specs", f"{s['n']:02d}-{s['slug']}.json")
    json.dump(s, open(ruta, "w"), ensure_ascii=False, indent=2)
    print("escrito", ruta)
