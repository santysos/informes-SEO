#!/usr/bin/env python3
"""Lote C del mes 3 (enero 2027): n = 4, 8, 12, 16, 20. Escribe specs/NN-slug.json."""
import json, os

AQUI = os.path.dirname(os.path.abspath(__file__))
B = "https://multitecnologiavyv.com"


def a(path, texto):
    return f'<a href="{B}{path}">{texto}</a>'


SPECS = []

# ─── 4 · Reloj biométrico ────────────────────────────────────────────────────
SPECS.append({
    "n": 4,
    "slug": "reloj-biometrico-control-de-asistencia",
    "title": "Reloj biométrico para control de asistencia: guía Control iD",
    "focus_kw": "reloj biométrico control de asistencia",
    "meta_desc": "Huella o rostro, cuántos empleados, software de nómina y datos biométricos: cómo elegir un reloj biométrico Control iD para registrar la asistencia.",
    "excerpt": "Qué diferencia hay entre un reloj de asistencia y un control de acceso, cuándo conviene huella o rostro, qué equipos Control iD sirven para marcar y qué dice la ley sobre jornada y datos biométricos.",
    "category": "Redes y seguridad",
    "tags": ["reloj biométrico", "control de asistencia", "Control iD", "reconocimiento facial", "nómina"],
    "featured": {"file": "img/reloj-biometrico-control-id-asistencia.webp",
                 "alt": "Terminales Control iD de reconocimiento facial y huella en un maletín de demostración"},
    "inline_image": {"file": "img/control-id-terminal-reconocimiento-facial.webp",
                     "alt": "Reloj biométrico Control iD con reconocimiento facial junto a una laptop de configuración",
                     "after_section": 2},
    "intro_html": (
        "<p>A fin de mes, la persona de talento humano abre el cuaderno de firmas y empieza la pelea: horas que no cuadran, "
        "un «llegué a las 8, pero firmé después» y horas extra que nadie puede probar. En una empresa de 15 personas eso "
        "consume un día entero; con 60, no hay forma de hacerlo bien.</p>"
        "<p>Un <strong>reloj biométrico para control de asistencia</strong> resuelve ese cierre: cada persona marca con su "
        "rostro o su huella y el sistema arma el reporte. En esta guía te explicamos en qué se diferencia de un control de "
        "acceso, qué equipos Control iD sirven para marcar asistencia, cómo elegir entre huella y rostro, y qué cuidar con los "
        "datos biométricos de tu personal en Ecuador.</p>"),
    "sections": [
        {"h2": "La respuesta corta: rostro si son muchos, huella si son pocos y el lugar es limpio",
         "html": (
             "<p>Para oficinas y empresas con mucho personal, un terminal de reconocimiento facial como el "
             + a("/producto/control-de-acceso-idface-3000-faces-rfid-mifare-qr-pin-control-id/", "iDFace de Control iD")
             + " marca sin contacto y no forma fila en la entrada. Para equipos pequeños, el "
             + a("/producto/control-de-acceso-idflex-v-2-huella-rfid-mifare-pin-control-id/", "iDFlex V2 con huella, tarjeta y PIN")
             + " cumple bien y Control iD lo ubica en su línea de control de asistencia.</p>"
             "<p>Lo que define la compra no es el lector sino el software: el reloj registra la marcación y un programa la "
             "convierte en horas trabajadas, atrasos y horas suplementarias. Pregunta eso primero.</p>")},
        {"h2": "Asistencia y control de acceso: el mismo equipo, dos trabajos distintos",
         "html": (
             "<p>Un control de acceso decide si la puerta se abre. Un reloj de asistencia registra a qué hora llegó y salió cada "
             "persona, para la nómina. Los terminales Control iD hacen las dos cosas, pero la instalación y el uso cambian:</p>"
             "<ul><li><strong>Solo asistencia:</strong> el equipo va en la pared de ingreso, conectado a la red, sin cerradura. "
             "Lo importante son los reportes.</li>"
             "<li><strong>Solo acceso:</strong> el equipo manda a una cerradura eléctrica y lleva botón de salida, fuente con "
             "respaldo y permisos por horario. Lo explicamos en nuestra guía de "
             + a("/redes-y-seguridad/control-de-acceso-oficinas/", "control de acceso para oficinas") + ".</li>"
             "<li><strong>Las dos cosas:</strong> la misma marcación abre la puerta y queda en el reporte de asistencia. Es "
             "común en bodegas y oficinas con un solo ingreso de personal.</li></ul>"
             "<p>Si el cliente solo quiere saber quién llegó tarde, no le vendas cerradura ni electroimán: te sale más barato y "
             "lo instalas en una mañana.</p>")},
        {"h2": "Qué equipos Control iD sirven para marcar asistencia",
         "html": (
             "<table><thead><tr><th>Equipo</th><th>Cómo identifica</th><th>Para qué empresa</th></tr></thead><tbody>"
             "<tr><td>iDFace</td><td>Rostro, tarjeta MIFARE, QR y PIN; pantalla táctil de 3,5\"</td><td>Oficinas y locales con 20 a 200 personas</td></tr>"
             "<tr><td>iDFace Max</td><td>Rostro y tarjeta; pantalla de 7\"</td><td>Plantas, colegios y empresas con varios turnos</td></tr>"
             "<tr><td>iDFlex V2</td><td>Huella, tarjeta MIFARE y PIN</td><td>Oficinas pequeñas, consultorios y talleres</td></tr>"
             "<tr><td>iDAccess Nano</td><td>Huella, tarjeta de 125 kHz y PIN</td><td>Puertas internas; pensado para acceso</td></tr>"
             "</tbody></table>"
             "<p>Según la ficha de Control iD, el iDFace admite más de 200.000 usuarios registrados, tiene grado de protección "
             "IP65 y trae dos cámaras Full HD, una de luz visible y otra infrarroja, con detección de rostro vivo. Eso último "
             "importa en asistencia: una foto en el celular no sirve para marcar por un compañero. Para el iDFlex, el fabricante "
             "declara capacidad para más de 6.000 huellas y más de 200.000 registros.</p>"
             "<p>El catálogo completo está en " + a("/categoria-producto/vigilancia-y-seguridad/controles-de-acceso/", "controles de acceso")
             + " y en la página de la marca " + a("/marca/control-id/", "Control iD") + ".</p>")},
        {"h2": "El software: de la marcación al reporte de nómina",
         "html": (
             "<p>Los terminales traen un software web integrado para ver registros y reglas desde el navegador. Para el cálculo "
             "de asistencia, Control iD ofrece RHiD, una plataforma en la nube que se usa desde el navegador o desde una app, con "
             "turnos y horarios configurables. El fabricante aclara que algunas funciones dependen de licencias, así que confírmalas "
             "antes de cotizar.</p>"
             "<p>El Código del Trabajo fija la jornada máxima en ocho horas diarias y cuarenta semanales (art. 47), y pone límite "
             "a las horas suplementarias: cuatro en un día y doce en la semana, con recargo del 50 % hasta las 24h00 y del 100 % "
             "entre las 24h00 y las 06h00 (art. 55). Con marcaciones confiables, ese cálculo sale del reporte y no de la memoria "
             "de nadie.</p>")},
        {"h2": "Cómo instalar un reloj biométrico sin que falle la primera semana",
         "html": (
             "<ol><li><strong>Cuenta usuarios y turnos.</strong> Con más de 30 personas entrando a la misma hora, el rostro evita la fila.</li>"
             "<li><strong>Elige la pared.</strong> A la altura de la cara, sin ventana ni puerta de vidrio detrás: el contraluz complica la lectura.</li>"
             "<li><strong>Lleva cable de red.</strong> Ethernet es más estable que wifi para descargar marcaciones.</li>"
             "<li><strong>Protege la energía.</strong> El iDFace usa fuente externa de 12 V 2 A; conéctala a un UPS.</li>"
             "<li><strong>Enrola con calma.</strong> Registra a cada persona con buena luz y prueba su marcación antes de que se vaya.</li>"
             "<li><strong>Corre un mes en paralelo.</strong> Compara el reporte con el registro anterior antes de pagar la nómina con él.</li></ol>")},
        {"h2": "Datos biométricos: lo que exige la ley de protección de datos",
         "html": (
             "<p>La Ley Orgánica de Protección de Datos Personales define el dato biométrico como el que permite identificar a "
             "una persona por sus características físicas, «como imágenes faciales o datos dactiloscópicos», y lo pone entre los "
             "datos sensibles (art. 4). Su tratamiento está prohibido salvo excepciones, entre ellas el consentimiento explícito "
             "del titular o el cumplimiento de obligaciones del ámbito laboral (art. 26).</p>"
             "<p>En la práctica: informa por escrito al personal para qué se usa el registro, ofrece tarjeta o PIN a quien no "
             "quiera marcar con el rostro y limita quién puede ver la base. Si tienes dudas sobre tu caso, consúltalo con tu "
             "asesor legal.</p>")},
        {"h2": "Cuándo NO te conviene un reloj biométrico",
         "html": (
             "<ul><li><strong>Equipos de campo.</strong> Si tu gente arranca en la obra o en ruta, un reloj en la oficina de Quito "
             "no registra nada; ahí sirve más una marcación desde app.</li>"
             "<li><strong>Menos de cinco personas con horario flexible.</strong> El costo del equipo pesa más que el problema.</li>"
             "<li><strong>Talleres con manos sucias o con cortes.</strong> La huella lee mal: elige rostro o tarjeta.</li>"
             "<li><strong>Sin quién saque los reportes.</strong> Un reloj que nadie revisa es una pared decorada.</li></ul>"
             "<p>Si eres instalador en Ambato, Riobamba o Guayaquil, despachamos los equipos desde Quito y te ayudamos a escoger "
             "el modelo antes de cotizar.</p>")},
    ],
    "products": [9467, 11914, 9468, 9465],
    "cta_mid": {"title": "¿Huella o rostro para tu empresa?",
                "text": "Cuéntanos cuántas personas marcan y en cuántos turnos, y te recomendamos el equipo Control iD.",
                "wa_text": "Hola, vengo del artículo de reloj biométrico para control de asistencia y quiero saber qué equipo me conviene"},
    "cta_end": {"title": "Equipos Control iD por mayor",
                "text": "Crea tu cuenta comercial y ve precios de distribuidor en relojes biométricos, lectores y accesorios.",
                "wa_text": "Hola, vengo del artículo de reloj biométrico para control de asistencia y quiero cotizar equipos Control iD"},
    "faq": [
        {"q": "¿Un control de acceso sirve también como reloj de asistencia?",
         "a": "Sí, los terminales Control iD registran cada marcación y esos datos sirven para la asistencia. La diferencia está en la instalación: para asistencia no hace falta cerradura, y para el cálculo de horas necesitas un software como RHiD."},
        {"q": "¿Qué es mejor para marcar asistencia, huella o rostro?",
         "a": "El rostro marca sin contacto y es más rápido cuando entra mucha gente a la vez. La huella funciona bien en grupos pequeños y en oficinas, pero lee peor con manos sucias o con cortes."},
        {"q": "¿Se puede engañar al reloj facial con una foto?",
         "a": "El iDFace trae detección de rostro vivo y usa una cámara infrarroja además de la de luz visible. Ese diseño está pensado para rechazar fotos y pantallas."},
        {"q": "¿Necesito el consentimiento de los empleados para usar biometría?",
         "a": "La ley ecuatoriana trata los datos biométricos como sensibles y solo permite usarlos en casos puntuales, como el consentimiento explícito o las obligaciones laborales. Informa por escrito al personal y ofrece una alternativa como tarjeta o PIN."},
    ],
    "fuentes": [
        "https://www.controlid.com.br/manual/idface-datasheet-es.pdf",
        "https://www.controlid.com.br/en/time-attendance/",
        "https://www.controlid.com.br/en/time-attendance/idflex/",
        "https://www.controlid.com.br/en/time-attendance/idface-max/",
        "https://www.controlid.com.br/en/time-attendance/rhid/",
        "https://www.trabajo.gob.ec/wp-content/uploads/2024/01/CODIGO_DEL_TRABAJO-CT.pdf",
        "https://consejodecomunicacion.gob.ec/wp-content/uploads/downloads/2021/07/lotaip/Ley%20Org%C3%A1nica%20de%20Protecci%C3%B3n%20de%20Datos%20Personales.pdf",
        "https://multitecnologiavyv.com/producto/control-de-acceso-idface-3000-faces-rfid-mifare-qr-pin-control-id/",
    ],
})

# ─── 8 · Protector / regulador de voltaje ────────────────────────────────────
SPECS.append({
    "n": 8,
    "slug": "protector-de-voltaje-joules-regulador",
    "title": "Protector de voltaje: cuántos joules y VA necesitas",
    "focus_kw": "protector de voltaje joules",
    "meta_desc": "300 o 900 joules, 1000 o 4000 VA: qué protege un protector de voltaje, cuándo hace falta un regulador y en qué caso necesitas un UPS. Guía con tabla.",
    "excerpt": "Qué significan los joules de un protector de voltaje, cómo calcular los VA de un regulador y cuándo ninguno de los dos alcanza y hace falta un UPS.",
    "category": "Componentes y accesorios",
    "tags": ["protector de voltaje", "regulador de voltaje", "joules", "AVR", "protección de energía"],
    "featured": {"pexels_query": "power strip surge protector plugs",
                 "alt": "Regleta con varios enchufes conectados, protegida contra picos de voltaje"},
    "inline_image": {"pexels_query": "electrical outlet wall plug closeup",
                     "alt": "Enchufe conectado a un tomacorriente de pared",
                     "after_section": 3},
    "intro_html": (
        "<p>«Deme un protector de 900 joules». Esa frase llega al mostrador de una tienda de computación casi siempre "
        "después de un problema: se quemó la fuente de una PC, una refrigeradora quedó muda después de un corte o un router "
        "amaneció sin luces. El cliente sabe que necesita protección, pero no sabe si le sirve un protector, un regulador o un UPS.</p>"
        "<p>En esta guía te explicamos qué significan los <strong>joules de un protector de voltaje</strong>, cómo leer los VA "
        "y los vatios de un regulador, y cómo elegir cada equipo según lo que conecta el cliente, con modelos APlus de nuestro catálogo.</p>"),
    "sections": [
        {"h2": "La respuesta corta: joules para los picos, VA para la carga",
         "html": (
             "<p>Los <strong>joules</strong> miden cuánta energía de un pico puede absorber el protector antes de que su pieza "
             "de protección, el varistor o MOV, se agote. A más joules, más margen: un protector de 900 joules aguanta más que "
             "uno de 300 J.</p>"
             "<p>Los <strong>VA</strong> miden cuánta carga soporta un regulador. Ahí no se trata de picos sino de mantener el "
             "voltaje estable cuando baja o sube por un rato. Y si lo que necesitas es que el equipo siga encendido durante un "
             "corte, ninguno de los dos sirve: eso es trabajo de un UPS.</p>")},
        {"h2": "Qué hace un protector de voltaje además de absorber picos",
         "html": (
             "<p>Los protectores APlus de nuestro catálogo cortan la energía cuando el voltaje sube o baja demasiado y la "
             "devuelven después de un retardo. El " + a("/producto/protector-de-voltaje-15a-110v-300-joules-negro/", "PlusGuard 5B-15A de 300 joules")
             + ", por ejemplo, tiene selector de retardo de 15 segundos, 30 segundos o 3 minutos, control por microprocesador e "
             "indicadores LED.</p>"
             "<p>Ese retardo importa: cuando vuelve la luz después de un corte, la red suele llegar con sobretensiones. Esperar "
             "antes de reconectar evita que el equipo reciba ese golpe. El retardo de 3 minutos se usa con equipos de compresor, "
             "como refrigeradoras, que necesitan tiempo antes de volver a arrancar.</p>"
             "<p>El amperaje es el otro dato. A 110 V, un protector de 15 A soporta en teoría unos 1.650 W (110 × 15). Uno de 10 A "
             "llega a unos 1.100 W: alcanza para una PC con monitor, no para una cafetera y un microondas juntos.</p>")},
        {"h2": "300 o 900 joules: cuál pedir según el equipo",
         "html": (
             "<table><thead><tr><th>Equipo</th><th>Qué hace</th><th>Dato que manda</th><th>Ejemplo en catálogo</th></tr></thead><tbody>"
             "<tr><td>Protector 15 A 110 V, 300 J</td><td>Corta por alto y bajo voltaje; absorbe picos</td><td>Retardo de 15 s a 3 min</td><td>"
             + a("/producto/protector-de-voltaje-15a-110v-300-joules-negro/", "PlusGuard 5B-15A") + "</td></tr>"
             "<tr><td>Protector 15 A 110 V, 900 J</td><td>Lo mismo, con más margen para picos</td><td>900 joules</td><td>"
             + a("/producto/ap-protector-de-voltaje-15a-110v-900-joules-blanco/", "Protector 900 J blanco") + "</td></tr>"
             "<tr><td>Protector 10 A, 4 tomas, 900 J</td><td>Protege varios equipos de escritorio</td><td>4 tomas</td><td>"
             + a("/producto/ap-protector-de-voltaje-10a-110v-4-tomas-900-joules-blanco/", "Protector 4 tomas") + "</td></tr>"
             "<tr><td>Protector 20 A 220 V, 900 J</td><td>Para equipos que trabajan a 220 V</td><td>Voltaje 220 V</td><td>"
             + a("/producto/protector-de-voltaje-20a-220v-900-joules-blanco/", "Protector 220 V") + "</td></tr>"
             "<tr><td>Regulador 1000 VA / 500 W</td><td>Estabiliza el voltaje en 3 pasos</td><td>VA y vatios</td><td>"
             + a("/producto/ap-regulador-de-voltaje-1000va-500w-8-tomas-2-pto-rj11/", "PlusShield 1") + "</td></tr>"
             "<tr><td>Regulador 4000 VA / 2000 W</td><td>Estabiliza cargas grandes, pantalla LCD</td><td>VA y vatios</td><td>"
             + a("/producto/ap-regulador-de-voltaje-4000va-2000w-8-tomas-5-15r-1-toma-i-635-320-joules/", "PlusShield 9") + "</td></tr>"
             "</tbody></table>"
             "<p>Regla práctica: 300 joules para un televisor o un router en zona tranquila; 900 joules para la PC de la "
             "oficina, el equipo de sonido o cualquier cosa cara que esté en una zona con tormentas o con cortes frecuentes.</p>")},
        {"h2": "Cómo calcular los VA de un regulador",
         "html": (
             "<p>Un regulador mantiene el voltaje dentro de un rango cuando la red baja o sube por minutos u horas, algo que el "
             "protector no hace: el protector, en ese caso, corta. La serie PlusShield de APlus regula en 3 pasos y tiene "
             "demora de reconexión de 2, 10 o 30 segundos.</p>"
             "<ol><li><strong>Suma los vatios</strong> de lo que vas a conectar. Están en la etiqueta o en la fuente de cada equipo.</li>"
             "<li><strong>Mira los vatios del regulador</strong> además de los VA. El de 1000 VA entrega 500 W; el de 4000 VA, 2000 W.</li>"
             "<li><strong>Deja margen.</strong> Que la carga quede bastante por debajo del máximo, para que el equipo no trabaje al límite.</li>"
             "<li><strong>Cuenta las tomas.</strong> El PlusShield 1 tiene 4 salidas reguladas y 4 extendidas: lo delicado va en las reguladas.</li>"
             "<li><strong>Revisa la toma de pared.</strong> El regulador de 4000 VA trae además una toma I-635, distinta de la doméstica.</li></ol>")},
        {"h2": "Dónde se nota más la diferencia",
         "html": (
             "<p>En las oficinas de Quito el problema típico son los cortes breves y los picos al volver la luz: un protector "
             "con retardo resuelve casi todo. En negocios de la Costa, como en Guayaquil o Manta, la temporada de lluvias trae "
             "tormentas eléctricas y conviene subir a 900 joules. En zonas rurales o al final de una línea larga, donde el "
             "voltaje se queda bajo durante horas, el regulador es el que mantiene trabajando a los equipos.</p>"
             "<p>En una tienda de computación conviene tener a mano el protector de 15 A para PC y televisor. Los reguladores "
             "grandes suelen ir a talleres, consultorios y oficinas con varias estaciones. Tienes todo en "
             + a("/categoria-producto/componentes-de-pc/proteccion-de-energia/", "protección de energía") + ".</p>")},
        {"h2": "Qué leer en la etiqueta antes de vender un protector",
         "html": (
             "<p>Dos protectores pueden verse iguales y servir para cosas distintas. Antes de entregarlo, confirma con el cliente estos datos:</p>"
             "<ul><li><strong>Voltaje:</strong> 110 V para los tomacorrientes comunes; 220 V solo para equipos que trabajan a ese voltaje. Confundirlos daña el equipo o deja sin protección.</li>"
             "<li><strong>Amperaje:</strong> 10, 15 o 20 A. Multiplica por el voltaje y compáralo con la suma de lo que se va a conectar.</li>"
             "<li><strong>Joules:</strong> el margen ante picos. Para equipos caros, 900 J.</li>"
             "<li><strong>Retardo:</strong> que se pueda elegir, para usar el largo con refrigeradoras.</li>"
             "<li><strong>Número de tomas:</strong> un protector de una toma con una regleta encima termina sobrecargado.</li></ul>"
             "<p>Si el cliente vuelve porque el protector «se apaga solo», pregunta qué conectó: muchas veces es una carga mayor a su amperaje o un voltaje que realmente está fuera de rango.</p>")},
        {"h2": "Cuándo NO te conviene un protector ni un regulador",
         "html": (
             "<ul><li><strong>Si el equipo no puede apagarse de golpe.</strong> Un servidor, un NVR de cámaras o la caja de un "
             "local necesitan batería. Compara modelos en nuestra "
             + a("/marcas-y-comparativas/comparativa-ups-aplus-forza-cdp-powest/", "comparativa de UPS") + ".</li>"
             "<li><strong>Para conectar más cosas a una toma.</strong> Una regleta sin protección no reemplaza a un protector, y "
             "un protector no reemplaza a una instalación eléctrica en buen estado.</li>"
             "<li><strong>Si el problema es la tierra.</strong> Sin conexión a tierra, ningún protector disipa bien un pico. "
             "Pide a un electricista que la compruebe.</li></ul>")},
    ],
    "products": [7635, 7634, 7633, 7644, 7645, 7655],
    "cta_mid": {"title": "¿Protector, regulador o UPS?",
                "text": "Dinos qué equipos quiere proteger tu cliente y te ayudamos a elegir el modelo APlus.",
                "wa_text": "Hola, vengo del artículo de protector de voltaje y joules y quiero saber qué equipo me conviene"},
    "cta_end": {"title": "Protección de energía por mayor",
                "text": "Crea tu cuenta comercial y ve precios de distribuidor en protectores, reguladores y UPS APlus.",
                "wa_text": "Hola, vengo del artículo de protector de voltaje y joules y quiero cotizar al por mayor"},
    "faq": [
        {"q": "¿Qué significan los joules en un protector de voltaje?",
         "a": "Indican cuánta energía de un pico puede absorber el protector antes de que su varistor se agote. Más joules significan más margen ante picos fuertes o repetidos."},
        {"q": "¿Un protector de voltaje sirve para la refrigeradora?",
         "a": "Sí, si tiene retardo de reconexión largo. Los protectores APlus permiten elegir 3 minutos, que es el tiempo que conviene dar a un compresor antes de que vuelva a arrancar."},
        {"q": "¿Cuál es la diferencia entre un protector y un regulador de voltaje?",
         "a": "El protector corta la energía cuando el voltaje se sale de rango y absorbe picos. El regulador corrige el voltaje para que el equipo siga funcionando cuando la red baja o sube."},
        {"q": "¿El regulador mantiene encendida la PC en un corte de luz?",
         "a": "No. El regulador no tiene batería, así que en un corte todo se apaga. Para eso necesitas un UPS."},
    ],
    "fuentes": [
        "https://multitecnologiavyv.com/producto/protector-de-voltaje-15a-110v-300-joules-negro/",
        "https://multitecnologiavyv.com/producto/protector-de-voltaje-20a-220v-900-joules-blanco/",
        "https://multitecnologiavyv.com/producto/ap-regulador-de-voltaje-1000va-500w-8-tomas-2-pto-rj11/",
        "https://multitecnologiavyv.com/producto/ap-regulador-de-voltaje-4000va-2000w-8-tomas-5-15r-1-toma-i-635-320-joules/",
    ],
})

# ─── 12 · Analítica IA en cámaras IP ─────────────────────────────────────────
SPECS.append({
    "n": 12,
    "slug": "camaras-ip-con-inteligencia-artificial",
    "title": "Cámaras IP con inteligencia artificial: qué detectan",
    "focus_kw": "cámaras IP con inteligencia artificial",
    "meta_desc": "Personas, vehículos, cruce de línea, perímetro y placas: qué detecta cada analítica de una cámara IP con IA y cómo configurarla para no recibir falsas alarmas.",
    "excerpt": "Qué analíticas traen las cámaras IP con inteligencia artificial, en qué se diferencian de la detección de movimiento, qué hace la cámara y qué hace el NVR, y cómo configurarlas.",
    "category": "Redes y seguridad",
    "tags": ["cámaras IP", "inteligencia artificial", "analítica de video", "Tiandy", "NVR"],
    "featured": {"pexels_query": "security camera building wall night",
                 "alt": "Cámara de seguridad instalada en la pared de un edificio"},
    "inline_image": {"pexels_query": "parking lot cars aerial",
                     "alt": "Vista de un parqueadero con varios vehículos",
                     "after_section": 2},
    "intro_html": (
        "<p>El dueño de una bodega activa las alertas de su sistema de cámaras un viernes y el lunes las apaga: 300 "
        "notificaciones por sombras, gatos, lluvia y el foco del vecino. Desde entonces, nadie mira el celular cuando suena. "
        "Ese es el problema que resuelven las <strong>cámaras IP con inteligencia artificial</strong>.</p>"
        "<p>En esta guía te explicamos qué detecta cada analítica, en qué se diferencia de la detección de movimiento, cuándo "
        "la hace la cámara y cuándo el NVR, y cómo configurarla para que las alertas valgan la pena. Los ejemplos son de "
        "modelos Tiandy que tenemos en catálogo.</p>"),
    "sections": [
        {"h2": "La respuesta corta: la IA distingue qué se mueve y avisa solo cuando importa",
         "html": (
             "<p>La detección de movimiento clásica compara un cuadro con el siguiente y avisa ante cualquier cambio. La "
             "analítica con IA clasifica lo que ve: persona, vehículo o nada que importe. Así puedes pedir «avísame si una "
             "persona cruza esta línea después de las 19h00» y olvidarte del perro.</p>"
             "<p>Para un instalador, eso cambia la conversación con el cliente: ya no vendes «cámaras que graban», vendes "
             "alertas que alguien va a atender.</p>")},
        {"h2": "Las cinco analíticas que más se piden y dónde sirven",
         "html": (
             "<table><thead><tr><th>Analítica</th><th>Qué hace</th><th>Dónde sirve</th><th>Ejemplo Tiandy</th></tr></thead><tbody>"
             "<tr><td>Detección de personas y vehículos</td><td>Filtra la alerta según el tipo de objeto</td><td>Patios, accesos, bodegas</td><td>"
             + a("/producto/camara-ip-sk-color-maker-tipo-bala-4mp-2-8mm-ir-30m-mic-poe-tc-c34qn-2gna-tiandy/", "Bala 4 MP TC-C34QN") + "</td></tr>"
             "<tr><td>Cruce de línea</td><td>Avisa cuando algo atraviesa una línea virtual</td><td>Puertas, cerramientos, rampas</td><td>"
             + a("/producto/camara-ip-sk-tipo-domo-4mp-2-8mm-ir-30m-mic-poe-tc-c34hs-tiandy/", "Domo 4 MP TC-C34HS") + "</td></tr>"
             "<tr><td>Perímetro</td><td>Avisa cuando algo entra en una zona marcada</td><td>Bodegas de noche, terrazas</td><td>"
             + a("/producto/camara-ip-sk-star-tipo-bala-4mp-2-8mm-ir-50m-ip67-mic-poe-tc-c34gs-tiandy/", "Bala 4 MP TC-C34GS") + "</td></tr>"
             "<tr><td>Lectura de placas (LPR)</td><td>Lee la placa del vehículo</td><td>Parqueaderos, garitas de conjuntos</td><td>"
             + a("/producto/camara-ip-lpr-4mp-tipo-bala-motorizada-2-8-12-mm-tc-c34lq-2-8-tiandy/", "LPR 4 MP TC-C34LQ") + "</td></tr>"
             "<tr><td>Reconocimiento facial</td><td>Compara rostros con una base cargada</td><td>Accesos con lista de personas</td><td>"
             + a("/producto/nvr-ia-ip-20ch-vga-hdmi-usb-rj45-r3120-2mc-tiandy/", "NVR R3120-2MC") + "</td></tr>"
             "</tbody></table>"
             "<p>La TC-C34QN de la tabla, por ejemplo, es una bala de 4 MP (2560×1440 a 30 cuadros por segundo) con compresión "
             "H.265, infrarrojo de 30 metros, micrófono integrado y protección IP67, además de la detección de personas y vehículos.</p>")},
        {"h2": "Qué hace la cámara y qué hace el NVR",
         "html": (
             "<p>Hay dos formas de tener analítica. En la primera, la cámara procesa la imagen y manda al NVR la alerta ya "
             "clasificada; el NVR puede ser sencillo. En la segunda, el NVR hace el análisis sobre el video de cámaras comunes.</p>"
             "<p>El NVR Tiandy R3120-2MC, de 20 canales, es del segundo tipo: según su ficha en nuestra tienda, trae cruce de "
             "línea, reconocimiento facial con capacidad de hasta 20.000 imágenes, lectura de placas, detección de cascos y "
             "mapas de calor. Admite un disco de hasta 10 TB y 100 Mbps de ancho de banda de entrada.</p>"
             "<p>Si el cliente ya tiene cámaras IP sin IA, un NVR con analítica le da alertas sin cambiar todo el sistema. Si "
             "parte de cero, las cámaras con IA reparten el trabajo y el sistema crece mejor. Para el cableado, revisa nuestra guía de "
             + a("/redes-y-seguridad/switch-poe-camaras-ip/", "switch PoE para cámaras IP") + ".</p>")},
        {"h2": "Cómo configurar alertas que la gente sí atienda",
         "html": (
             "<ol><li><strong>Define el horario.</strong> La alerta de la bodega solo de 19h00 a 07h00; en horario de atención, solo graba.</li>"
             "<li><strong>Dibuja la línea donde nadie pasa por error.</strong> En el cerramiento, no en la vereda.</li>"
             "<li><strong>Elige el objeto.</strong> Persona para la puerta peatonal, vehículo para la rampa.</li>"
             "<li><strong>Ajusta la sensibilidad</strong> después de una semana, mirando qué alertas fueron falsas.</li>"
             "<li><strong>Decide quién recibe la alerta.</strong> El guardia o el dueño; no las diez personas de la oficina.</li>"
             "<li><strong>Prueba de noche.</strong> Camina frente a la cámara con las luces apagadas y confirma que la alerta llega.</li></ol>")},
        {"h2": "Tres escenarios típicos de instalación en Ecuador",
         "html": (
             "<p>En una bodega del sur de Quito, dos balas con perímetro sobre el patio de carga pueden dar el primer aviso antes "
             "de la ronda nocturna. En un conjunto habitacional de Cuenca, una cámara LPR en la garita registra qué placas entran y "
             "a qué hora. En un parqueadero de Guayaquil, la detección de vehículos en la rampa de salida separa los autos de "
             "los peatones que cruzan.</p>"
             "<p>En los tres escenarios la clave es la misma: pocas cámaras con la analítica correcta, bien ubicadas. Si el cliente "
             "todavía tiene un sistema análogo, primero lee " + a("/redes-y-seguridad/camaras-ip-vs-analogas/", "cámaras IP vs análogas")
             + "; el resto del catálogo está en " + a("/categoria-producto/vigilancia-y-seguridad/div-camaras-ip/", "cámaras IP") + ".</p>")},
        {"h2": "Lo que la IA cambia en la grabación y en la búsqueda",
         "html": (
             "<p>La analítica también sirve cuando nadie mira el celular. Cada alerta queda marcada en la línea de tiempo del NVR, "
             "así que buscar «personas en la puerta de carga entre las 22h00 y las 05h00» toma minutos en lugar de revisar la noche completa a velocidad rápida.</p>"
             "<p>Dos ajustes ayudan a cuidar el disco:</p>"
             "<ul><li><strong>Compresión H.265.</strong> La TC-C34QN admite S+265 y H.265, con tasas de 32 Kbps a 6 Mbps según la configuración. Una tasa menor guarda más días con la misma imagen útil.</li>"
             "<li><strong>Más calidad en los eventos.</strong> Muchos NVR permiten subir la calidad cuando hay una alerta y bajarla el resto del tiempo.</li></ul>"
             "<p>Antes de entregar la instalación, enseña al cliente a filtrar eventos por cámara y por hora. Es la función que más usa después de un incidente, y la que menos se explica.</p>")},
        {"h2": "Reconocimiento facial y la ley de datos",
         "html": (
             "<p>La Ley Orgánica de Protección de Datos Personales considera las imágenes faciales usadas para identificar a "
             "alguien como datos biométricos, y estos son datos sensibles con tratamiento restringido. Antes de cargar una base "
             "de rostros, el cliente debe tener claro para qué la usa y con qué base legal. Las alertas de persona o vehículo no "
             "identifican a nadie y son más sencillas de justificar.</p>")},
        {"h2": "Cuándo NO te conviene pagar por analítica con IA",
         "html": (
             "<ul><li><strong>Interiores con gente todo el día.</strong> En un almacén abierto al público, la alerta de persona sonaría sin parar; ahí basta grabar.</li>"
             "<li><strong>Nadie atiende las alertas.</strong> Si el cliente no va a mirar el celular, la IA solo ayuda a buscar en la grabación.</li>"
             "<li><strong>Escenas mal iluminadas o lejanas.</strong> Si la persona ocupa unos pocos píxeles, la clasificación falla; acerca la cámara o cambia el lente.</li></ul>")},
    ],
    "products": [12826, 9501, 9499, 10389, 12822],
    "cta_mid": {"title": "¿Qué analítica necesita tu proyecto?",
                "text": "Cuéntanos qué quiere vigilar tu cliente y a qué hora, y te decimos qué cámara o NVR Tiandy sirve.",
                "wa_text": "Hola, vengo del artículo de cámaras IP con inteligencia artificial y quiero saber qué equipo me conviene"},
    "cta_end": {"title": "Cámaras Tiandy con IA por mayor",
                "text": "Crea tu cuenta comercial y ve precios de distribuidor en cámaras IP y NVR con analítica.",
                "wa_text": "Hola, vengo del artículo de cámaras IP con inteligencia artificial y quiero cotizar al por mayor"},
    "faq": [
        {"q": "¿Qué diferencia hay entre detección de movimiento y analítica con IA?",
         "a": "La detección de movimiento avisa ante cualquier cambio en la imagen, incluidas sombras y animales. La IA clasifica el objeto y avisa solo si es una persona o un vehículo en la zona que marcaste."},
        {"q": "¿Puedo agregar inteligencia artificial a cámaras que ya tengo?",
         "a": "Sí, si son cámaras IP compatibles y usas un NVR con analítica, como el Tiandy R3120-2MC. El NVR hace el análisis sobre el video que recibe."},
        {"q": "¿Qué es el cruce de línea en una cámara?",
         "a": "Es una línea virtual que dibujas sobre la imagen. Cuando una persona o un vehículo la atraviesa, el sistema genera una alerta y marca el evento en la grabación."},
        {"q": "¿Las cámaras con IA funcionan de noche?",
         "a": "Sí, mientras el infrarrojo o la luz del lugar permitan ver a la persona con suficiente detalle. Prueba la alerta de noche antes de entregar la instalación."},
    ],
    "fuentes": [
        "https://multitecnologiavyv.com/producto/camara-ip-sk-color-maker-tipo-bala-4mp-2-8mm-ir-30m-mic-poe-tc-c34qn-2gna-tiandy/",
        "https://multitecnologiavyv.com/producto/camara-ip-sk-tipo-domo-4mp-2-8mm-ir-30m-mic-poe-tc-c34hs-tiandy/",
        "https://multitecnologiavyv.com/producto/nvr-ia-ip-20ch-vga-hdmi-usb-rj45-r3120-2mc-tiandy/",
        "https://multitecnologiavyv.com/producto/camara-ip-lpr-4mp-tipo-bala-motorizada-2-8-12-mm-tc-c34lq-2-8-tiandy/",
        "https://consejodecomunicacion.gob.ec/wp-content/uploads/downloads/2021/07/lotaip/Ley%20Org%C3%A1nica%20de%20Protecci%C3%B3n%20de%20Datos%20Personales.pdf",
    ],
})

# ─── 16 · Cámara web para oficina ────────────────────────────────────────────
SPECS.append({
    "n": 16,
    "slug": "camara-web-para-oficina",
    "title": "Cámara web para oficina: 720p o 1080p y qué micrófono",
    "focus_kw": "cámara web para oficina",
    "meta_desc": "720p o 1080p, micrófono integrado o audífono, luz y conexión: cómo elegir la cámara web para las reuniones de tu oficina sin comprar de más.",
    "excerpt": "Cuándo alcanza una cámara 720p y cuándo conviene 1080p, si el micrófono integrado basta o hace falta audífono, y cómo dejar lista la estación para videollamadas.",
    "category": "Componentes y accesorios",
    "tags": ["cámara web", "videollamadas", "VT", "Deltatech", "teletrabajo"],
    "featured": {"pexels_query": "webcam on monitor video call office",
                 "alt": "Cámara web sobre el monitor de una computadora de oficina"},
    "inline_image": {"file": "img/audifonos-call-center-vt.webp",
                     "alt": "Exhibición de audífonos VT para call center y un altavoz de conferencia sobre una mesa",
                     "after_section": 3},
    "intro_html": (
        "<p>La gerente aparece en la reunión con la cara en sombra, el audio suena a lata y alguien pregunta por tercera vez "
        "«¿me escuchan?». La laptop tiene cámara, pero está en una base, mirando al techo, y el monitor externo no tiene ninguna. "
        "En muchas oficinas el problema de las videollamadas se arregla con una cámara de escritorio y un buen micrófono.</p>"
        "<p>En esta guía te explicamos cómo elegir la <strong>cámara web para oficina</strong>: cuándo basta 720p, cuándo "
        "conviene 1080p, si el micrófono integrado alcanza y qué ajustes valen más que la resolución.</p>"),
    "sections": [
        {"h2": "La respuesta corta: 1080p para quien da la cara, 720p para el resto",
         "html": (
             "<p>Para gerencia, ventas y cualquiera que presente a clientes, una cámara <strong>1080p</strong> (1920×1080) "
             "da una imagen más nítida y aguanta mejor el recorte cuando la plataforma ajusta el encuadre. Para soporte interno "
             "y reuniones de equipo, una <strong>720p</strong> (1280×720) cumple y pesa menos en la conexión.</p>"
             "<p>En audio, la regla cambia: si la persona habla en un espacio compartido, un audífono con micrófono le gana a "
             "cualquier micrófono integrado.</p>")},
        {"h2": "Qué opciones hay en nuestro catálogo",
         "html": (
             "<table><thead><tr><th>Modelo</th><th>Resolución</th><th>Audio</th><th>Para quién</th></tr></thead><tbody>"
             "<tr><td>" + a("/producto/web-cam-v100/", "VT V100") + "</td><td>1080p (1920×1080)</td><td>Micrófono estéreo integrado</td><td>Gerencia, ventas, salas pequeñas</td></tr>"
             "<tr><td>" + a("/producto/camara-web-1080p-mod-a5/", "Deltatech A5") + "</td><td>1080p</td><td>Consulta la ficha</td><td>Estaciones de trabajo</td></tr>"
             "<tr><td>" + a("/producto/camara-web-720p-mod-q2/", "Deltatech Q2") + "</td><td>720p</td><td>Consulta la ficha</td><td>Soporte, aulas, reuniones internas</td></tr>"
             "</tbody></table>"
             "<p>La VT V100 se conecta por USB 2.0 sin instalar controladores y su ficha indica compatibilidad con Teams, "
             "Zoom, Google Meet y Skype. Las tres están en " + a("/categoria-producto/accesorios-computadoras/camara-web/", "cámaras web")
             + ".</p>")},
        {"h2": "La luz y la ubicación pesan más que los megapíxeles",
         "html": (
             "<p>Una 1080p frente a una ventana muestra una silueta. Una 720p con la luz de frente se ve bien. Antes de subir de "
             "resolución, revisa esto:</p>"
             "<ul><li><strong>Luz de frente o de lado</strong>, nunca detrás de la persona.</li>"
             "<li><strong>Cámara a la altura de los ojos</strong>, sobre el monitor externo y no en la laptop que está a un costado.</li>"
             "<li><strong>Fondo ordenado</strong>: un archivador desordenado distrae más que una imagen algo menos nítida.</li>"
             "<li><strong>Tapa de privacidad</strong> para cuando no estás en llamada; hay un "
             + a("/producto/cubre-lente-para-camara-web-laptop/", "cubre lente para cámara web") + " que se pega en el marco.</li></ul>")},
        {"h2": "Micrófono integrado o audífono: depende del ruido",
         "html": (
             "<p>El micrófono de la cámara capta la sala completa: sirve para una persona en una oficina cerrada o para una mesa "
             "pequeña con tres personas. En un espacio abierto, capta también al compañero de al lado y al teclado.</p>"
             "<p>Para quien pasa el día en llamadas, un audífono USB con micrófono de brazo es lo que ordena el audio. Los "
             "audífonos VT de nuestro catálogo, como el " + a("/producto/audifono-para-call-center-monoaural-vt1000m-y-cable-usb01-compatible-con-softphone-skype-teams-avaya-cisco-jabber-3cx/", "VT1000M monoaural USB")
             + ", son compatibles con softphones como Teams y Skype. Tienes más modelos en "
             + a("/categoria-producto/audifonos-y-parlantes/audifonos-vt/", "audífonos VT") + ".</p>"
             "<p>Para quien graba clases o capacitaciones, un micrófono USB de pedestal mejora la voz sin ocupar la cabeza.</p>")},
        {"h2": "Cómo dejar lista una estación de videollamada",
         "html": (
             "<ol><li><strong>Conecta la cámara a un puerto USB directo</strong> de la PC, no a un hub sin alimentación.</li>"
             "<li><strong>Elige la cámara y el micrófono</strong> en la configuración de Teams, Zoom o Meet: muchas veces la app sigue usando los de la laptop.</li>"
             "<li><strong>Haz una llamada de prueba</strong> y mira cómo te ve el otro lado, con la luz real de la oficina.</li>"
             "<li><strong>Usa cable de red</strong> si la imagen se congela: el wifi saturado afecta más que la resolución.</li>"
             "<li><strong>Deja una etiqueta</strong> con qué cámara y qué audífono usa cada puesto, para soporte.</li></ol>"
             "<p>Si la PC está debajo del escritorio, mide la distancia hasta el monitor antes de comprar. Un cable corto obliga a usar una extensión USB, y las extensiones largas sin alimentación son una causa común de imágenes que se cortan o cámaras que desaparecen a mitad de la reunión.</p>")},
        {"h2": "Comprar para toda la oficina",
         "html": (
             "<p>Cuando una empresa en Quito equipa a 30 personas, conviene no comprar todo igual: 1080p con micrófono para "
             "gerencia y comerciales, 720p para soporte y administración, y audífono para quien atiende llamadas. Las oficinas "
             "con sucursales en Cuenca o Loja suelen estandarizar el mismo modelo para que soporte resuelva todo por teléfono.</p>"
             "<p>Si vendes a empresas, ofrece la cámara junto al audífono y la tapa de privacidad: es la misma compra y el "
             "cliente la agradece.</p>")},
        {"h2": "Errores frecuentes al comprar cámaras web para la empresa",
         "html": (
             "<ul><li><strong>Comprar por megapíxeles.</strong> Una cifra alta en la caja no compensa una mala ubicación ni una ventana detrás de la persona.</li>"
             "<li><strong>Olvidar el audio.</strong> En una reunión se tolera una imagen regular; un audio malo obliga a repetir todo.</li>"
             "<li><strong>No probar con la PC del cliente.</strong> Equipos antiguos con puertos USB flojos o compartidos dan cortes que parecen falla de la cámara.</li>"
             "<li><strong>Dejar la cámara fija en una sola posición.</strong> Si la persona usa la laptop y el monitor, la cámara va donde mira la mayor parte del tiempo: casi siempre el monitor grande.</li>"
             "<li><strong>No pensar en la privacidad.</strong> Una cámara siempre apuntando a un puesto genera incomodidad; la tapa resuelve el tema por muy poco.</li></ul>")},
        {"h2": "Aulas, consultorios y atención en línea",
         "html": (
             "<p>Fuera de la oficina tradicional, la cámara web tiene otros usos con necesidades distintas. En colegios y "
             "universidades que dictan clases híbridas, la cámara apunta al docente y a la pizarra, y lo que más importa es el "
             "micrófono: la voz del profesor tiene que llegar clara a quien está en casa.</p>"
             "<p>En consultorios que atienden por videollamada, la imagen de frente y bien iluminada genera confianza en el "
             "paciente, y la tapa de privacidad tranquiliza entre consulta y consulta. En atención al cliente por video, una 720p "
             "con audífono rinde más que una 1080p con el micrófono de la sala.</p>"
             "<p>En todos los casos, prueba la instalación con una llamada real antes de dar el trabajo por terminado.</p>")},
        {"h2": "Cuándo NO te conviene comprar una cámara web",
         "html": (
             "<ul><li><strong>Llamadas ocasionales desde la laptop</strong> abierta frente a la persona: la cámara integrada basta.</li>"
             "<li><strong>Salas de reunión para muchas personas:</strong> una cámara de escritorio no abarca una mesa larga; ahí hace falta un equipo de sala.</li>"
             "<li><strong>El problema es el internet:</strong> si la imagen se congela con cualquier cámara, cambiarla no arregla nada.</li></ul>")},
    ],
    "products": [6974, 6732, 6733, 6734, 11554, 6882],
    "cta_mid": {"title": "¿Equipas una oficina completa?",
                "text": "Dinos cuántos puestos y qué tipo de reuniones tienen, y te armamos la combinación de cámaras y audífonos.",
                "wa_text": "Hola, vengo del artículo de cámara web para oficina y quiero saber qué modelo me conviene"},
    "cta_end": {"title": "Cámaras web y audífonos por mayor",
                "text": "Crea tu cuenta comercial y ve precios de distribuidor en cámaras web, audífonos VT y accesorios.",
                "wa_text": "Hola, vengo del artículo de cámara web para oficina y quiero cotizar al por mayor"},
    "faq": [
        {"q": "¿Se nota la diferencia entre una cámara 720p y una 1080p?",
         "a": "Sí, sobre todo en pantalla completa y cuando la plataforma recorta el encuadre. En una ventana pequeña dentro de una reunión grande, la diferencia es menor que la que produce una buena iluminación."},
        {"q": "¿La cámara web necesita controladores?",
         "a": "Las cámaras USB de oficina suelen funcionar al conectarlas. La VT V100, por ejemplo, es plug and play por USB 2.0."},
        {"q": "¿Sirve el micrófono de la cámara web para reuniones?",
         "a": "Sirve en una oficina cerrada o en una mesa pequeña. En espacios abiertos capta ruido de alrededor, y ahí conviene un audífono con micrófono."},
        {"q": "¿Por qué Teams no reconoce mi cámara nueva?",
         "a": "Casi siempre la app sigue seleccionando la cámara de la laptop. Entra en la configuración de dispositivos y elige la cámara USB."},
    ],
    "fuentes": [
        "https://multitecnologiavyv.com/producto/web-cam-v100/",
        "https://multitecnologiavyv.com/producto/camara-web-1080p-mod-a5/",
        "https://multitecnologiavyv.com/producto/camara-web-720p-mod-q2/",
    ],
})

# ─── 20 · Router WiFi 6 ──────────────────────────────────────────────────────
SPECS.append({
    "n": 20,
    "slug": "router-wifi-6-para-negocio",
    "title": "Router WiFi 6 para negocio: cuándo vale la pena cambiar",
    "focus_kw": "router WiFi 6",
    "meta_desc": "Muchos celulares, pagos con datáfono y cámaras WiFi: cuándo un router WiFi 6 mejora la red de tu local y cuándo el problema está en otro lado.",
    "excerpt": "Qué cambia un router WiFi 6 en un local con muchos dispositivos, qué significa AX1800, qué equipos necesitan adaptador y cuándo no vale la pena cambiar.",
    "category": "Redes y seguridad",
    "tags": ["router WiFi 6", "LB-Link", "redes", "wifi para negocios", "802.11ax"],
    "featured": {"pexels_query": "wifi router on desk cafe",
                 "alt": "Router inalámbrico con antenas sobre un escritorio"},
    "inline_image": {"pexels_query": "restaurant customers using phones",
                     "alt": "Clientes de un restaurante usando sus celulares en las mesas",
                     "after_section": 2},
    "intro_html": (
        "<p>A las 13h00 el restaurante está lleno: 40 celulares de clientes, el datáfono, la tablet de pedidos y dos cámaras "
        "WiFi. El plan de internet es bueno, pero el pago con tarjeta tarda y alguien reclama que el WiFi «no carga». Cuando "
        "el local está vacío, todo vuela.</p>"
        "<p>Ese patrón, rápido con pocos y lento con muchos, es el caso típico en el que un <strong>router WiFi 6</strong> "
        "hace diferencia. En esta guía te explicamos qué cambia, qué significa la cifra de 1800 Mbps y cuándo cambiar de router "
        "no resuelve el problema.</p>"),
    "sections": [
        {"h2": "La respuesta corta: cambia cuando el problema son muchos dispositivos a la vez",
         "html": (
             "<p>WiFi 6 no hace más rápido tu plan de internet. Lo que mejora es cómo el router reparte la conexión entre muchos "
             "equipos al mismo tiempo. Según la Wi-Fi Alliance, la organización que certifica el estándar, WiFi 6 ofrece mayor "
             "capacidad y mejor rendimiento en ambientes con muchos dispositivos.</p>"
             "<p>Si tu red se pone lenta en hora pico y anda bien el resto del día, vale la pena cambiar. Si es lenta siempre, "
             "revisa primero el plan y la cobertura.</p>")},
        {"h2": "Qué trae WiFi 6 que un router viejo no tiene",
         "html": (
             "<p>La Wi-Fi Alliance resume las mejoras en cuatro tecnologías:</p>"
             "<ul><li><strong>OFDMA:</strong> divide cada canal para atender varios equipos en el mismo turno, en lugar de uno por uno.</li>"
             "<li><strong>MU-MIMO multiusuario:</strong> permite transferir más datos a la vez a distintos dispositivos.</li>"
             "<li><strong>Target Wake Time:</strong> organiza cuándo «despierta» cada equipo, lo que ahorra batería en celulares y sensores.</li>"
             "<li><strong>1024-QAM:</strong> mete más datos en la misma señal cuando el equipo está cerca del router.</li></ul>"
             "<p>En un local con muchos celulares, OFDMA es la que más se nota: el datáfono ya no espera a que termine el video "
             "que alguien mira en la mesa del fondo.</p>")},
        {"h2": "Qué significa 1800 Mbps en la caja",
         "html": (
             "<p>El " + a("/producto/router-lb-link-wifi6-1800-mbps/", "router LB-Link WiFi 6 de 1800 Mbps") + " pertenece a "
             "la clase AX1800. Esa cifra es la suma de las velocidades máximas teóricas de sus bandas, no lo que vas a medir en "
             "un celular. Un solo equipo recibe una fracción de eso, y nunca más de lo que entrega tu plan de internet.</p>"
             "<table><thead><tr><th>Situación del local</th><th>Router que encaja</th><th>Por qué</th></tr></thead><tbody>"
             "<tr><td>Oficina de 3 a 5 personas, pocos equipos</td><td>"
             + a("/producto/router-lb-link-wr450h-300mbps-wifi-4x/", "LB-Link WR450H 300 Mbps") + "</td><td>WiFi 4 alcanza para navegación y correo</td></tr>"
             "<tr><td>Restaurante, tienda o consultorio con WiFi para clientes</td><td>LB-Link WiFi 6 1800 Mbps</td><td>Reparte mejor la conexión entre muchos celulares</td></tr>"
             "<tr><td>Oficina con PCs de escritorio cerca del router</td><td>WiFi 6 + cable a las PCs fijas</td><td>El cable libera el WiFi para los portátiles</td></tr>"
             "<tr><td>Local grande o de dos pisos</td><td>WiFi 6 + puntos adicionales cableados</td><td>Un solo router no cubre todo</td></tr>"
             "</tbody></table>")},
        {"h2": "Los equipos también tienen que ser WiFi 6",
         "html": (
             "<p>Un router WiFi 6 sigue atendiendo a los equipos viejos, pero estos se conectan con su estándar anterior y no "
             "aprovechan las mejoras. Los celulares de gama media recientes ya traen WiFi 6; muchas PCs de escritorio y laptops "
             "antiguas no.</p>"
             "<p>Para esas máquinas hay dos salidas: el " + a("/producto/adaptador-wdn1800-ax1800-mbps-wifi6-usb3-0/", "adaptador USB WDN1800 AX1800 WiFi 6")
             + ", que se conecta en un puerto USB 3.0, o la " + a("/producto/tarjeta-pci-exp-ax210-wifi6-bt5-2-5400mbps-tres-bandas-802-11-ac-ax/", "tarjeta PCI Express AX210")
             + " para PCs de escritorio, que suma Bluetooth 5.2. Y para las PCs fijas, un " + a("/producto/switch-rj45-8-puertos-10-100-1000-1gbps/", "switch LB-Link de 8 puertos gigabit")
             + " con cable sigue siendo lo más estable.</p>")},
        {"h2": "Cómo hacer el cambio sin dejar al local sin internet",
         "html": (
             "<ol><li><strong>Mide antes.</strong> Haz una prueba de velocidad en hora pico y en hora tranquila, cerca y lejos del router.</li>"
             "<li><strong>Anota la configuración actual:</strong> nombre de la red, clave y cualquier IP fija de impresoras o cámaras.</li>"
             "<li><strong>Instala fuera de horario</strong>, con el mismo nombre de red y clave, para que los equipos se reconecten solos.</li>"
             "<li><strong>Separa la red de clientes</strong> de la red de caja, datáfono y cámaras, si el router lo permite.</li>"
             "<li><strong>Ubica el router en alto y al centro</strong>, lejos del microondas y de paredes gruesas.</li>"
             "<li><strong>Mide otra vez en hora pico</strong> y compara con la primera medición.</li></ol>")},
        {"h2": "2,4 GHz o 5 GHz: qué banda para cada equipo",
         "html": (
             "<p>En los routers de doble banda, cada banda tiene su papel. La de 2,4 GHz llega más lejos y atraviesa mejor las "
             "paredes, pero se satura más rápido porque la usan casi todos los equipos del vecindario. La de 5 GHz es más rápida "
             "y menos congestionada, con menor alcance.</p>"
             "<ul><li><strong>Celulares y laptops cerca del router:</strong> 5 GHz.</li>"
             "<li><strong>Equipos lejos o detrás de varias paredes:</strong> 2,4 GHz.</li>"
             "<li><strong>Cámaras WiFi, enchufes inteligentes y equipos sencillos:</strong> muchos trabajan solo en 2,4 GHz; revisa la ficha antes de separar redes.</li></ul>"
             "<p>Si el router permite redes con nombres distintos por banda, úsalas para ordenar: la de 5 GHz para el personal y la de 2,4 GHz para cámaras y equipos fijos.</p>")},
        {"h2": "La seguridad del WiFi del local",
         "html": (
             "<p>Un router nuevo es una buena ocasión para ordenar la seguridad. Cambia la clave de administración que viene de "
             "fábrica, usa el cifrado más alto que ofrezca el equipo y no compartas con los clientes la misma red donde están la "
             "caja y las cámaras. Si el router tiene red de invitados, actívala para el público.</p>"
             "<p>Cambia la clave de la red de clientes cada cierto tiempo y anótala en un lugar que solo vea el personal. Y "
             "actualiza el firmware cuando el fabricante publique una versión nueva.</p>")},
        {"h2": "Dónde más se pide este cambio",
         "html": (
             "<p>Es un cambio típico en cafeterías y restaurantes de Quito y Cuenca que ofrecen WiFi a sus clientes, en hostales de Baños "
             "con huéspedes que conectan dos o tres equipos cada uno, y en oficinas de Guayaquil que sumaron cámaras WiFi y "
             "celulares a una red pensada para cuatro computadoras.</p>"
             "<p>Si instalas redes, el catálogo de la marca está en " + a("/marca/lb-link/", "LB-Link") + " y el resto en "
             + a("/categoria-producto/networking-redes/", "networking y redes") + ".</p>")},
        {"h2": "Cuándo NO vale la pena cambiar a un router WiFi 6",
         "html": (
             "<ul><li><strong>El plan de internet es el límite.</strong> Si contrataste poco ancho de banda, ningún router lo multiplica.</li>"
             "<li><strong>El problema es la cobertura.</strong> Si la señal no llega al fondo del local, necesitas otro punto de acceso, no un router más rápido.</li>"
             "<li><strong>Pocos equipos y todos antiguos.</strong> Tres PCs con WiFi 4 no notan el cambio; un cable de red sí.</li></ul>")},
    ],
    "products": [11562, 11563, 7987, 7680, 7986],
    "cta_mid": {"title": "¿Tu red se pone lenta en hora pico?",
                "text": "Cuéntanos cuántos equipos se conectan y el tamaño del local, y te decimos si te conviene un router WiFi 6.",
                "wa_text": "Hola, vengo del artículo de router WiFi 6 y quiero saber si me conviene cambiar"},
    "cta_end": {"title": "Routers y adaptadores LB-Link por mayor",
                "text": "Crea tu cuenta comercial y ve precios de distribuidor en routers, adaptadores WiFi y switches.",
                "wa_text": "Hola, vengo del artículo de router WiFi 6 y quiero cotizar al por mayor"},
    "faq": [
        {"q": "¿Un router WiFi 6 aumenta la velocidad de mi internet?",
         "a": "No aumenta el plan que contrataste. Lo que mejora es el reparto de la conexión cuando hay muchos equipos conectados al mismo tiempo."},
        {"q": "¿Mis equipos viejos funcionan con un router WiFi 6?",
         "a": "Sí, se conectan con su estándar anterior. Para que una PC aproveche WiFi 6 necesita un adaptador USB o una tarjeta compatible."},
        {"q": "¿Qué significa AX1800 en un router?",
         "a": "Es la suma de las velocidades máximas teóricas de las bandas del router, alrededor de 1800 Mbps. Un solo dispositivo recibe bastante menos y nunca más que tu plan."},
        {"q": "¿Conviene WiFi 6 para cámaras de seguridad WiFi?",
         "a": "Ayuda a que la red no se sature cuando hay muchas cámaras y celulares juntos. Revisa la banda de cada cámara y, si puedes, ponlas en una red separada de la de clientes."},
    ],
    "fuentes": [
        "https://www.wi-fi.org/discover-wi-fi/wi-fi-certified-6",
        "https://multitecnologiavyv.com/producto/router-lb-link-wifi6-1800-mbps/",
        "https://multitecnologiavyv.com/producto/adaptador-wdn1800-ax1800-mbps-wifi6-usb3-0/",
        "https://multitecnologiavyv.com/producto/tarjeta-pci-exp-ax210-wifi6-bt5-2-5400mbps-tres-bandas-802-11-ac-ax/",
    ],
})



def fusionar(n, origen, destino, como_h3=True, nuevo_h2=None):
    """Mueve la sección `origen` dentro de `destino` (como H3) para dejar 5-7 H2."""
    spec = next(x for x in SPECS if x["n"] == n)
    src = next(x for x in spec["sections"] if x["h2"] == origen)
    dst = next(x for x in spec["sections"] if x["h2"] == destino)
    dst["html"] += (f"<h3>{origen}</h3>" if como_h3 else "") + src["html"]
    if nuevo_h2:
        dst["h2"] = nuevo_h2
    spec["sections"].remove(src)


fusionar(12, "Reconocimiento facial y la ley de datos", "Las cinco analíticas que más se piden y dónde sirven")
fusionar(16, "Errores frecuentes al comprar cámaras web para la empresa", "Cómo dejar lista una estación de videollamada")
fusionar(16, "Aulas, consultorios y atención en línea", "Comprar para toda la oficina", como_h3=False,
         nuevo_h2="Cómo equipar oficinas, aulas y consultorios")
fusionar(20, "La seguridad del WiFi del local", "Cómo hacer el cambio sin dejar al local sin internet")
fusionar(20, "Dónde más se pide este cambio", "La respuesta corta: cambia cuando el problema son muchos dispositivos a la vez", como_h3=False)

os.makedirs(os.path.join(AQUI, "specs"), exist_ok=True)
for s in SPECS:
    ruta = os.path.join(AQUI, "specs", f"{s['n']:02d}-{s['slug']}.json")
    json.dump(s, open(ruta, "w"), ensure_ascii=False, indent=2)
    print("escrito", ruta, len(s["title"]), len(s["meta_desc"]))
