#!/usr/bin/env python3
"""Lote D (periféricos y cables) del mes 3 de Multitecnología VYV: n = 3, 7, 11, 15, 19.

Escribe specs/NN-slug.json. Los enlaces a productos se arman desde productos.json
para que la URL sea siempre la real de la tienda.

  python3 lote_d.py && python3 publish_batch.py --validate
"""
import html, json, os

AQUI = os.path.dirname(os.path.abspath(__file__))
PROD = {p["id"]: p for p in json.load(open(os.path.join(AQUI, "productos.json")))}
B = "https://multitecnologiavyv.com"


def P(i, texto):
    return f'<a href="{PROD[i]["url"]}">{texto}</a>'


def A(ruta, texto):
    return f'<a href="{B}{ruta}">{texto}</a>'


CAT_TECLADOS = "/categoria-producto/componentes-de-pc/teclados-mouse-pad-mouse/"
CAT_DP = "/categoria-producto/cables/cable-display-port/"
CAT_VGA = "/categoria-producto/cables/cable-vga/"
CAT_HDMI = "/categoria-producto/cables/cable-hdmi/"
CAT_CONV = "/categoria-producto/accesorios-computadoras/convertidores-de-senal/"
CAT_HUB = "/categoria-producto/accesorios-computadoras/hub-usb/"
CAT_ESTUCHES = "/categoria-producto/accesorios-computadoras/estuches-laptop/"
CAT_PILAS = "/categoria-producto/accesorios-varios/pilas/"
POST_HUB = "/componentes-y-accesorios/hub-usb-lightning-hub/"
POST_EXTENSOR = "/redes-y-seguridad/adaptador-hdmi-lan-extensor-hdmi/"
POST_BASE = "/componentes-y-accesorios/base-de-enfriamiento-laptop/"
POST_CANDADO = "/componentes-y-accesorios/candado-para-laptop-clave-llave-ranura/"
POST_CUENTA = "/compras-al-por-mayor/cuenta-comercial-precios-distribuidor/"
POST_ENVIOS = "/compras-al-por-mayor/tecnologia-por-mayor-envios-ecuador/"

OSHA_TECLADO = "https://www.osha.gov/etools/computer-workstations/components/keyboards"
OSHA_MOUSE = "https://www.osha.gov/etools/computer-workstations/components/pointer-mouse"
INSST_602 = ("https://www.insst.es/es/documentacion/colecciones-tecnicas/ntp-notas-tecnicas-de-prevencion/"
             "17-serie-ntp-numeros-576-a-610-ano-2001/ntp-602-el-diseno-ergonomico-del-puesto-de-trabajo-con-"
             "pantallas-de-visualizacion-el-equipo-de-trabajo-2001")
INSST_1173 = ("https://www.insst.es/documentacion/colecciones-tecnicas/ntp-notas-tecnicas-de-prevencion/"
              "35-serie-ntp-numeros-1169-a-1175-ano-2022/ntp-1173-modelo-para-la-evaluacion-de-puestos-de-trabajo-"
              "en-oficina-metodo-rosa-2022")
DP_FAQ = "https://www.displayport.org/faq/"
HDMI_CABLES = "https://www.hdmi.org/resource/cables"

SPECS = []

# ─── n=3 Teclado y mouse ergonómico ─────────────────────────────────────────
SPECS.append({
    "n": 3,
    "slug": "teclado-y-mouse-ergonomico-oficina",
    "title": "Teclado y mouse ergonómico: cuándo usarlos en la oficina",
    "focus_kw": "teclado y mouse ergonómico",
    "meta_desc": "Qué dicen OSHA y el INSST sobre la postura de muñecas y codos, cuándo un mouse ergonómico ayuda de verdad y cómo armar un puesto que no canse.",
    "excerpt": "Un mouse ergonómico ayuda si el resto del puesto acompaña. Lo que recomiendan OSHA y el INSST para muñecas, codos y pantalla, y qué modelos Rapoo y AOC encajan.",
    "category": "Componentes y accesorios",
    "tags": ["teclado ergonómico", "mouse ergonómico", "ergonomía oficina", "Rapoo", "AOC"],
    "featured": {"pexels_query": "ergonomic mouse keyboard office desk",
                 "alt": "Teclado y mouse ergonómico sobre un escritorio de oficina"},
    "inline_image": {"pexels_query": "person typing keyboard wrist office",
                     "alt": "Manos escribiendo en un teclado con las muñecas rectas",
                     "after_section": 2},
    "intro_html": (
        "<p>Una asistente contable en Quito pasa ocho horas al día entre el teclado y el mouse. A media tarde le duele la "
        "muñeca derecha y piensa que el problema es el mouse. A veces lo es. Muchas otras veces el mouse está demasiado "
        "lejos, la silla demasiado baja o la laptop pegada a la cara.</p>"
        "<p>En esta guía te contamos qué dicen dos organismos de seguridad laboral, OSHA en Estados Unidos y el INSST "
        "en España, sobre la postura frente al computador, cuándo un <strong>teclado y mouse ergonómico</strong> hace "
        "diferencia y qué modelos Rapoo y AOC del catálogo encajan en cada caso.</p>"),
    "sections": [
        {"h2": "La respuesta corta: el equipo ayuda si la muñeca queda recta",
         "html": (
             "<p><strong>Un teclado y un mouse ergonómicos sirven cuando te ayudan a trabajar con la muñeca recta, los "
             "codos cerca del cuerpo y sin apretar el mouse.</strong> Si el puesto obliga a estirar el brazo o a doblar "
             "la muñeca, ningún accesorio lo arregla solo.</p>"
             "<p>OSHA es honesta con este punto: en su guía de teclados reconoce que la investigación disponible no "
             "prueba de forma concluyente que los teclados ergonómicos prevengan molestias o lesiones. Lo que sí "
             "respaldan las dos entidades es la postura neutra. El equipo es una herramienta para lograrla.</p>")},
        {"h2": "Lo que recomiendan OSHA y el INSST, punto por punto",
         "html": (
             "<table><thead><tr><th>Elemento</th><th>Recomendación</th><th>Fuente</th></tr></thead><tbody>"
             "<tr><td>Teclado</td><td>Directamente frente a ti, con los codos a la altura del teclado y pegados al cuerpo</td><td>OSHA</td></tr>"
             "<tr><td>Codos</td><td>Doblados a unos 90°, hombros relajados y muñecas rectas</td><td>INSST, NTP 1173</td></tr>"
             "<tr><td>Espacio para las manos</td><td>Dejar de 5 a 10 cm entre el teclado y el borde de la mesa para apoyar las manos</td><td>INSST, NTP 602</td></tr>"
             "<tr><td>Patas del teclado</td><td>No usarlas si hacen que la muñeca se doble más</td><td>OSHA</td></tr>"
             "<tr><td>Mouse</td><td>Al lado del teclado, en el mismo plano y sin presión al agarrarlo</td><td>INSST, NTP 1173</td></tr>"
             "<tr><td>Forma del mouse</td><td>Que se adapte a la curva de la mano y sea del tamaño de quien lo usa</td><td>INSST y OSHA</td></tr>"
             "<tr><td>Pantalla</td><td>Entre 40 y 75 cm, más o menos la distancia del brazo extendido</td><td>INSST, NTP 1173</td></tr>"
             "</tbody></table>"
             "<p>OSHA agrega un detalle que se olvida: los reposamuñecas con bordes duros o filosos pueden lastimar el "
             "antebrazo. Un apoyo blando, como un "
             + P(7690, "pad mouse de gel ergonómico") + ", reparte mejor la presión.</p>")},
        {"h2": "Cuándo sí vale la pena cambiar a un mouse ergonómico",
         "html": (
             "<ul>"
             "<li><strong>Si la mano no llena el mouse o se sale de él.</strong> OSHA pide elegir el dispositivo según la "
             "mano que lo usa. Un mouse muy pequeño obliga a agarrarlo con fuerza con la punta de los dedos.</li>"
             "<li><strong>Si el trabajo es casi todo de mouse:</strong> diseño, hojas de cálculo grandes, monitoreo de "
             "cámaras. Ahí cada hora de agarre se nota.</li>"
             "<li><strong>Si el ruido molesta.</strong> En un call center o una oficina abierta, un mouse de clic "
             "silencioso baja el ruido de fondo. El "
             + P(12202, "Rapoo EV250") + " es ergonómico, silencioso e inalámbrico a 2,4 GHz; el "
             + P(12200, "Rapoo EV200") + " es su versión alámbrica de 1600 DPI.</li>"
             "<li><strong>Si la persona alterna manos.</strong> OSHA sugiere cambiar de mano para dar descanso. Para "
             "eso conviene un mouse simétrico, porque uno hecho para la derecha no sirve en la izquierda.</li>"
             "</ul>")},
        {"h2": "Cómo armar el puesto en seis pasos",
         "html": (
             "<ol>"
             "<li><strong>Ajusta primero la silla</strong> hasta que los codos queden a la altura de la mesa y doblados "
             "a unos 90°.</li>"
             "<li><strong>Centra el teclado</strong> frente a tu cuerpo y déjalo a 5 a 10 cm del borde de la mesa.</li>"
             "<li><strong>Revisa las patas del teclado:</strong> si al levantarlas la muñeca se dobla hacia arriba, "
             "bájalas.</li>"
             "<li><strong>Pon el mouse pegado al teclado</strong>, en el mismo plano. Si el teclado tiene bloque "
             "numérico y casi no lo usas, el mouse queda lejos; un teclado compacto ayuda.</li>"
             "<li><strong>Baja la sensibilidad del mouse</strong> en el panel de control hasta moverlo con un toque "
             "suave, como sugiere OSHA.</li>"
             "<li><strong>Coloca la pantalla</strong> a la distancia del brazo extendido. Si usas laptop, súbela en un "
             + P(6805, "soporte de laptop giratorio") + " y trabaja con teclado y mouse externos.</li>"
             "</ol>")},
        {"h2": "La laptop: el puesto más difícil de corregir",
         "html": (
             "<p>Con la laptop sobre la mesa, el teclado y la pantalla están pegados: si subes la pantalla a la altura "
             "de los ojos, el teclado sube con ella y los hombros se tensan. Si dejas el teclado cómodo, el cuello se "
             "dobla hacia abajo. No hay forma de cumplir las dos cosas con el equipo solo.</p>"
             "<p>La salida práctica es separarlos: laptop elevada en un soporte, más un teclado y un mouse externos. "
             "El " + P(12161, "teclado AOC KB100") + " tiene teclas de perfil bajo y un diseño que deja drenar los "
             "líquidos derramados, y el " + P(12444, "combo AOC KM210B inalámbrico") + " deja la mesa sin cables. "
             "Si la laptop se calienta al elevarla, una " + A(POST_BASE, "base de enfriamiento") + " cumple las dos "
             "funciones.</p>"
             "<p>El tiempo también cuenta. El método ROSA, que el INSST usa para evaluar puestos de oficina, suma "
             "riesgo cuando el uso del computador es prolongado; en su ejemplo, más de cuatro horas diarias. Quien "
             "pasa la jornada entera frente a la laptop es justo quien más gana con separar pantalla, teclado y "
             "mouse, y con levantarse de vez en cuando a hacer otra tarea.</p>")},
        {"h2": "Cuándo NO te conviene un teclado o mouse ergonómico",
         "html": (
             "<ul>"
             "<li><strong>Si ya hay dolor persistente u hormigueo en la mano.</strong> Eso lo evalúa un médico o el "
             "área de seguridad y salud de la empresa. Un accesorio no reemplaza ese diagnóstico.</li>"
             "<li><strong>Si el puesto está mal armado.</strong> Una silla baja o una pantalla lejana anulan cualquier "
             "mouse. Corrige la altura y la distancia primero.</li>"
             "<li><strong>Si la persona trabaja pocas horas al día frente al computador.</strong> Un buen mouse "
             "estándar del tamaño correcto suele bastar.</li>"
             "</ul>")},
        {"h2": "Para tiendas y áreas de compras en Quito y Guayaquil",
         "html": (
             "<p>Las empresas que equipan oficinas en Quito y Guayaquil suelen comprar por lote y repetir el mismo "
             "modelo en todos los puestos. Conviene tener dos o tres tamaños de mouse a mano para quien lo pida, y un "
             "par de modelos silenciosos para las áreas de atención telefónica.</p>"
             "<p>Toda la línea está en " + A(CAT_TECLADOS, "teclados, mouse y pad mouse") + ", con las marcas "
             + A("/marca/rapoo/", "Rapoo") + " y " + A("/marca/aoc/", "AOC") + ".</p>")},
    ],
    "products": [12202, 12200, 12161, 12444, 7690, 6805],
    "cta_mid": {"title": "¿Armando puestos para tu oficina?",
                "text": "Cuéntanos cuántos puestos son y qué trabajo hacen, y te sugerimos teclado, mouse y apoyos.",
                "wa_text": "Hola, vengo del artículo de teclado y mouse ergonómico y quiero armar puestos de oficina"},
    "cta_end": {"title": "Rapoo y AOC con precio de distribuidor",
                "text": "Crea tu cuenta comercial y mira los precios por volumen en teclados, mouse y pad mouse.",
                "wa_text": "Hola, vengo del artículo de teclado y mouse ergonómico y quiero cotizar al por mayor"},
    "faq": [
        {"q": "¿Un mouse ergonómico evita el túnel carpiano?",
         "a": "Ninguna entidad seria lo promete. OSHA reconoce que no hay evidencia concluyente de que los teclados ergonómicos prevengan lesiones. Lo que sí recomiendan es trabajar con la muñeca recta y sin presión."},
        {"q": "¿Dónde va el mouse respecto al teclado?",
         "a": "Pegado al teclado y en el mismo plano, según el INSST. Así no tienes que estirar el brazo cada vez que lo usas."},
        {"q": "¿Sirve un pad mouse con apoyo de gel?",
         "a": "Ayuda a repartir la presión en la base de la mano. OSHA advierte que los apoyos con bordes duros pueden lastimar, así que conviene uno blando."},
        {"q": "¿A qué distancia va la pantalla?",
         "a": "El INSST indica entre 40 y 75 cm, más o menos la distancia del brazo extendido. Si usas laptop, súbela en un soporte y usa teclado externo."},
    ],
    "fuentes": [OSHA_TECLADO, OSHA_MOUSE, INSST_602, INSST_1173, PROD[12161]["url"], PROD[12202]["url"]],
})

# ─── n=7 Cable HDMI, DisplayPort o VGA ──────────────────────────────────────
SPECS.append({
    "n": 7,
    "slug": "cable-hdmi-displayport-vga-cual-usar",
    "title": "Cable HDMI, DisplayPort o VGA: cuál usar según tu monitor",
    "focus_kw": "cable HDMI DisplayPort VGA",
    "meta_desc": "Mira los puertos del monitor y de la PC, y elige: HDMI para casi todo, DisplayPort para alta frecuencia y VGA para equipos antiguos, con su adaptador.",
    "excerpt": "Qué cable usar entre HDMI, DisplayPort y VGA según los puertos del monitor y de la PC, qué adaptador pedir cuando no coinciden y qué no hace cada uno.",
    "category": "Guías para técnicos",
    "tags": ["cable HDMI", "cable DisplayPort", "cable VGA", "convertidores de señal", "monitores"],
    "featured": {"file": "img/cable-hdmi-displayport-vga-deltatech.webp",
                 "alt": "Cables de video Deltatech en su empaque, colgados en el exhibidor de una tienda"},
    "inline_image": {"pexels_query": "computer monitor back ports cables",
                     "alt": "Parte posterior de un monitor con sus puertos de video",
                     "after_section": 2},
    "intro_html": (
        "<p>Llega un cliente a una tienda de Ibarra con un monitor nuevo y una PC de oficina de hace unos años. Quiere "
        "«el cable para conectarlos». La pregunta correcta no es qué cable es mejor, sino qué puertos tienen los dos "
        "equipos. Ahí está la respuesta.</p>"
        "<p>En esta guía te explicamos qué hace cada interfaz, cómo elegir el <strong>cable HDMI, DisplayPort o "
        "VGA</strong> según el monitor y qué adaptador pedir cuando los puertos no coinciden.</p>"),
    "sections": [
        {"h2": "La respuesta corta: manda el puerto que tienen los dos equipos",
         "html": (
             "<p><strong>Usa el mejor puerto que tengan en común la PC y el monitor: DisplayPort o HDMI si ambos lo "
             "tienen, y VGA solo cuando uno de los dos no ofrece otra salida.</strong> HDMI y DisplayPort son señales "
             "digitales y llevan audio; VGA es analógica y solo lleva imagen.</p>"
             "<table><thead><tr><th>Interfaz</th><th>Tipo de señal</th><th>Audio</th><th>Dónde la encuentras</th></tr></thead><tbody>"
             "<tr><td>HDMI</td><td>Digital</td><td>Sí</td><td>Monitores, televisores, proyectores, laptops, grabadores de cámaras</td></tr>"
             "<tr><td>DisplayPort</td><td>Digital</td><td>Sí, multicanal</td><td>Tarjetas de video, monitores de alta frecuencia, PC de escritorio corporativas</td></tr>"
             "<tr><td>VGA</td><td>Analógica</td><td>No</td><td>Proyectores y monitores antiguos, PC de oficina de generaciones pasadas</td></tr>"
             "</tbody></table>")},
        {"h2": "HDMI: el que sirve en la mayoría de instalaciones",
         "html": (
             "<p>HDMI está en casi todo lo que se vende: monitores, televisores, proyectores y la salida de los "
             "grabadores de cámaras. Lo que define si un cable HDMI da 4K a 60 Hz es su ancho de banda, no la versión "
             "impresa en la caja. La organización HDMI clasifica los cables en categorías: High Speed hasta 10,2 Gbps y "
             "Premium High Speed hasta 18 Gbps, que es lo que pide el 4K a 60 Hz.</p>"
             "<p>Para un monitor Full HD de oficina, un " + P(9837, "cable HDMI 1.4 Deltatech") + " del largo "
             "correcto cumple. Para pantallas 4K, el " + P(9861, "HDMI 2.0 4K") + " declara 4K a 30 Hz en su ficha; "
             "si te piden 60 Hz o más, pasa al " + P(10460, "HDMI 2.1 8K") + ".</p>")},
        {"h2": "DisplayPort: cuando el monitor es de alta frecuencia o hay varias pantallas",
         "html": (
             "<p>DisplayPort aparece en tarjetas de video y en muchas PC de escritorio de empresa. Según VESA, la "
             "organización que lo desarrolla, transporta audio multicanal y su versión 1.4a llega a 8K a 60 Hz usando "
             "compresión. Además permite conectar varios monitores a una sola salida mediante su función de "
             "transmisión múltiple (MST), si la tarjeta y los monitores la soportan.</p>"
             "<ul>"
             "<li><strong>Monitores gamer o de diseño</strong> con frecuencias altas: si el monitor trae DisplayPort, "
             "úsalo. Suele ser el puerto pensado para su frecuencia máxima.</li>"
             "<li><strong>Estaciones de trabajo con dos pantallas:</strong> revisa si la tarjeta tiene dos salidas "
             "DisplayPort antes de comprar adaptadores.</li>"
             "</ul>"
             "<p>El " + P(10457, "cable DisplayPort macho a macho de 1,8 m") + " está en la categoría "
             + A(CAT_DP, "cable DisplayPort") + ".</p>")},
        {"h2": "VGA: para proyectores y PC que siguen trabajando",
         "html": (
             "<p>En aulas de universidades de Cuenca o salas de colegios fiscales todavía hay proyectores que solo "
             "tienen entrada VGA, y en oficinas públicas siguen funcionando PC de escritorio con esa única salida. "
             "Para esos casos, un " + P(9929, "cable VGA Delta") + " resuelve sin complicaciones.</p>"
             "<p>Dos cosas que debes avisar al cliente: VGA no lleva audio, así que el sonido sale por los parlantes "
             "de la PC o por un cable aparte, y la imagen es analógica, por lo que en tramos largos puede perder "
             "nitidez. Si el proyector está lejos, un " + A(POST_EXTENSOR, "extensor por cable de red") + " es más "
             "estable que un cable larguísimo.</p>")},
        {"h2": "Cuando los puertos no coinciden: qué adaptador pedir",
         "html": (
             "<ol>"
             "<li><strong>Mira la salida de la PC</strong> y anota qué puertos tiene: HDMI, DisplayPort, VGA o DVI.</li>"
             "<li><strong>Mira la entrada del monitor o proyector</strong> y haz lo mismo.</li>"
             "<li><strong>Si hay uno en común</strong>, usa el cable directo. Siempre es más confiable que un "
             "adaptador.</li>"
             "<li><strong>Si la PC tiene DisplayPort y el monitor solo VGA</strong>, pide un "
             + P(6759, "convertidor DisplayPort a VGA") + ".</li>"
             "<li><strong>Si la PC tiene HDMI y el proyector solo VGA</strong>, el "
             + P(6761, "convertidor HDMI a VGA con audio") + " saca el sonido por un conector aparte.</li>"
             "<li><strong>Si la PC antigua solo tiene VGA y la pantalla nueva solo HDMI</strong>, necesitas un "
             + P(6775, "convertidor VGA a HDMI") + ", porque hay que pasar de señal analógica a digital.</li>"
             "</ol>"
             "<p>Los adaptadores tienen dirección: un convertidor de DisplayPort a VGA va de la salida DisplayPort de la "
             "PC a la entrada VGA del monitor, no al revés. Tienes todos en "
             + A(CAT_CONV, "convertidores de señal") + ".</p>")},
        {"h2": "Grabadores de cámaras y monitores de vigilancia: el caso que más llega al taller",
         "html": (
             "<p>Los instaladores de cámaras conocen bien este punto. Los NVR Tiandy del catálogo, como el "
             + P(9510, "NVR AK de 4 canales R3104") + ", traen salida VGA y HDMI. El monitor de una tienda en Guayaquil "
             "o de una bodega en Machala, en cambio, puede ser cualquiera: uno nuevo con HDMI o uno reciclado de la "
             "oficina con VGA.</p>"
             "<ul>"
             "<li><strong>Si el monitor tiene HDMI,</strong> úsalo. La imagen digital se ve más nítida en las "
             "cuadrículas de varias cámaras, donde cada recuadro es pequeño.</li>"
             "<li><strong>Si el monitor solo tiene VGA,</strong> conecta directo por VGA. No hace falta convertidor, "
             "porque el grabador ya tiene esa salida.</li>"
             "<li><strong>Si el grabador está en el rack y el monitor en otra oficina,</strong> no uses un cable "
             "larguísimo: un extensor por cable de red llega más lejos y con menos fallas.</li>"
             "</ul>"
             "<p>Un monitor como el " + P(12676, "de 19,5 pulgadas con HDMI y VGA") + " tiene las dos entradas, así "
             "que sirve con cualquier grabador. Para quien arma kits de vigilancia, es una forma de no quedarse sin "
             "puerto el día de la instalación.</p>"
             "<p>Para tramos largos con pantallas 4K, el " + P(9823, "HDMI de fibra óptica Deltatech") + " declara "
             "4K a 60 Hz en largos de 50 a 100 m. Es de una sola dirección: el extremo marcado SOURCE va al equipo que "
             "envía la señal.</p>")},
        {"h2": "Cuándo NO te conviene cambiar de cable",
         "html": (
             "<ul>"
             "<li><strong>Si la PC y el monitor ya funcionan por HDMI a la resolución correcta</strong>, pasar a "
             "DisplayPort no mejora nada en una hoja de cálculo.</li>"
             "<li><strong>Si el problema es la resolución,</strong> revisa primero la configuración de pantalla y el "
             "controlador de video. Cambiar el cable no corrige un ajuste mal hecho.</li>"
             "<li><strong>Si vas a sumar dos adaptadores en cadena</strong> para llegar a un puerto, busca otro camino. "
             "Cada unión es un punto de falla.</li>"
             "</ul>")},
    ],
    "products": [9837, 10457, 9929, 6759, 6761, 6775],
    "cta_mid": {"title": "¿No sabes qué cable o adaptador pedir?",
                "text": "Mándanos una foto de los puertos de la PC y del monitor y te decimos qué necesitas.",
                "wa_text": "Hola, vengo del artículo de cable HDMI, DisplayPort o VGA y quiero saber qué cable necesito"},
    "cta_end": {"title": "Cables y convertidores por mayor",
                "text": "Crea tu cuenta comercial y mira precios de distribuidor en cables HDMI, DisplayPort, VGA y convertidores.",
                "wa_text": "Hola, vengo del artículo de cable HDMI, DisplayPort o VGA y quiero cotizar al por mayor"},
    "faq": [
        {"q": "¿Qué es mejor, HDMI o DisplayPort?",
         "a": "Para un monitor de oficina dan el mismo resultado. DisplayPort tiene ventaja en monitores de alta frecuencia y cuando quieres varias pantallas desde una salida."},
        {"q": "¿El cable VGA lleva sonido?",
         "a": "No. VGA solo transmite imagen. El audio tiene que salir por los parlantes de la PC o por un cable aparte."},
        {"q": "¿DisplayPort lleva audio?",
         "a": "Sí. Según VESA, DisplayPort transporta audio multicanal, igual que HDMI. El monitor necesita parlantes o una salida de audio para aprovecharlo."},
        {"q": "¿Puedo conectar una PC con VGA a un televisor HDMI?",
         "a": "Sí, con un convertidor VGA a HDMI. Un cable simple no sirve, porque hay que pasar la señal analógica a digital."},
    ],
    "fuentes": [DP_FAQ, HDMI_CABLES, "https://multitecnologiavyv.com/wp-content/uploads/2026/05/Ficha-tecnica-HDMI-V2.0-2.pdf",
                "https://multitecnologiavyv.com/wp-content/uploads/2026/05/Ficha-Tecnica-Cable-HDMI-Fibra-Optica.pdf",
                PROD[9510]["url"], PROD[12676]["url"],
                PROD[10457]["url"], PROD[9929]["url"], PROD[6761]["url"]],
})

# ─── n=11 Combo teclado y mouse inalámbrico ─────────────────────────────────
SPECS.append({
    "n": 11,
    "slug": "combo-teclado-mouse-inalambrico-oficina",
    "title": "Combo teclado y mouse inalámbrico: cómo elegir para oficina",
    "focus_kw": "combo teclado y mouse inalámbrico",
    "meta_desc": "Receptor de 2,4 GHz o Bluetooth, pilas, interferencia en oficinas abiertas y cómo comprar por lote sin terminar con veinte modelos distintos en la empresa.",
    "excerpt": "Qué revisar antes de comprar combos de teclado y mouse inalámbrico para una empresa: tipo de conexión, pilas, receptores, distancia y cuándo conviene el alámbrico.",
    "category": "Compras al por mayor",
    "tags": ["combo teclado y mouse", "teclado inalámbrico", "mouse inalámbrico", "AOC", "Rapoo"],
    "featured": {"pexels_query": "wireless keyboard mouse office desk",
                 "alt": "Combo de teclado y mouse inalámbrico sobre un escritorio de oficina"},
    "inline_image": {"pexels_query": "open plan office computers rows",
                     "alt": "Oficina abierta con varios puestos de computador",
                     "after_section": 3},
    "intro_html": (
        "<p>El área de sistemas de una empresa con sucursales en Quito y Manta tiene que renovar cuarenta puestos. "
        "Si cada sucursal compra por su lado, al final hay seis modelos distintos de teclado, receptores USB que no "
        "se sabe de quién son y pilas de tres tamaños en la bodega.</p>"
        "<p>Esta guía es para quien compra por lote: qué revisar en un <strong>combo teclado y mouse "
        "inalámbrico</strong> para oficina, cuándo conviene el receptor de 2,4 GHz y cuándo el Bluetooth, y cómo "
        "evitar que el soporte técnico se llene de reclamos pequeños.</p>"),
    "sections": [
        {"h2": "La respuesta corta: un solo modelo, receptor USB y pilas fáciles de conseguir",
         "html": (
             "<p><strong>Para una empresa, lo práctico es elegir un combo inalámbrico con receptor USB de 2,4 GHz, "
             "repetir el mismo modelo en todos los puestos y estandarizar el tipo de pila.</strong> El receptor se "
             "conecta y funciona sin emparejar nada, que es lo que quiere el área de sistemas el primer día.</p>"
             "<p>El " + P(12444, "combo AOC KM210B inalámbrico") + " y el "
             + P(12209, "Rapoo E900T con mouse") + " son las dos opciones inalámbricas del catálogo. Para puestos fijos "
             "donde el cable no estorba, existe el " + P(12167, "combo AOC KM160B alámbrico") + ".</p>"
             "<p>Entre los dos inalámbricos, el color también decide en algunas empresas: el AOC KM210B es negro y el "
             "Rapoo E900T viene en blanco y en negro. Si la oficina tiene equipos blancos o una recepción de diseño "
             "claro, el blanco combina; en áreas operativas, el negro disimula mejor el uso diario.</p>")},
        {"h2": "Receptor de 2,4 GHz o Bluetooth: diferencias que importan al comprar",
         "html": (
             "<table><thead><tr><th>Criterio</th><th>Receptor USB 2,4 GHz</th><th>Bluetooth</th></tr></thead><tbody>"
             "<tr><td>Instalación</td><td>Conectar el receptor y listo</td><td>Emparejar cada equipo</td></tr>"
             "<tr><td>Puerto USB</td><td>Ocupa uno</td><td>No ocupa ninguno</td></tr>"
             "<tr><td>Varios equipos</td><td>Uno a la vez, el del receptor</td><td>Algunos modelos alternan entre dispositivos</td></tr>"
             "<tr><td>Riesgo típico</td><td>Perder el receptor</td><td>Que se desempareje tras una actualización</td></tr>"
             "<tr><td>Dónde encaja</td><td>PC de escritorio y puestos fijos</td><td>Laptops con pocos puertos y tablets</td></tr>"
             "</tbody></table>"
             "<p>En la mayoría de oficinas el receptor gana por simple: el técnico no tiene que ir puesto por puesto "
             "emparejando, y si un equipo se daña, el combo pasa a otra PC sin configurar nada. El Bluetooth tiene "
             "sentido para gerentes que alternan entre laptop y tablet, o cuando los puertos USB no alcanzan. "
             "Si la empresa trabaja con laptops ultradelgadas de uno o dos puertos, un "
             + A(POST_HUB, "hub USB") + " resuelve la falta de puertos.</p>")},
        {"h2": "Oficinas abiertas: receptores juntos y distancia",
         "html": (
             "<p>En un piso de oficinas de Guayaquil con treinta puestos seguidos, cada combo trabaja en la misma banda "
             "que el WiFi y que los demás receptores. Casi siempre funciona sin problema, pero hay detalles que evitan "
             "reclamos:</p>"
             "<ul>"
             "<li><strong>Conecta el receptor en un puerto frontal</strong> o en una extensión USB, no detrás de una "
             "torre metálica pegada a la pared.</li>"
             "<li><strong>No mezcles receptores.</strong> Cada combo viene emparejado con el suyo. Si se cruzan en la "
             "bodega, el teclado de un puesto deja de responder.</li>"
             "<li><strong>Si el mouse salta o se traba</strong>, prueba primero con pilas nuevas. Es la causa más común "
             "y la más barata de resolver.</li>"
             "</ul>"
             "<p>Si algún puesto queda lejos de la PC, por ejemplo una pantalla grande en una sala de capacitación, "
             "acerca el receptor con una extensión USB. Suele resolver más que cambiar de combo.</p>")},
        {"h2": "Qué revisar en el combo antes de pedir cuarenta iguales",
         "html": (
             "<p>Un error repetido en cuarenta puestos cuesta cuarenta reclamos. Antes de cerrar el pedido, pide una "
             "unidad de muestra y revisa estos puntos con quien la va a usar:</p>"
             "<ul>"
             "<li><strong>Distribución del teclado.</strong> Confirma que traiga la ñ y las tildes donde el personal "
             "las espera. Un teclado con otra distribución obliga a cambiar la configuración de Windows en cada "
             "equipo.</li>"
             "<li><strong>Bloque numérico.</strong> Contabilidad, caja y facturación lo usan todo el día. Un teclado "
             "compacto sin números les quita velocidad.</li>"
             "<li><strong>Ruido de las teclas.</strong> En una oficina abierta, treinta teclados ruidosos se notan. "
             "El " + P(12161, "teclado AOC KB100") + " tiene pulsación silenciosa según su ficha, aunque es "
             "alámbrico.</li>"
             "<li><strong>Tamaño del mouse.</strong> El del combo sirve para la mayoría. Si alguien necesita otro, "
             "un " + P(12448, "mouse inalámbrico AOC MS220B de 1600 DPI") + " se compra por separado sin cambiar el "
             "teclado.</li>"
             "<li><strong>Interruptor de encendido.</strong> Si el mouse lo tiene, apagarlo al final del día alarga la "
             "vida de las pilas. Muéstrale al personal dónde está.</li>"
             "</ul>")},
        {"h2": "Cómo comprar por lote sin crear problemas al soporte",
         "html": (
             "<ol>"
             "<li><strong>Cuenta los puestos</strong> y separa los fijos de los que usan laptop.</li>"
             "<li><strong>Elige un modelo para cada grupo</strong> y no lo cambies en toda la compra.</li>"
             "<li><strong>Revisa en la caja qué pilas usa</strong> el teclado y el mouse, y compra una reserva del mismo "
             "tipo. Las encuentras en " + A(CAT_PILAS, "pilas") + ".</li>"
             "<li><strong>Pide unidades de repuesto,</strong> uno o dos combos por cada veinte puestos, para "
             "reemplazar el día que algo falle.</li>"
             "<li><strong>Etiqueta el receptor y el teclado</strong> con el mismo número de puesto antes de "
             "entregarlos.</li>"
             "<li><strong>Prueba cada combo</strong> en una PC de la oficina antes de repartirlos.</li>"
             "</ol>")},
        {"h2": "Cuándo NO te conviene un combo inalámbrico",
         "html": (
             "<ul>"
             "<li><strong>En cajas de atención al público y mostradores,</strong> donde un mouse inalámbrico se pierde "
             "o se lo llevan. Ahí el alámbrico es más seguro.</li>"
             "<li><strong>En puestos que nadie revisa,</strong> como una PC de recepción o de monitoreo. Si las pilas "
             "se acaban un fin de semana, nadie lo nota hasta el lunes.</li>"
             "<li><strong>Si la persona necesita un mouse especial,</strong> por tamaño de mano o por molestias. En ese "
             "caso compra teclado y mouse por separado.</li>"
             "</ul>")},
        {"h2": "Despacho a otras ciudades y precios por volumen",
         "html": (
             "<p>Si la empresa tiene sucursales en Cuenca, Loja o Manta, puedes recibir todo en Quito y repartir, o "
             "pedir el despacho directo a cada ciudad. Recibir todo en un solo lugar tiene una ventaja: el técnico "
             "prueba y etiqueta cada combo antes de que salga, y a la sucursal llega listo para conectar. "
             "Te contamos cómo funciona en "
             + A(POST_ENVIOS, "envíos de tecnología por mayor a todo Ecuador") + ".</p>"
             "<p>Los precios por volumen se ven con la " + A(POST_CUENTA, "cuenta comercial") + ". La línea completa "
             "está en " + A(CAT_TECLADOS, "teclados, mouse y pad mouse") + ", con " + A("/marca/aoc/", "AOC") + " y "
             + A("/marca/rapoo/", "Rapoo") + ".</p>")},
    ],
    "products": [12444, 12209, 12167, 12448, 6921, 6931],
    "cta_mid": {"title": "¿Cuántos puestos vas a equipar?",
                "text": "Dinos el número de puestos y si son PC o laptops, y te armamos la propuesta con un solo modelo.",
                "wa_text": "Hola, vengo del artículo de combo teclado y mouse inalámbrico y quiero equipar mi oficina"},
    "cta_end": {"title": "Combos AOC y Rapoo por volumen",
                "text": "Crea tu cuenta comercial y mira precios de distribuidor en combos, teclados, mouse y pilas.",
                "wa_text": "Hola, vengo del artículo de combo teclado y mouse inalámbrico y quiero cotizar por volumen"},
    "faq": [
        {"q": "¿Puedo usar el receptor de un combo con otro teclado?",
         "a": "Por lo general no. Cada receptor viene emparejado con su teclado y su mouse. Por eso conviene etiquetarlos juntos."},
        {"q": "¿Qué hago si el mouse inalámbrico se traba?",
         "a": "Cambia las pilas y acerca el receptor, conectándolo en un puerto frontal o en una extensión USB. Si sigue igual, prueba el combo en otra PC para saber si falla el combo o el puerto del equipo."},
        {"q": "¿Es mejor inalámbrico o alámbrico para una empresa?",
         "a": "Inalámbrico para puestos fijos con poco cable a la vista. Alámbrico para cajas, mostradores y equipos que nadie revisa."},
        {"q": "¿Funcionan en laptops y PC?",
         "a": "Sí, el receptor USB funciona en cualquier equipo con un puerto USB libre. Si la laptop solo tiene USB-C, necesitas un adaptador o un hub."},
    ],
    "fuentes": [PROD[12444]["url"], PROD[12209]["url"], PROD[12167]["url"], PROD[12448]["url"]],
})

# ─── n=15 Adaptador USB-C a HDMI y VGA ──────────────────────────────────────
SPECS.append({
    "n": 15,
    "slug": "adaptador-usb-c-a-hdmi-vga-laptop-proyector",
    "title": "Adaptador USB-C a HDMI y VGA: conecta tu laptop al proyector",
    "focus_kw": "adaptador USB-C a HDMI",
    "meta_desc": "Cómo saber si el USB-C de tu laptop saca video, qué adaptador pedir para un proyector HDMI o VGA y cuándo te conviene un hub con carga.",
    "excerpt": "No todo puerto USB-C saca video. Cómo comprobarlo, qué adaptador pedir para proyectores HDMI o VGA y cuándo un hub con carga resuelve mejor la sala de reuniones.",
    "category": "Componentes y accesorios",
    "tags": ["adaptador USB-C", "USB-C a HDMI", "USB-C a VGA", "hub USB tipo C", "proyectores"],
    "featured": {"pexels_query": "usb c adapter laptop",
                 "alt": "Adaptador USB-C conectado al costado de una laptop"},
    "inline_image": {"pexels_query": "projector meeting room laptop presentation",
                     "alt": "Laptop conectada a un proyector en una sala de reuniones",
                     "after_section": 3},
    "intro_html": (
        "<p>Un docente llega a dar clases en un colegio de Ambato con su laptop nueva. El proyector del aula tiene "
        "entrada VGA y la laptop solo tiene puertos USB-C. Diez minutos de clase se pierden buscando un adaptador que "
        "nadie tiene.</p>"
        "<p>En esta guía te explicamos cómo saber si tu laptop saca video por USB-C, qué <strong>adaptador USB-C a "
        "HDMI</strong> o a VGA pedir según el proyector y cuándo te conviene un hub que además cargue la laptop.</p>"),
    "sections": [
        {"h2": "La respuesta corta: el puerto tiene que sacar video",
         "html": (
             "<p><strong>Un adaptador USB-C a HDMI o VGA funciona solo si el puerto USB-C de la laptop transmite video, "
             "lo que se conoce como modo alternativo DisplayPort (DP Alt Mode).</strong> El adaptador no crea la señal: "
             "la toma del puerto y la convierte.</p>"
             "<p>Según VESA, la organización detrás de DisplayPort, la mayoría de equipos con USB-C que salen al mercado "
             "ya soportan este modo, y los puertos que lo tienen suelen llevar el logo DP junto al conector. Pero no es "
             "obligatorio. Por eso hay laptops, sobre todo de gama de entrada, donde el adaptador no muestra nada.</p>")},
        {"h2": "Cómo comprobar si tu USB-C saca video",
         "html": (
             "<ol>"
             "<li><strong>Busca el logo DP</strong> o un símbolo de pantalla junto al puerto USB-C.</li>"
             "<li><strong>Revisa la ficha técnica del fabricante</strong> de la laptop con el modelo exacto que está en "
             "la etiqueta de la base. Busca «DisplayPort», «DP Alt Mode» o «salida de video por USB-C».</li>"
             "<li><strong>Si la laptop tiene dos puertos USB-C,</strong> prueba los dos. A veces solo uno lleva "
             "video.</li>"
             "<li><strong>Conecta el adaptador con el proyector ya encendido</strong> y elige en el proyector la "
             "entrada correcta, HDMI o VGA.</li>"
             "<li><strong>Presiona Windows + P</strong> y elige «Duplicar» o «Extender».</li>"
             "<li><strong>Si no aparece nada,</strong> prueba el adaptador en otra laptop. Si allí funciona, el puerto "
             "de la primera no saca video.</li>"
             "</ol>")},
        {"h2": "Qué adaptador pedir según el proyector o el monitor",
         "html": (
             "<table><thead><tr><th>Lo que tiene la pantalla</th><th>Qué pedir</th><th>Para qué caso</th></tr></thead><tbody>"
             "<tr><td>Solo HDMI</td><td>" + P(6782, "Adaptador USB-C a HDMI de 13 cm") + "</td><td>Monitor o proyector moderno, uso diario</td></tr>"
             "<tr><td>Solo VGA</td><td>" + P(6783, "Adaptador USB-C a VGA de 12 cm") + "</td><td>Proyectores de aulas y salas antiguas</td></tr>"
             "<tr><td>HDMI en una sala y VGA en otra</td><td>" + P(6863, "Hub USB-C de 5 puertos con HDMI, VGA y carga") + "</td><td>Quien da clases o presenta en varios lugares</td></tr>"
             "<tr><td>Monitor con HDMI lejos de la mesa</td><td>" + P(6785, "Cable USB-C a HDMI 4K") + "</td><td>Escritorio fijo, sin adaptador colgando</td></tr>"
             "<tr><td>Monitor con Mini DisplayPort</td><td>" + P(6784, "Cable USB-C a Mini DisplayPort de 1,8 m") + "</td><td>Monitores profesionales con esa entrada</td></tr>"
             "</tbody></table>"
             "<p>Si quien presenta se mueve entre salas, el hub con las dos salidas evita cargar dos adaptadores.</p>")},
        {"h2": "Hub con carga: la laptop no se apaga a mitad de la presentación",
         "html": (
             "<p>Cuando la laptop tiene un solo USB-C, ese puerto también es el de carga. Si lo ocupas con un "
             "adaptador de video, la batería se va gastando durante la reunión. Los hubs con entrada PD dejan conectar "
             "el cargador al hub y pasar la carga a la laptop mientras proyectas.</p>"
             "<ul>"
             "<li><strong>Sala de reuniones fija en Quito:</strong> el " + P(6865, "hub USB-C de 7 puertos con VGA, HDMI, red y PD 100 W")
             + " deja todo conectado: proyector, cable de red, mouse y cargador.</li>"
             "<li><strong>Para quien viaja:</strong> un hub pequeño con HDMI y PD ocupa poco en el estuche.</li>"
             "<li><strong>El cargador de la laptop</strong> tiene que entregar la potencia que pide el equipo. El hub "
             "solo deja pasar lo que recibe.</li>"
             "</ul>"
             "<p>Si quieres comparar los hubs por número de puertos, te lo explicamos en "
             + A(POST_HUB, "hub USB y lightning hub") + ". Todos están en " + A(CAT_HUB, "hub USB") + ".</p>")},
        {"h2": "Red por cable en el mismo puerto: videollamadas sin cortes",
         "html": (
             "<p>Las laptops delgadas perdieron el puerto de red. En una oficina de Quito con WiFi saturado a media "
             "mañana, una videollamada con un cliente se congela justo cuando compartes la pantalla. Conectar la laptop "
             "por cable resuelve buena parte de esos cortes.</p>"
             "<ul>"
             "<li><strong>Solo necesitas red:</strong> un " + P(6729, "adaptador USB-C a RJ45 de 1 Gbps") + " ocupa "
             "un puerto y deja la laptop conectada al switch de la oficina.</li>"
             "<li><strong>Necesitas red y video a la vez:</strong> el hub de 7 puertos con VGA, HDMI, RJ45 y PD lo "
             "hace todo desde un solo USB-C. Es la opción para la mesa de la sala de reuniones.</li>"
             "<li><strong>Revisa la velocidad del puerto RJ45</strong> en el nombre del producto. Algunos hubs traen "
             "red de 100 Mbps y otros de 1000 Mbps; para videollamadas alcanza cualquiera, pero para mover archivos "
             "pesados en la red interna se nota la diferencia.</li>"
             "</ul>"
             "<p>Un cuidado que alarga la vida de cualquier adaptador: no lo dejes colgando del puerto con el peso del "
             "cable HDMI. Apoya el cable en la mesa para que no tire del conector, que es la pieza que primero se "
             "daña.</p>")},
        {"h2": "Cuándo NO te conviene un adaptador USB-C",
         "html": (
             "<ul>"
             "<li><strong>Si el puerto USB-C de la laptop no saca video.</strong> Ningún adaptador lo resuelve. Si la "
             "laptop tiene HDMI, usa ese puerto con un cable directo.</li>"
             "<li><strong>Si el proyector está a más de unos metros.</strong> Un adaptador no alarga la señal. Para eso "
             "sirve un " + A(POST_EXTENSOR, "extensor HDMI por cable de red") + ".</li>"
             "<li><strong>Si la sala recibe a muchas personas con laptops distintas,</strong> deja el adaptador fijo en "
             "la mesa y amarrado. Los adaptadores sueltos desaparecen.</li>"
             "</ul>")},
        {"h2": "Para tiendas: el adaptador que más se pide en temporada de clases",
         "html": (
             "<p>En Loja, Riobamba y Ambato, las tiendas de computación cercanas a universidades y colegios venden "
             "adaptadores de video cada vez que empieza un periodo de clases. Tener USB-C a HDMI y USB-C a VGA en "
             "vitrina, junto a un par de hubs con carga, cubre casi todas las consultas.</p>"
             "<p>Una pregunta corta antes de vender ahorra devoluciones: «¿Tu laptop proyecta por USB-C?». Si el cliente "
             "no sabe, pídele el modelo y revisa la ficha con él.</p>"
             "<p>Para empresas que equipan varias salas, conviene dejar un adaptador fijo por sala y no uno por persona. "
             "Se pierde menos, todos saben dónde está y el área de sistemas controla cuántos hay. Un hub con HDMI y "
             "VGA cubre a quien llega con laptop nueva y al proyector viejo que todavía funciona.</p>")},
    ],
    "products": [6782, 6783, 6863, 6865, 6785, 6784],
    "cta_mid": {"title": "¿No sabes si tu laptop saca video por USB-C?",
                "text": "Envíanos el modelo de la laptop y la entrada del proyector, y te decimos qué adaptador va.",
                "wa_text": "Hola, vengo del artículo de adaptador USB-C a HDMI y quiero saber cuál necesito"},
    "cta_end": {"title": "Adaptadores y hubs USB-C por mayor",
                "text": "Crea tu cuenta comercial y mira precios de distribuidor en adaptadores, hubs y cables USB-C.",
                "wa_text": "Hola, vengo del artículo de adaptador USB-C a HDMI y quiero cotizar al por mayor"},
    "faq": [
        {"q": "¿Todos los puertos USB-C sacan video?",
         "a": "No. Solo los que soportan el modo alternativo DisplayPort. Suelen tener el logo DP junto al puerto, pero conviene confirmarlo en la ficha del fabricante."},
        {"q": "¿Por qué el adaptador USB-C a HDMI no muestra imagen?",
         "a": "Lo más común es que el puerto no saque video o que el proyector esté en otra entrada. Prueba el otro USB-C, revisa la entrada y presiona Windows + P."},
        {"q": "¿Puedo cargar la laptop mientras uso el adaptador?",
         "a": "Con un adaptador simple, no. Con un hub que tenga entrada PD, sí: conectas el cargador al hub y la carga pasa a la laptop."},
        {"q": "¿El adaptador USB-C a VGA lleva audio?",
         "a": "No, porque VGA solo transmite imagen. El sonido sale por la laptop o por un hub que tenga salida de audio."},
    ],
    "fuentes": [DP_FAQ, PROD[6782]["url"], PROD[6783]["url"], PROD[6863]["url"], PROD[6865]["url"]],
})

# ─── n=19 Estuche para laptop ───────────────────────────────────────────────
SPECS.append({
    "n": 19,
    "slug": "estuche-para-laptop-como-elegir-talla",
    "title": "Estuche para laptop: cómo elegir la talla correcta",
    "focus_kw": "estuche para laptop",
    "meta_desc": "Las pulgadas de la pantalla no son el tamaño de la laptop. Cómo medir el equipo, qué talla de estuche pedir entre 13,3 y 17,3 y qué modelo usar según el uso.",
    "excerpt": "Cómo elegir la talla de un estuche para laptop entre 13,3, 14, 15,6 y 17,3 pulgadas: medir el equipo, dejar holgura y elegir entre sencillo o con bolsillo.",
    "category": "Componentes y accesorios",
    "tags": ["estuche para laptop", "funda laptop", "accesorios laptop", "Deltatech", "laptop 15,6"],
    "featured": {"pexels_query": "laptop sleeve case",
                 "alt": "Laptop junto a su estuche protector sobre una mesa"},
    "inline_image": {"pexels_query": "measuring laptop tape measure",
                     "alt": "Laptop cerrada sobre un escritorio, lista para medir su tamaño",
                     "after_section": 2},
    "intro_html": (
        "<p>Un cliente pide un estuche de 15 pulgadas porque su laptop «es de 15». La lleva a casa, no cierra, y "
        "vuelve al día siguiente a cambiarla. La pantalla medía 15,6 pulgadas, y el estuche se elige pensando en el "
        "tamaño del equipo completo, con marco, bisagras y grosor.</p>"
        "<p>En esta guía te explicamos cómo elegir la talla de un <strong>estuche para laptop</strong>, cómo medir el "
        "equipo en un minuto y qué modelo conviene según si la laptop viaja todos los días o casi no sale de la "
        "oficina.</p>"),
    "sections": [
        {"h2": "La respuesta corta: la talla del estuche sigue a la pantalla, pero se confirma midiendo",
         "html": (
             "<p><strong>Pide el estuche de la misma talla que la pantalla de la laptop (14, 15,6 o 17,3 pulgadas) y "
             "confírmalo midiendo el largo y el ancho del equipo cerrado.</strong> Las pulgadas se miden en diagonal "
             "sobre la pantalla, sin el marco; el cuerpo de la laptop siempre es más grande.</p>"
             "<table><thead><tr><th>Pantalla</th><th>Diagonal en cm</th><th>Talla de estuche</th></tr></thead><tbody>"
             "<tr><td>13,3 pulgadas</td><td>33,8 cm</td><td>13,3</td></tr>"
             "<tr><td>14 pulgadas</td><td>35,6 cm</td><td>14</td></tr>"
             "<tr><td>15,6 pulgadas</td><td>39,6 cm</td><td>15,6</td></tr>"
             "<tr><td>17,3 pulgadas</td><td>43,9 cm</td><td>17,3</td></tr>"
             "</tbody></table>"
             "<p>Laptops con pantallas de 16 pulgadas no tienen una talla exacta: mídelas y prueba primero en el de "
             "17,3.</p>")},
        {"h2": "Cómo medir la laptop en un minuto",
         "html": (
             "<ol>"
             "<li><strong>Cierra la laptop</strong> y ponla sobre una mesa.</li>"
             "<li><strong>Mide el largo</strong> de lado a lado, por la parte más ancha, incluidas las bisagras.</li>"
             "<li><strong>Mide el fondo,</strong> desde el borde frontal hasta la parte de atrás.</li>"
             "<li><strong>Mide el grosor</strong> en la parte más gruesa. Las laptops gamer suelen ser bastante más "
             "gruesas que las de oficina.</li>"
             "<li><strong>Compara con el estuche</strong> y deja una pequeña holgura. Si queda muy justo, el cierre "
             "fuerza la tapa.</li>"
             "<li><strong>Prueba con el equipo real</strong> cuando puedas. Es la única prueba que no falla.</li>"
             "</ol>"
             "<p>Si el cliente no trae la laptop, pídele el modelo exacto de la etiqueta de la base y busca las medidas "
             "en la ficha del fabricante.</p>"
             "<p>Ojo con dos casos que confunden. Las laptops recientes de bordes finos tienen un cuerpo más compacto "
             "para la misma pantalla, así que a veces quedan holgadas en su talla. Y algunas pantallas tienen formato "
             "16:10, más altas que las 16:9 de siempre, por lo que el fondo del equipo crece aunque la diagonal sea "
             "parecida. En los dos casos, la medida del cuerpo manda sobre la etiqueta de pulgadas.</p>")},
        {"h2": "Sencillo o con bolsillo: qué cambia en el uso diario",
         "html": (
             "<p>En el catálogo hay dos líneas por talla. El estuche sencillo es solo para la laptop; el de bolsillo "
             "diagonal suma un compartimento delantero para el cargador, el mouse o un cuaderno.</p>"
             "<ul>"
             "<li><strong>Estuche sencillo:</strong> para quien lleva la laptop dentro de una mochila o un maletín y "
             "solo quiere protegerla de rayones. Ejemplos: " + P(6797, "estuche 14 sencillo Deltatech") + " y "
             + P(6809, "estuche 15,6 sencillo Deltatech") + ".</li>"
             "<li><strong>Estuche con bolsillo diagonal:</strong> para quien lo usa como única bolsa y necesita llevar "
             "el cargador. Ejemplos: " + P(6795, "estuche 14 con bolsillo diagonal") + " y "
             + P(6807, "estuche 15,6 con bolsillo diagonal") + ".</li>"
             "<li><strong>Laptops grandes:</strong> el " + P(6822, "estuche 17,3 sencillo") + " y el "
             + P(10343, "17,3 con bolsillo diagonal") + " cubren equipos gamer y de diseño.</li>"
             "</ul>"
             "<p>Toda la línea está en " + A(CAT_ESTUCHES, "estuches de laptop") + ".</p>")},
        {"h2": "Lluvia, bus y oficina: el estuche según la rutina",
         "html": (
             "<p>Quien viaja en bus por Quito y camina bajo los aguaceros de la tarde necesita un estuche que no quede "
             "flojo dentro de la mochila, porque un equipo que baila adentro se golpea en cada frenazo. Quien viaja entre "
             "Quito y Guayaquil por trabajo agradece el bolsillo para el cargador, que suele quedarse olvidado en el "
             "hotel.</p>"
             "<p>Para el técnico que lleva laptops de clientes al taller, tener estuches de 14 y 15,6 a mano evita "
             "entregar un equipo reparado con un rayón nuevo en la tapa. Si además la laptop queda en un escritorio "
             "compartido, un " + A(POST_CANDADO, "candado para laptop") + " completa la protección.</p>")},
        {"h2": "Qué revisar en el estuche antes de llevarlo",
         "html": (
             "<p>Más allá de la talla, hay detalles que se ven en dos minutos en el mostrador y que deciden si el "
             "estuche dura un semestre o varios años:</p>"
             "<ul>"
             "<li><strong>El cierre.</strong> Ábrelo y ciérralo varias veces con la laptop adentro. Tiene que correr "
             "sin forzar en las esquinas, que es donde se traba cuando la talla queda justa.</li>"
             "<li><strong>Las costuras de las esquinas.</strong> Son las que más sufren cuando el estuche se mete y se "
             "saca de la mochila todos los días.</li>"
             "<li><strong>El espacio del cargador.</strong> Si vas a llevarlo en el bolsillo, prueba que entre con el "
             "cable enrollado sin abultar contra la pantalla.</li>"
             "<li><strong>La tapa de la laptop.</strong> Si el equipo tiene la tapa de aluminio pulido, guarda la "
             "laptop siempre con la pantalla hacia adentro y sin objetos en el mismo compartimento.</li>"
             "</ul>"
             "<p>Para estudiantes que cargan laptop y cuadernos en la misma mochila, el estuche sencillo dentro de la "
             "mochila suele funcionar mejor que el de bolsillo, porque ocupa menos.</p>")},
        {"h2": "Cuándo NO te conviene un estuche",
         "html": (
             "<ul>"
             "<li><strong>Si la laptop viaja todos los días en transporte público con más cosas,</strong> el estuche "
             "por sí mismo no protege de golpes fuertes. Úsalo dentro de una mochila con compartimento acolchado.</li>"
             "<li><strong>Si la talla no coincide,</strong> no fuerces el cierre. Un estuche muy justo presiona la tapa "
             "y la pantalla.</li>"
             "<li><strong>Si la laptop casi no sale de la oficina,</strong> quizá te sirva más una "
             + A(POST_BASE, "base de enfriamiento") + " que un estuche.</li>"
             "</ul>")},
        {"h2": "Para tiendas: cómo surtir tallas sin quedarte con stock muerto",
         "html": (
             "<p>Las tiendas de Ambato, Riobamba y Santo Domingo que venden laptops de estudiantes y de oficina rotan "
             "más las tallas de 14 y 15,6. La de 17,3 se mueve menos, pero cuando alguien la necesita no hay otra que "
             "le sirva. Tener las cuatro tallas, aunque sea en pocas unidades, evita perder la venta.</p>"
             "<p>Un consejo práctico: ofrece el estuche en el momento en que entregas una laptop reparada o nueva. "
             "Es cuando el cliente piensa en cuidarla. Si tienes una laptop de muestra de cada tamaño en el local, "
             "el cliente prueba la talla en segundos y te ahorras el cambio del día siguiente.</p>")},
    ],
    "products": [6797, 6795, 6809, 6807, 6822, 10343],
    "cta_mid": {"title": "¿No sabes qué talla necesitas?",
                "text": "Envíanos el modelo de la laptop y te confirmamos qué estuche le queda.",
                "wa_text": "Hola, vengo del artículo de estuche para laptop y quiero saber qué talla necesito"},
    "cta_end": {"title": "Estuches para laptop por mayor",
                "text": "Crea tu cuenta comercial y mira los precios de distribuidor en estuches de 13,3 a 17,3 pulgadas.",
                "wa_text": "Hola, vengo del artículo de estuche para laptop y quiero cotizar al por mayor"},
    "faq": [
        {"q": "¿Una laptop de 15,6 entra en un estuche de 15 pulgadas?",
         "a": "La talla que corresponde es 15,6. Las pulgadas miden la pantalla y el equipo completo es más grande, así que mide el largo y el fondo antes de comprar."},
        {"q": "¿Qué estuche uso para una laptop de 16 pulgadas?",
         "a": "No hay una talla exacta de 16. Mide el equipo y prueba primero en un estuche de 17,3, que deja espacio de sobra."},
        {"q": "¿Puedo usar un estuche más grande que mi laptop?",
         "a": "Puedes, pero el equipo se mueve adentro y se golpea. Lo ideal es la talla justa con una pequeña holgura."},
        {"q": "¿Cuál es la diferencia entre el estuche sencillo y el de bolsillo?",
         "a": "El sencillo solo guarda la laptop. El de bolsillo diagonal suma un compartimento para el cargador, el mouse o papeles."},
    ],
    "fuentes": [PROD[6797]["url"], PROD[6809]["url"], PROD[6822]["url"], PROD[10343]["url"], PROD[6795]["url"]],
})


def main():
    os.makedirs(os.path.join(AQUI, "specs"), exist_ok=True)
    for s in SPECS:
        for i in s["products"]:
            p = PROD[i]
            assert p["stock"] == "instock" and p["img"], (s["n"], i)
        ruta = os.path.join(AQUI, "specs", f"{s['n']:02d}-{s['slug']}.json")
        json.dump(s, open(ruta, "w"), ensure_ascii=False, indent=2)
        print("escrito", os.path.relpath(ruta, AQUI))


if __name__ == "__main__":
    main()
