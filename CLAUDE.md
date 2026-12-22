# CLAUDE.md — Repositorio informes-SEO

Contexto operativo para futuras sesiones de Claude trabajando en este repo. Última actualización: 2026-12-22.

---

## Qué es este repo

Repositorio que alberga **informes SEO web** entregables a clientes y los **assets que se deployan a `creativeweb.com.ec/informes/`** vía cPanel Git. Aquí no vive el código de los sitios de los clientes — vive el material que les mostramos.

**Auto-deploy:** existe (`.cpanel.yml`), pero **NO se dispara automáticamente con cada push**. Cada despliegue requiere ejecutarse manualmente en cPanel → Git Version Control → Manage → Pull or Deploy → "Update from Remote" + "Deploy HEAD Commit". Esperar al menos 1-2 min tras la operación.

**Hosting / paths:**
- Servidor: `pekesc5@…` (cPanel)
- `BASEPATH=/home/pekesc5/public_html/informes`
- Subdominios canonical: `creativeweb.com.ec` redirige (301) a `www.creativeweb.com.ec`

---

## Proyectos activos

### 1. Comercial Hidrobo (CH) — comercialhidrobo.com

Concesionario automotor del norte del Ecuador (Ibarra, Cayambe, Tulcán), más de 50 años en el mercado. Marcas: Renault, Nissan, Mazda, Toyota (postventa), DongFeng, Chery, Changan, Jeep, RAM, Fiat, Dodge.

**Estado SEO (informe Mes 1 Abr-May 2026):**
- 27.069 usuarios activos GA4 (ene-22 may)
- 8.952 clics orgánicos · 871.854 impresiones · CTR 1,03 % · 62.700 queries
- 731 páginas reciben tráfico orgánico
- GTM-WZDVLBX3 instalado con eventos `whatsapp_click` y `form_submit`
- 16 posts publicados el 4-may (rango 22-40 del plan)
- 35 posts en revisión (20 plan abril + 4 plan mayo + 11 cluster Híbridos/Eléctricos)
- **Aún no se han subido posts vía nuestra API** — se publican manualmente por el equipo CH

**Hallazgos clave del análisis (ene-22 may 2026):**
- **Cluster autos chinos = 26,9 % de TODOS los clics** (2.405 clics, 10.632 queries). Chery 436 · DongFeng 340 · Changan 96 · Omoda/Geely emergentes.
- **Cluster eléctricos/híbridos = 14,6 % de los clics** (1.305, 3.202 queries). Top: `autos electricos ecuador` 140, `carros electricos ecuador` 131.
- **Página #1 del sitio:** `/vehiculos-electricos-e-hibridos/autos-electricos-en-ecuador-2025/` con 2.285 clics, 79.458 impresiones, pos 5,3 — gran margen para subirla a top 3.

### 2. OKCars — okcars.ec

Submarca de seminuevos de Comercial Hidrobo. Sitio nuevo, sin trabajo SEO previo hasta abril.

**Estado SEO:**
- 721 usuarios activos (ene-22 may), 217 clics orgánicos, CTR 3,16 %
- 84 % del tráfico es brand (`ok cars`, `okcars`, `autos ok`) — 16 % non-brand
- 36 URLs con tráfico orgánico (la home concentra 40 %, fichas suman 60 clics, listado y financiamiento aparecen mínimo)
- Top no-brand: `deepal s05 precio ecuador` (10 clics, pos 6,9)
- **Medición (verificado 2026-08-24, corrige lo que decía antes este archivo):** hasta agosto OKCars **NO tenía GTM ni eventos de contacto**. Solo GA4 vía Site Kit (`GT-P3JC26Q9`, medición `G-F0H5W02BRF`) con los eventos automáticos. El único evento clave configurado era `purchase`, que nunca se disparó. El 24-ago se creó el contenedor **GTM-P7MNVQ65** (cuenta OKCars) y se instaló por Site Kit → Tag Manager.
- ⚠️ **El botón de WhatsApp existe solo en las fichas de vehículo.** Home, posts, páginas de marca y contacto no lo tienen: ~1.300 de 1.659 vistas caen en páginas sin salida. Medir no arregla eso.

**Estado al 2026-10-01 (verificado por API):** **115 posts** — 75 publicados + 40 programados
(octubre: IDs 1824-1844 en `okcars/octubre-2026-tanda2/`; noviembre: IDs 1858-1877 en
`okcars/noviembre-2026/`). El 1405 está en borrador (consolidado en el 1127) y el 1830 en la
papelera (duplicado). **Faltan 5**, para diciembre. Los datos de Search Console ya no tienen
huecos sin cubrir: la tanda de noviembre fue estratégica (modelos comunes, temporada,
trámites). Para diciembre conviene volver a mirar los datos con los 40 posts nuevos ya
indexados.
**2026-10-01:** metas de traspaso y seguro reescritas (`okcars/titulos-2026-10/`) y el post de
seguro 1405 consolidado en el 1127 con 301 (`okcars/consolidacion-seguro-2026-10/`). Medir
desde el 1-nov.
**OKCars se escribe en USTED** (decisión 2026-09-30); 27 posts publicados están en voseo y
casi todo el resto en tú. El `publish_batch.py` de la tanda nueva rechaza tú y vos.

**Estado al 2026-09-14:** 76 posts en el sitio. Faltan 44 para los 120 del contrato. Se reescribieron 5 títulos que estaban en
posición 3 a 9 con cero clics, y se instaló Redirection con 13 reglas para las fichas de
vehículos vendidos — antes el 87 % de las impresiones de fichas caía en 404 porque al vender
se pasan a borrador. Instructivo para el equipo del cliente en `okcars/redirects/`.

**Trabajo realizado por nosotros (abril-mayo 2026):**
- 20 posts publicados vía REST API (IDs 1110-1130, fechas escalonadas 1-abr a 28-may, uno cada 3 días). 17 con status `publish`, 3 con `future` (los del 22, 25 y 28 de mayo).
- 5 categorías creadas (IDs 42-46): Guías de compra, Modelos y comparativas, Financiamiento, Trámites, Seminuevos en Ibarra.
- ~80 tags nuevos.
- ~30k palabras de contenido total.

**Pendientes documentados:**
- URLs antiguas `/usados/` → 404 (necesitan redirect 301 a `/vehiculos-okcars/`)
- Mejorar copy del home (recibe 40 % del tráfico orgánico)
- Marcar `whatsapp_click` y `form_submit` como **conversiones clave** en GA4

### 3. Dimapar Ecuador — dimaparecuador.com

Distribuidor B2B de equipos industriales y herramientas para talleres automotrices, llanteras y vulcanizadoras. Marcas que distribuye: Hofmann, Besser, Hydraulan, Muth, Thyson, Tramontina, Toptul, Vermar, Milton.

**Stack del sitio actual:** WP 6.9.4 + WooCommerce 10.7.0 + Elementor Pro 3.27.1 sobre tema demo "Woo Auto Parts" (sin personalizar).

**Estado del proyecto (mayo 2026):**
- 🔴 42 problemas detectados en auditoría técnica (10 críticos, 19 importantes, 13 menores)
- ✅ Reestructura WooCommerce aplicada: 51 categorías en 8 padres según organigrama del cliente
- ✅ 159 productos reclasificados automáticamente
- ✅ 4 atributos globales creados: Marca, Voltaje, Capacidad, Aplicación
- 🔄 Rediseño en proceso: nueva home aprobada (dark + cyan, hero "Hoja técnica" con foto del taller, fuente Outfit)
- 🔄 Página `inicio-2026` en WP creada (id=6203) con `_elementor_data` inyectado vía REST (gracias al mu-plugin `dimapar-rest-meta.php`)
- ⏳ Pendiente: subir `dimapar-tokens.css` + `image-slot.js` a `/wp-content/uploads/dimapar/` para que el render se complete

**REST API Dimapar:**
- Base: `https://www.dimaparecuador.com/wp-json`
- Usuario admin: `noritake` (Xavier Rojas), Application Password en `.env` (`DIMAPAR_WP_APP_PASS`)
- **Mu-plugin subido a `/wp-content/mu-plugins/dimapar-rest-meta.php`** que registra `_elementor_data`, `_elementor_page_settings`, etc. como REST-writable. Sin él, WP REST descarta silenciosamente los metas privados (con prefijo `_`).

**Entregables públicos:**
- Informe técnico abril 2026 (login `Dimapar-2026`): `creativeweb.com.ec/informes/dimapar/abril-2026/`
- Diagnóstico técnico de 42 problemas: `creativeweb.com.ec/informes/dimapar/diagnostico-tecnico/` (login `Dimapar-2026`)
- Preview rediseño home: `creativeweb.com.ec/informes/dimapar/redesign/` (sin login)
- Playbook Elementor: `creativeweb.com.ec/informes/dimapar/redesign/elementor-playbook.html`

### 4. Municipio de Cotacachi — Intag Trail + plataforma multi-evento

**Contexto comercial:** propuesta de venta a entidad pública (Municipio de Cotacachi) para construir una plataforma SaaS multi-evento que sirva como sistema de inscripciones digitales del cantón. Primer caso: Intag Trail (9-11 oct 2026), una carrera con 5 distancias (7K, 20K, 26K, 40K, 87K) y precios $20-$80. Segundo evento confirmado: Travesía Cuicocha.

**Contacto comercial cliente:** Santiago Echeverría (organizador Intag Trail / Energy Trail Team).

**Modelo de negocio definido en proforma:**
- Año 1: **USD $4.000 + IVA** (setup + 12 meses operación + capacitación)
- Año 2+: **USD $1.800 + IVA / año** (renovación)
- Hasta 5 eventos al año por organización
- Pasarela: **PayPhone únicamente** (comisión 6% solo al retiro de fondos)
- Dominio .com a nombre del municipio incluido año 1 ($21.99 + IVA)
- Multi-tenant: cada evento con su propio branding (logo, paleta)

**Stack técnico definido para la nueva app:**
- Next.js (App Router) + TypeScript + Tailwind + shadcn/ui
- Supabase (Postgres + Auth + Storage + RLS)
- Deploy en Vercel
- PayPhone Ecuador como única pasarela
- Resend para email transaccional
- Leaflet + Recharts para visor GPX con perfil de elevación

**IMPORTANTE — app nueva, no reusar Otavalo Explorer:**
- Existe `/Users/creativeweb/DESARROLLO/CLAUDIO/App-registros-online` con un proyecto previo "Otavalo Explorer" (multi-tenant similar). **NO usar como base ni mencionar**. Nunca salió a producción.
- La app de Intag Trail / Cotacachi es proyecto nuevo desde cero, en repo aparte.
- El desarrollo lo maneja otro Claude en otra sesión. El contexto para él vive en `/Users/creativeweb/Downloads/intag-trail-app-context.md`.

**Restricciones de branding:**
- ⚠️ Intag Trail **NO es UTMB Index Race** (confirmado por cliente 28-may). Solo proyecta homologación UTMB para la 2ª edición. **No usar "UTMB" como argumento de venta presente**, solo como proyección futura.
- Línea gráfica oficial Intag Trail: negro `#0E1410` + amarillo dorado `#D4A332` + crema `#F5F0E5`. Fuente display: sans condensada bold (`Anton` o equivalente).

**Entregables comerciales:**
- Proforma protegida (clave `Cotacachi-2026`): `creativeweb.com.ec/informes/cotacachi/proforma/`
- Deck de presentación HTML público: `creativeweb.com.ec/informes/cotacachi/presentacion/`
- Guía de reunión (uso interno): `/Users/creativeweb/Downloads/guia-reunion-cotacachi.html`
- Brief al otro Claude: `/Users/creativeweb/Downloads/intag-trail-app-context.md`

### 5. Mattco — sistema de control de combustible (proforma julio 2026)

Sistema web para control de combustible + peajes + viajes La Favorita. 3 módulos: M1 Combustible con lectura de tickets por IA ($700), M2 Peajes prepago ($150), M3 Viajes cabezal-Favorita ($350). Dos razones sociales (RUCs del ticket). Control antirrobo por saldo del tanquero (110 gal, no siempre a full).

**Números finales de la proforma:**
- Desarrollo: **$1.200 + IVA** (60% anticipo $720 / 40% entrega $480). Entrega 2-3 semanas.
- Mensual desde mes 2: **$35 + IVA** (servidor $12 / IA $8 / dominio $2 / soporte $13). Opción anual: **$350/año** (2 meses gratis).
- Compatible con celular, tablet y computadora (NO decir "app instalable"). NO mencionar funcionalidad offline ni manuales en video.
- Incluye sección de experiencia: Quipuy (facturación SRI), SRIFlow (descarga comprobantes SRI, usuaria Leticia Merlo), Motrix (FisioVida), Dentilab (Odontología Life), +60 sitios web.
- OCR de tickets: Claude API claude-opus-5 con structured outputs, ~$0,019/ticket.
- Pendiente: nombre de contacto + lista de peajes. Logo en `mattco/proforma-julio-2026/assets/logo-mattco.png`.

### 6. Chavarrea-Merlo — página web para nueva empresa contable (proforma agosto 2026)

Magui Chavarrea y **Leticia Merlo** (ya es usuaria de SRIFlow — usar como rompehielos en reunión): dos contadoras que se unen para ofrecer declaraciones en línea a todo el Ecuador. **La empresa aún no tiene nombre** — ellas lo eligen (no ofrecer ayuda de naming); el nombre es el primer insumo del cronograma.

**Números finales de la proforma:**
- Desarrollo web: **$680 tachado → $500 + IVA** ("precio especial de lanzamiento"). Pago 60/40: $300 al empezar / $200 a la entrega.
- Incluido 1 año: dominio, hosting, responsive, correos corporativos (ejemplos `magui@suempresa.com` / `lety@suempresa.com`), formularios + WhatsApp, SEO inicial, soporte.
- Regalo: logotipo + manual de marca ($200 tachado → $0).
- Renovación año 2: dominio $21,99 + hosting $120,00 = **$141,99/año** ("menos de $12 al mes").
- Opcional: plan SEO 6 meses — **$600 + IVA un solo pago** o **$150/mes + IVA** (+20 artículos/mes, +120 al final). ⚠️ Mismo precio que Dikapsa pero allá son 4 artículos/mes.
- Entrega: 3-4 semanas desde que entreguen nombre, fotos y lista de servicios.
- **Lenguaje 100 % no técnico** (dominio = "dirección de su oficina en internet", hosting = "el local que la mantiene abierta 24h"). Paleta azul marino `#0a1828`/`#16324f` + dorado `#d4af37`/`#e9c95c`.

---

### 7. Creative Web — nuestro propio sitio (septiembre 2026)

**El proyecto más importante en curso y el que más aprendizaje dejó.** Diagnóstico completo
en los artefactos «Casa de herrero» y «Del tráfico a la venta».

**La línea base, registrada el 2026-09-08 para poder medir la mejora:**
1.239.269 impresiones · 1.384 clics · CTR 0,11 % · posición media 6,5 en 12 meses.

**El diagnóstico, en cuatro hechos:**
- **El 84 % de las impresiones venía de UNA URL**: el post «qué significa .com», que atrae
  gente escribiendo mal una dirección. 912.093 impresiones y 251 clics en el año.
- **261 de 353 URLs tuvieron impresiones y CERO clics** en 12 meses.
- **Nuestro blog enterraba nuestras páginas de servicio**: 33 URLs competían por «correo
  corporativo» con la página que vende en posición 52; 36 por «dominio» con 5 clics en todo
  el año. Esa canibalización es la explicación mecánica de por qué el contenido SEO no vendió.
- **Dejar de publicar costó tres cuartas partes del tráfico.** El contenido de septiembre 2025
  siguió madurando seis meses (posición 45 → 14, clics 58 → 128) y al parar cayó a 32 clics y
  posición 31 en cuatro meses. **El ritmo vale más que el volumen.**

**Lo ejecutado (fases 0, 1 y 2):**
- Tienda WHMCS (`ventas.creativeweb.com.ec`): `robots.txt` + hook `seo_tienda.php` que da
  título, descripción y canonical a cada página del catálogo. Antes todas se llamaban
  «Carrito» y Google indexaba los `/login?language=alemán|holandés|farsi`; la tienda había
  caído de posición 11,8 a 76,6.
- 4 páginas de servicio enriquecidas **antes** de redirigir hacia ellas (correos 535→1.122
  palabras, hosting 435→793, dominios 333→629, páginas web 264→638).
- 7 páginas comerciales nuevas · **58 redirecciones activas** con Redirection.
- Menú reorganizado en Servicios (6) y Productos (5).

**Pendiente:** 32 URLs sin tema dominante para revisar una a una, y la medición a fin de
octubre contra la línea base.

**Nicho UAFE (2-oct-2026):** los sujetos obligados a reportar a la UAFE necesitan un correo
institucional exclusivo para el oficial de cumplimiento (requisito oficial), y desde
septiembre de 2025 el SRI les da 30 días hábiles o les suspende el RUC. Landing publicada en
`/servicios/correo-institucional-uafe/` con el **Paquete UAFE de $81,98 + IVA al año**
(dominio .com + Plan Inicial: 10 correos y 4.000 MB compartidos). 6 posts publicados el 2-oct.
⚠️ **Formato de correos que acepta la UAFE** (rechazo real del 28-09-2026): personalizados, con
nombre y apellido (`juan.perez@empresa.com`); **rechaza departamentales (cumplimiento@,
gerencia@), alias y dominio de terceros** (p. ej. el del estudio del contador). Si cambia el
oficial, cuenta nueva con su nombre. Todo en `creativeweb/uafe-2026-10/DATOS-VERIFICADOS.md`.

### 8. Quipuy — pendiente de tratamiento SEO

**El premio más grande del grupo y está sin tocar.** quipuy.com tiene **1.138 clics y
174.445 impresiones en 90 días** (posición 7,8): más en tres meses que creativeweb.com.ec en
doce. Y tiene exactamente la misma enfermedad: todo su tráfico es blog, **ninguna página de
producto entre sus 20 más vistas**, y sus dos artículos mayores son consultas al portal del
SRI con 0,06 % y 0,12 % de CTR — el mismo caso del «.com».

Es **Next.js, no WordPress**, así que los cambios van por código. En Search Console como
`sc-domain:quipuy.com`. El repositorio local no se encontró en la búsqueda inicial.

### 9. Proformas de septiembre 2026

| Cliente | Qué | Valor | Nº |
|---|---|---|---|
| **Stelmap S.A.S.** (Dalila Andrango) | Hosting Pymes + dominio | $117,98 + IVA | 1-2-1327 |
| **CompuZero** (Fabián Ortega) | Tienda catálogo de laptops y PC | $1.200 + IVA | 1-2-1328 |
| **Sueños Bilingües** (Saravino) | Quipuy + módulo de matrícula y agenda | $260 + IVA | 1-2-1329 |
| **Multitecnología VYV** | Blog + plan SEO 6 meses | $140 + $600 | 1-2-1330 |

Detalles y hallazgos de cada una en sus carpetas.


### 10. DentiLab — denti-lab.com (SaaS dental B2B)

Software para clínicas dentales (pacientes, historias, citas, cobros). **Repo propio**
`github.com/santysos/dentilab`, local en `/Users/creativeweb/DESARROLLO/CLAUDIO/DENTILAB`.
Stack: **Next.js 16 + React 19 + Supabase + Vercel**, gtag.js directo. Escribir en **usted**
(ver memory `project_dentilab_seo`). Lo mantiene otro Claude/sesión — trabajar en rama y no
pisar `main`.

**Analítica:** GA4 propiedad **550937814**, measurement **G-2KR6LYXZVP** (stream «Dentilab»,
denti-lab.com). Search Console: `sc-domain:denti-lab.com`.

**SEO (sep 2026):** sitio nuevo (arrancó ago-2026), en crecimiento (~82 usuarios/30d). Rankea
consultas de dentistas (CIE-10 odontología, formulario 033, abrir consultorio) — público B2B
correcto. **Captación por IA comprobada:** `chatgpt.com` envía leads reales (8 sesiones/8
usuarios/90d) — el primer cliente del grupo con leads de ChatGPT medibles.

**Medición de leads — DESPLEGADA en producción 2026-09-30** (rama `seo/medicion-leads`
mergeada a `main`, commit `075950d`). Embudo: `sign_up_completed` (registro por correo y por
Google, con parámetro `lead_source` del campo «¿Cómo nos conoció?») → `first_record_created`
(primer paciente de la clínica = activación, modelo Quipuy) → pago. Piezas:
- `src/lib/ga-mp.ts`: envío server-side por Measurement Protocol, **inerte sin `GA4_API_SECRET`**
  (no envía, solo loguea → desplegar es seguro). Reutilizable en cualquier proyecto.
- `sign_up_completed` en `signup/actions.ts` y `completar-registro/actions.ts` (Google).
- `first_record_created` en `pacientes/actions.ts` (cuando la org llega a 1 paciente).
- GA4: dimensión `lead_source` + eventos clave `sign_up_completed` y `first_record_created`
  creados por API. `GA4_API_SECRET` en el entorno de Vercel (valor NO va a git).
- Pendiente opcional: conectar `qualify_lead`/`close_convert_lead` desde el CRM.

Spec/registro: `dentilab/medicion-leads-2026-09.md`.

**⚠️ Gotcha GA4 Measurement Protocol:** para crear un `api_secret` por API primero hay que
aceptar el **«Reconocimiento de recolección de datos de usuario»** en la interfaz de GA4
(Admin → Flujos de datos → stream → Secretos de MP → Revisar términos). No se puede por API.
Y `subscription_paid`/`sign_up_completed` que dependen de un redirect a una página sin GA
(server action → `/app`) deben enviarse **server-side por MP**, no client-side. Mismo patrón
aplicado en SRIFlow.

### 11. Markedi — markedi.ec (rotulación 3D, CNC, alucobond · Otavalo, vende a todo Ecuador)

WP + Elementor Pro + LiteSpeed. Credencial `.env` `MARKEDI_WP_*`. GA4 `properties/428649383`
(`G-88TSD23EQB`, gtag en Código personalizado de Elementor 441 — sin GTM). Search Console
`sc-domain:markedi.ec` (creada por el usuario 2026-10-05, sin historial).
- **Medición (oct-2026):** listener en el snippet 441: whatsapp_click, form_submit, phone_click,
  email_click, cta_click; dimensiones `pagina`, `form_name`, `cta_texto`.
- **32 posts publicados 2026-10-05** (`markedi/posts-2026-10/`, sin precios). Faltan 8 de precios
  hasta que el cliente dé tarifas (PLAN.md n 33-40).
- Pendiente del usuario: abrir Header_1 (id 21) en Elementor y «Actualizar» (sigue mostrando
  ventas@markedi.com aunque la base ya dice .ec). Testimonios del home son de relleno.

### 12. La Casa del Bandolín — lacasadelbandolin.com (Woo de instrumentos andinos, Otavalo)

Credencial `.env` `BANDOLIN_WP_*` (admin). GA4 `properties/366860071` (`G-S8L98L3HEL`, plugin
woocommerce-google-analytics-integration). WhatsApp 098 078 8561 (`593980788561`).
- **Hallazgo clave:** 12 meses → 31 pedidos sin pagar por $20.062 y solo 6 pagados ($1.554).
  Transferencia desde el exterior: 0 cobrados de 18. **GA4 infla `purchase`** (se dispara al llegar
  a «gracias» aunque no paguen): medir ventas en WooCommerce, no en GA4.
- **Hecho 2026-10-06:** WhatsApp flotante + medición (snippet Elementor 3602), números clicables,
  bloques de venta con 3 productos reales en los 102 posts (`cw-cta-ventas-v1`), 14 títulos Yoast,
  51 fichas reescritas, plantilla de producto 371 ahora muestra la descripción, transferencia oculta
  fuera de Ecuador (Code Snippets id 5), requinto vs guitarra unificado (301).
- **Decisiones del usuario:** no tocar envíos ($120 SA / $180 NA-EU), no hacer seguimiento de
  pedidos sin pagar. Pendientes: afinador de charango online, velocidad (sin caché).

### 13. Mentis Psicología Ecuador (Quito + Ibarra) — cliente nuevo de octubre

Proformas 1-2-1333 (sistema DentiLab adaptado: $1.200 + $59/sede/mes) y 1-2-1334 (web).
**Aprobado solo el sitio web: $500 + IVA**, 60/40 ($345 / $230). El cliente **ya tiene hosting y
dominio**: no se incluyen ni se renuevan con Creative Web. Contrato en
`mentis/contrato-web-octubre-2026/` (`generar.py`, formato Creative Web con Outfit) con Ana Cristina
Muñoz Cervantes, C.I. 1003084082, Ibarra, +593 99 108 9666. Escribir en **usted**.

### Actualizaciones de octubre en proyectos existentes

- **Dimapar:** GA4 único `properties/549438826`; gtag duplicado del snippet 488 reemplazado por un
  listener (whatsapp_click, form_contacto, phone_click, ficha_tecnica_click, cta_click). Las
  máquinas **no llevan precio** desde el 28-sep (decisión del cliente). WhatsApp correcto
  **593997966191**. 10 posts publicados, página /blog/ (Elementor, id 700), Redirection instalado,
  robots.txt bloquea `?wprfilters` y `filter_*` (eran los 5xx). Bot de Singapur: no se bloquea.
- **Creative Web:** el GTM-5H98NZ63 recién se instaló el **2026-10-08** (snippet 2599): antes no
  había ningún lead medido. Contar leads desde esa fecha y solo `whatsapp_click`.
- **Quipuy:** `first_invoice_authorized` cuenta ~500/mes, se dispara con cada factura y no con la
  primera: revisar en el código antes de usarlo como métrica de activación.

### 14. Multitecnología VYV — multitecnologiavyv.com (mayorista de tecnología, B2B)

Plan SEO de 20 artículos/mes (proforma 1-2-1330). Escribir en **tú**. WhatsApp 593984072123.
Credencial `.env` `MVYV_WP_*` (usuario admin@creativeweb.com.ec). GA4 551482124.
Publicador: `multitecnologia-vyv/blog-2026-11/publish_batch.py` (specs JSON → HTML con tarjetas
de productos reales, CTA medidos, FAQ con schema; `--validate`, `--dry-run`, `--solo n`).
El sitio **descarta categorías, imagen destacada y metas al crear**: el script las guarda en una
segunda actualización. Usar esa copia como base del mes 3.

- **Mes 1 (oct-2026):** 20 posts en `blog-2026-10/`. Resultado a 16-nov: 6.969 impr., 74 clics,
  solo 2 whatsapp_click desde posts. Títulos a revisar: pasta térmica, teclado laptop.
- **Mes 2:** 20 posts **programados el 2026-11-30**, ids 14132-14208, uno diario del **1 al
  20-dic a las 08:00** (`blog-2026-11/publicados.json`). 12 temas del cliente + 8 de Search
  Console. Catálogo: solo vende Deltatech, Tiandy, Aplus y 1Hora; las comparativas con otras
  marcas usan datos oficiales y las tarjetas de producto son solo de lo que vende VYV.
- La Application Password anterior estaba revocada (401). Si vuelve a fallar, pedir una nueva
  y que el usuario la guarde en `.env` desde su Terminal, no por el chat.

### 15. Global Trading Asia — globaltrading.asia + gertexequipment.com (Galo Salamea)

Importación desde China (oficinas Shanghái y Cuenca). Escribir en **usted** y **sin jerga técnica**
(nada de SEO, clics, posición: «aparecer en Google», «personas que llegaron»).

- **Contrato (aprobado 2026-12-22): opción 3, $1.790 + IVA por 12 meses**, un solo pago. Incluye:
  preparar globaltrading.asia para maquinaria pesada, dejar Gertex (Wix) en español e inglés, 20
  artículos/mes en Global y 20/mes en Gertex (10 ES + 10 EN), informe mensual.
- Foco: maquinaria pesada de construcción, minería y agrícola para Latinoamérica + México
  (México ≈ la mitad de la demanda según Bing).
- **Arranca el jueves 2026-12-24 con el brief de la empresa.** Antes de escribir faltan: marcas que
  vende, nuevas/usadas, países y tiempos de envío, garantía, precios publicables, WhatsApp para
  otros países. No inventar nada de eso.
- **Bitácora obligatoria:** todo lo que se haga, por pequeño que sea, va con fecha en
  `global-trading/BITACORA.md`. De ahí sale el informe mensual a Galo.
- Plan del mes 1 (20 temas): `global-trading/blog-2027-01/PLAN.md`. Propuesta/proforma 1-2-1343:
  `creativeweb.com.ec/informes/global-trading/diciembre-2026/` (clave `GT-Salamea-2026`).
- Datos: GA4 `properties/527148982`, GSC `https://www.globaltrading.asia/`. 42 posts publicados
  (40 nuestros, gratis), el último el 23-mar-2026. Gertex: Wix, sin acceso a su Search Console;
  el usuario entra a Wix desde Firefox.
- ⚠️ `~/DESARROLLO/CLAUDIO/pexels-featured-images.sh` tiene en texto plano una Application
  Password de globaltrading.asia: rotarla y pasarla a `.env` antes de publicar.

### Actualizaciones de diciembre

- **Multitecnología VYV (2026-12-21):** 40 posts publicados + 20 programados del 4 al 29-ene-2027
  (días hábiles, 08:00) = los 60 del contrato. El cron de WP pierde programados (el del 20-dic se
  publicó a mano): revisar en enero. En 4 semanas al 18-dic: clics 1.087→1.348, whatsapp_click
  55→74, pero solo ~3 WhatsApp/mes entran por un artículo; 92-94 % de los clics es marca.

## Stack técnico

### Sitios WordPress de los clientes

| Sitio | Builder | CPT | Plugins relevantes |
|---|---|---|---|
| `okcars.ec` | Elementor + JetEngine | `vehiculos-okcars` (rest_base igual) | Yoast SEO v27.6, JetEngine, Elementor |
| `comercialhidrobo.com` | (no inspeccionado a detalle) | (no relevante para nuestro trabajo) | Yoast SEO, GTM |

**Taxonomías OKCars:**
- `marca` (Ford 2, Hyundai 2, Kia 2, Mazda 1, Toyota 1, GAC 1, Changan/Chery/Audi/etc 0)
- `color-vehiculos`

**Inventario OKCars (snapshot al 21-may-2026):** 9 vehículos.
- AION UT EV, Hyundai Tucson (×2), Mazda CX-5, Kia Seltos, Toyota Prius, Ford Escape, Kia Sorento, Ford Territory.
- URL ficha: `https://okcars.ec/vehiculos-okcars/{slug}/`
- URL listado público: `https://okcars.ec/vehiculos-okcars/`

### REST API WordPress de OKCars

- Base: `https://okcars.ec/wp-json/wp/v2`
- Usuario: `chidrobo` (ID 1)
- Application Password en `/Users/creativeweb/DESARROLLO/CLAUDIO/informes-SEO/.env` (gitignored). Variable: `OKCARS_WP_APP_PASS`.
- Permisos validados: `POST /posts`, `POST /categories`, `POST /tags`, `DELETE /posts/{id}?force=true`.
- **WAF agresivo:** envía connection-reset si se hacen muchos requests seguidos. **Usar mínimo 8 s entre cualquier llamada y 25 s entre publicaciones de posts**. Si se bloquea, esperar 90 s y reintentar con `User-Agent` de navegador. Ver `okcars/abril-2026/publish_batch.py` para el patrón seguro.

### REST API WordPress de Comercial Hidrobo

- Base: `https://comercialhidrobo.com/wp-json/wp/v2`
- **Sin credenciales aún.** Usuario tiene que generar Application Password cuando llegue el momento de publicar nuestros posts CH.

---

## Estructura de carpetas relevantes

```
informes-SEO/
├── .cpanel.yml                       # Deploy config — agregar entrada por cada nuevo deliverable
├── .env                              # Credenciales API (gitignored)
├── .gitignore                        # Incluye .env y data crudos de GA/GSC
├── CLAUDE.md                         # Este archivo
├── comercial-hidrobo/
│   ├── marzo-2026/                   # Informe principal CH/OKCars (login CH-Hidrobo-2026)
│   ├── nueva-home/                   # Preview rediseño home (sin login)
│   └── registro-mensual/
├── okcars/
│   └── abril-2026/                   # publish_batch.py + specs JSON de 20 posts
├── dimapar/
│   ├── abril-2026/                   # Informe Fase 1 (login Dimapar-2026)
│   ├── diagnostico-tecnico/          # Diagnóstico 42 problemas (login Dimapar-2026)
│   └── redesign/                     # Preview rediseño + playbook + assets
│       ├── preview.html              # Mockup home aprobado (dark + cyan + Outfit)
│       ├── elementor-playbook.html
│       ├── dimapar-tokens.css        # CSS variables (pendiente subir a wp-uploads)
│       ├── image-slot.js
│       ├── build_elementor.py        # Inyecta _elementor_data vía REST
│       ├── wp-plugin/dimapar-rest-meta.php  # mu-plugin (ya subido a sitio)
│       └── audit/                    # Scripts inventario WC + análisis técnico
├── cotacachi/
│   ├── proforma/                     # Proforma SaaS Intag Trail (login Cotacachi-2026)
│   └── presentacion/                 # Deck HTML público para reunión
├── mattco/
│   └── proforma-julio-2026/          # Proforma sistema combustible (login Mattco-2026)
└── chavarrea-merlo/
    └── proforma-agosto-2026/         # Proforma web contadoras (login Contadoras-2026)
```

### Entregables en vivo (resumen por cliente)

| Cliente | Tipo | URL | Clave |
|---|---|---|---|
| Comercial Hidrobo | Informe SEO mensual | `creativeweb.com.ec/informes/comercial-hidrobo/marzo-2026/` | `CH-Hidrobo-2026` |
| Comercial Hidrobo | Preview nueva home | `creativeweb.com.ec/informes/comercial-hidrobo/nueva-home/` | sin login |
| Dimapar | Informe Fase 1 | `creativeweb.com.ec/informes/dimapar/abril-2026/` | `Dimapar-2026` |
| Dimapar | Diagnóstico técnico (42 problemas) | `creativeweb.com.ec/informes/dimapar/diagnostico-tecnico/` | `Dimapar-2026` |
| Dimapar | Preview rediseño home | `creativeweb.com.ec/informes/dimapar/redesign/` | sin login |
| Cotacachi | Proforma SaaS Intag Trail | `creativeweb.com.ec/informes/cotacachi/proforma/` | `Cotacachi-2026` |
| Cotacachi | Deck de presentación | `creativeweb.com.ec/informes/cotacachi/presentacion/` | sin login |
| Mattco | Proforma sistema combustible | `creativeweb.com.ec/informes/mattco/proforma-julio-2026/` | `Mattco-2026` |
| Chavarrea-Merlo | Proforma página web | `creativeweb.com.ec/informes/chavarrea-merlo/proforma-agosto-2026/` | `Contadoras-2026` |

**Patrón de proforma/informe protegido con login (PHP):**
- `login.php` con form POST a sí mismo, valida clave hardcoded, setea `$_SESSION['auth_xxx'] = true`, redirige a `index.php`
- `index.php` con `session_start()` y guard al inicio: si no auth, `header('Location: login.php'); exit;`
- `logout.php` simple: destroy session + redirect a login
- `.htaccess` con `DirectoryIndex login.php index.php` + header `X-Robots-Tag: noindex,nofollow,noarchive,nosnippet`
- Estilo: Tailwind CDN + Outfit/Inter/JetBrains Mono + paleta dark + glass cards. Coherencia visual con el rediseño del cliente respectivo (ej: cyan para Dimapar, emerald + gold para Cotacachi).

---

## Workflows establecidos

### Publicar un batch de posts en WordPress (caso OKCars, mayo 2026)

1. Generar specs JSON en `okcars/{mes-año}/posts/spec-XX-slug.json` con el schema esperado por `publish_batch.py`:
   - `title, slug, status, date, category_id, tags, excerpt, lead[], sections[].h2/.blocks[], conclusion, faq[]`
2. Verificar que las categorías existan (IDs 42-46 OKCars). Si necesitas más, crear primero con `POST /categories`.
3. Correr `python3 -u publish_batch.py 2>&1 | tee /tmp/publish.log` (importante el `-u` para output unbuffered).
4. El script: (a) verifica duplicados por slug, (b) crea tags faltantes, (c) sube cada post con `urllib`. **No usa curl** porque curl puede reintentar automáticamente y crear duplicados.
5. Verificar en `wp-admin` y revisar que las fechas escalonadas funcionen correctamente.
6. Commit + push los specs y el log al repo.

### Agregar una nueva sección/tab al informe en producción

1. Editar/crear los archivos relevantes en `comercial-hidrobo/marzo-2026/` (u otra carpeta).
2. **Si añades archivos nuevos:** modificar `.cpanel.yml` para que los copie. Patrón: una línea `cp -f` por archivo o `cp -rf` por directorio.
3. Validar PHP local: `php -l archivo.php`.
4. Commit + push.
5. Ir a cPanel → Git Version Control → Manage → Pull or Deploy → "Update from Remote" + "Deploy HEAD Commit".
6. Verificar URL en vivo (post-login con cookie jar) que aparezca el cambio.

### Generar el informe mensual de avance

Datos necesarios del cliente:
- GA4: Adquisición visión general, Páginas top, Eventos, Demografía (CSVs).
- Search Console: Consultas y Páginas (CSVs).
- Periodo: el año en curso completo, no solo el mes (para gráficos de evolución).

Archivos esperados en `comercial-hidrobo/marzo-2026/data/`:
- `ch_ga4_panoramico.csv`, `ch_paginas_organicas.csv`, `ch_queries.csv`
- `okcars_ga4_panoramico.csv`, `okcars_paginas_organicas.csv`, `okcars_queries.csv`

Notas:
- Los exports de GA4 + Search Console que vienen del informe combinado (GA4 → Adquisición → Tráfico de búsqueda orgánica de Google) son los más útiles porque incluyen clics, impresiones, CTR, posición y métricas GA4 cruzadas (usuarios, sesiones con interacción, eventos, ingresos).
- Saltar líneas de comentario al principio del CSV (`#`).

---

## Plan editorial — próximos meses (visión SEO)

Documentado en el tab "Avance Mes 1" del informe. Resumen:

| Mes | Comercial Hidrobo | OKCars |
|---|---|---|
| **Junio (Mes 2)** | 11 cluster Híbridos/Eléctricos + 5 comparativas chinos vs japoneses + 4 pillar marcas chinas | 20 posts seminuevos derivados del comportamiento abr-may |
| **Julio (Mes 3)** | 6 marcas emergentes (Omoda, BYD) + 8 Renault/Nissan derivados + 6 long-tail confiabilidad | 20 posts según queries detectadas |
| **Agosto (Mes 4)** | Pillar refresh "Eléctricos 2026" + 10 landings locales + 10 posts demanda-data | 20 posts |
| **Septiembre (Mes 5)** | Comparativas premium + financiamiento + refresh posts top | 20 posts |
| **Octubre (Mes 6)** | Posts estacionales fin de año + casos de éxito + plan 2027 | 20 posts |

**Ejes estratégicos identificados:**
- Eje 1: Eléctricos/Híbridos (acelerar el cluster)
- Eje 2: Autos chinos (pillar por marca + comparativas intra-china)
- Eje 3: Modelos con tracción (Duster, Kicks, Deepal S05)
- Eje 4: Conversión y optimización técnica (CTAs, internal linking, schema)
- Eje 5: Calendario sugerido junio-octubre

---

## Preferencias del usuario relevantes

- **Idioma:** español neutro ecuatoriano. Usar **tú** (no vos, no usted). Imperativos directos: "toca", "abre", "envía", "mira".
- **Comunicación:** terso y directo. Sin trailing summaries cuando no agregan valor.
- **Git workflow:** siempre push a `origin/main` al finalizar una tarea (auto-deploy del repo aunque haya que disparar manualmente en cPanel).
- **Lenguaje en páginas públicas:** sin jerga técnica. Nada de SPF, DKIM, IMAP, puertos ni
  propagación de DNS. El término técnico se convierte en promesa: «configuramos SPF y DKIM» se
  escribe «dejamos todo listo para que tus correos lleguen y no caigan en spam». El
  diferenciador frente a los proveedores grandes es **la atención personalizada y el soporte
  inmediato por WhatsApp**, no las especificaciones.
- **Confidencialidad:** datos crudos de GA4 / Search Console del cliente NO van al repo (están en `.gitignore`). Application Passwords NO van al repo (están en `.env`).

---

## Notas técnicas para próximas sesiones

1. **OKCars WAF:** si vas a hacer muchos requests, usa el patrón del `publish_batch.py` (delays de 8s/25s, User-Agent navegador, no curl).
2. **cPanel deploy NO automático:** después de cualquier push relevante, recordar al usuario que ejecute "Update from Remote" + "Deploy HEAD Commit". Verificar tras 1-2 min con curl al sitio en vivo.
3. **Search Console + GA4 integration:** GA4 ofrece exports que ya cruzan datos de Search Console (con métricas combinadas). Es la fuente más rica para informes — pedirlos en lugar de pedir GSC por separado.
4. **CSVs con cabecera de comentarios:** los exports de GA4 traen 8-10 líneas comenzadas en `#` antes del header real. Hay que saltarlas al parsear.
5. **Yoast meta vía REST:** Yoast acepta `meta._yoast_wpseo_title`, `meta._yoast_wpseo_metadesc`, `meta._yoast_wpseo_focuskw` en el payload de creación de post — pero a veces los ignora silenciosamente. Si es crítico optimizar SEO de cada post, el usuario tiene que confirmar en /wp-admin que se guardaron.
6. **Para nueva preview/landing pública sin login:** patrón usado en `nueva-home/` y `reina-de-otavalo/media-kit-2026/`. Copia directa de archivos al `BASEPATH/...` con `cp -rf images/. images/`.
7. **WP REST + metas privados:** WordPress por seguridad descarta silenciosamente metas con prefijo `_` (como `_elementor_data`) en escrituras REST, aunque devuelva 200. Para escribirlos necesitás un mu-plugin que los registre con `register_post_meta(..., 'show_in_rest' => true)`. Patrón usado en Dimapar: `dimapar-rest-meta.php` en `/wp-content/mu-plugins/`.
8. **Elementor 4.x acepta tanto `section/column` (legacy) como `container` (3.16+):** si el sitio tiene contenido viejo en formato section/column, inyectar containers nuevos puede causar que el editor descarte silenciosamente. Usar el mismo formato que la página ya tiene cuando inyectes `_elementor_data`.
9. **Elementor purga `<style>` en widgets HTML por seguridad** pero permite `<link rel="stylesheet">` y `<script src=...>`. Para inyectar CSS custom desde un widget HTML, subir el CSS como archivo externo y referenciarlo con `<link>`.
10. **ModSecurity del hosting bloquea uploads de `.css` y `.js` vía WP REST media** (HTTP 406). Para subir esos archivos hay que usar cPanel File Manager directamente, no automatizar vía REST.
11. **Proyecto Cotacachi/Intag Trail = SaaS nuevo, NO Otavalo Explorer:** si el usuario menciona la app de inscripciones, recordar que el desarrollo es en otro repo nuevo (no en `/App-registros-online`) y lo maneja otro Claude. Yo aquí solo manejo entregables comerciales.

---

## Notas técnicas de septiembre 2026

Todas comprobadas en producción, no teóricas.

### APIs de Google — el entorno

Las librerías no están en el Python del sistema. **Hay un venv en `.venv/` del repo**
(gitignored) con `google-auth`, `google-auth-oauthlib` y `google-api-python-client`. Se usa
`../.venv/bin/python` desde `tracking/`.

El **token OAuth expira cada 7 días** con la pantalla de consentimiento en modo prueba. Se
renueva con `rm tracking/token.json && .venv/bin/python tracking/auth.py`, que abre el
navegador. El usuario tiene que correrlo él.

**El alcance es solo de lectura** (`webmasters.readonly`): se puede consultar Search Console
e inspeccionar URLs, pero **no reenviar sitemaps**. Y pedir indexación de una URL **no existe
en la API** de Google, solo en la interfaz — hay que pedírselo al usuario.

### Elementor — la trampa que apareció cinco veces

Escribir `_elementor_data` por REST **guarda en la base pero no se ve en el sitio**: Elementor
sirve una copia cacheada y la escritura por API no dispara su hook de guardado.

Después de cualquier cambio hay que pedirle al usuario:
**wp-admin → Elementor → Herramientas → Regenerar archivos y datos**.

Detalle que costó un rato: el contenido guarda los acentos escapados, así que para buscar y
reemplazar hay que usar `"P\\u00e1ginas Web en Quito"`, no el texto con tilde.

Y el CSS de Elementor convierte `<b>` en bloque dentro de `td.desc`, así que **una negrita
dentro de una viñeta parte la línea en dos**.

### Yoast por API — necesita un mu-plugin

WordPress descarta silenciosamente los metas con prefijo `_` en escrituras REST, así que los
campos de Yoast no se pueden editar. Peor: **cambiar el título del post no cambia lo que se ve
en Google**, porque Yoast guarda el suyo aparte y ese es el que manda (el H1 sí cambia, el
`<title>` no).

La solución está en `creativeweb/fase-0/cw-yoast-rest.php`, lista para reusar.

⚠️ **No llamar a `do_action('wpseo_save_indexable', $post_id)`**: Yoast lo engancha a
`Indexable_Ancestor_Watcher::reset_children()`, que espera más argumentos, y provoca un error
fatal. El meta alcanza a guardarse y la petición devuelve 500, así que las escrituras quedan
a medias. Basta con borrar la fila de `wp_yoast_indexable`.

### Redirection — se instala entero por API

`POST /wp/v2/plugins {"slug":"redirection","status":"active"}` y después
`POST /redirection/v1/plugin/data {"upgrade":"retry"}` (el parámetro solo acepta
`stop`, `skip` o `retry`) para crear las tablas. Hay que repetirlo hasta que devuelva
`finish-install`.

Las redirecciones se crean con `POST /redirection/v1/redirect`. **El borrado por API no
funcionó** con ninguna de las formas probadas; hay que hacerlo desde wp-admin.

Para un catch-all de 404 se usa `match_type: "page"` con
`action_data: {"page":"404","url":"..."}` y regex en `url`. Así solo actúa sobre páginas que
no existen y no toca las vivas.

⚠️ **Filtrar `/wp-content/` al generar un mapa de redirecciones.** Search Console devuelve
archivos de imagen como si fueran páginas, porque aparecen en búsqueda de imágenes.
Redirigirlos es inofensivo —los estáticos no pasan por WordPress— pero ensucia la lista.

### Redirecciones — la regla que se aprendió fallando

**Verificar que el destino exista antes de crear el 301.** En OKCars se crearon
redirecciones hacia artículos que estaban programados y todavía no publicados: el resultado
era 301 → 404, que es peor que el 404 original.

Y al consolidar contenido: **enriquecer la página destino antes de redirigir hacia ella**.
Redirigir ocho artículos hacia una página delgada es una degradación, no una consolidación.

### publish_batch.py — el bug de los duplicados

El detector usaba `status=any`, que **no devuelve los posts programados**. Un relanzamiento
duplicaba todo el lote (pasó en Odontología Life con 20 posts). Ya está corregido en OKCars:
pide cada estado por nombre y pagina. **Verificar que la copia que se use tenga el arreglo.**

Segunda trampa (2026-10-01): **un POST que se corta por timeout puede haberse creado igual**
en el servidor, y el reintento a ciegas lo duplica con slug `-2`. La copia de
`okcars/octubre-2026-tanda2/publish_batch.py` ya busca el slug antes de reintentar. **Usar
esa copia como base de las tandas siguientes.**

### Números de proforma

Se usan dos series: **1-2-13XX** para desarrollo y **1-6-XXXX** para hosting (la real de
hosting, vista en la proforma 1-6-2374 de junio 2026). La serie 1-2 la veníamos inventando;
si hay duda, preguntar el número que corresponde.

### Precios anuales de hosting — no multiplicar

| Plan | Anual | Correos | Disco |
|---|---|---|---|
| Inicial | $59,99 | 10 | 3 GB |
| Webmaster | $83,88 | 20 | 10 GB |
| Pymes | $95,88 | ilimitados | 20 GB |
| Pro (la web lo llama «Ilimitado») | $239,88 | ilimitados | ilimitado |
| Dominio .com | $21,99 | | |
| Dominio .com.ec / .ec | $48,99 | | |

Los $4,99 / $6,99 / $7,99 de la web son **valores mensuales de escaparate**; el anual no
siempre es esa cifra × 12. **La tienda manda**: es lo que efectivamente se cobra.

### Acceso a archivos del usuario

macOS bloquea iCloud, Escritorio y Descargas. Con el sandbox desactivado se puede abrir un
archivo suelto de Descargas si se conoce la ruta exacta, pero **no listar la carpeta**. Lo
práctico es pedirle que pegue la imagen con `Ctrl+V` o que deje el archivo en
`_entrada/` del repo (gitignored).

---

## Notas técnicas de octubre 2026

Todas comprobadas en producción.

### El navegador del usuario bloquea Google Analytics

En el Chrome del usuario no cargan gtag.js ni gtm.js (y los `collect` dan 503). **No sirve para
probar medición ni para el «Tiempo real».** Verificar así:
- interceptar `window.gtag` con JavaScript y disparar el clic (sin abrir WhatsApp);
- bajar `gtm.js?id=GTM-XXXX` y buscar los eventos y el ID de medición;
- pedirle que pruebe desde el celular sin bloqueador.
Chrome headless no sirve para GA4: Google lo filtra como bot, y además no baja de 500 px de ancho
(una captura a 390 px recorta una página de 500).

### LiteSpeed esconde los scripts

LiteSpeed convierte el JS inline en `src="data:text/javascript;base64,..."` y quita los comentarios
HTML. Un `grep` del texto da 0 aunque el código esté. **Decodificar los base64 antes de concluir
que algo no está instalado.**

### Elementor por REST

- `DELETE /wp-json/elementor/v1/cache` = «Regenerar archivos y datos». Funciona sin wp-admin.
- Las metas de Elementor se escriben **de a una** en llamadas separadas; enviadas juntas con
  `template` dieron 403 en Dimapar.
- Los Códigos personalizados (`elementor_snippet`) se crean y editan por REST con
  `_elementor_location`, `_elementor_code` y `_elementor_conditions`.
- Un widget agregado a una plantilla de Theme Builder afecta a todos los productos que la usan
  (Bandolín: la plantilla 371 no tenía el widget de descripción y 39 fichas no la mostraban).

### GA4 duplicado por gtag pegado a mano

Patrón repetido (Dimapar, Creative Web): Site Kit carga GA4 y además hay un gtag del mismo ID en un
Código personalizado. gtag une el mismo ID y no duplica el `page_view` (verificado contando
`collect` en el navegador), pero sobra: reemplazar ese snippet por el listener o por GTM.

### GTM por API

- El tipo de condición CSS se llama `cssSelector` (no `matchCssSelector`).
- Botones flotantes de Click to Chat no son enlaces: `linkClick` no los ve. Agregar un disparador
  `click` con `cssSelector` `#ht-ctc-chat, #ht-ctc-chat *` a la misma etiqueta `whatsapp_click`.
- Un mismo clic de WhatsApp puede aparecer como `whatsapp_click`, `click` (medición mejorada) y
  `Click` (Click to Chat). **En informes contar solo `whatsapp_click`.**
- El `form_submit` automático de GA4 sale del buscador (formularios GET): para las cotizaciones de
  Elementor usar otro nombre (`form_contacto`) y no mezclarlos.

### Otros plugins por REST

- **WP Super Cache:** `POST /wp-super-cache/v1/cache {"wp_delete_all_cache": true}`.
- **Code Snippets:** se instala por `wp/v2/plugins` y los PHP se crean en
  `POST /code-snippets/v1/snippets` (`scope: global`, `active: true`).
- Al instalar un plugin, WordPress pone el sitio en «mantenimiento» unos segundos: si otra
  actualización corre a la vez, la instalación devuelve 503. Verificar que el home responda 200 y
  reintentar.
- **WooCommerce Store API** sirve para probar el pago por país sin tocar el admin: `GET cart` →
  `Cart-Token` y `Nonce`, `add-item`, `update-customer` con país y **provincia válida**.

### Search Console

- Picos de impresiones con 0 clics en 2-3 días (Dimapar `/contacto/`: 564 mil) son búsquedas
  automatizadas: excluirlos de cualquier comparación.
- Filtros de WooCommerce (`?wprfilters&filter_product_tag=…`) generan miles de URLs: bloquearlas en
  robots.txt (Yoast → Editor de archivos, **fuera** del bloque de Yoast).
- La URL Inspection API da el estado de cada URL según Google (fetch y cobertura); 587 URLs tardan
  ~40 min a 1 por segundo.

### Git: el puerto 22 puede estar bloqueado

Si `git push` falla con «Operation timed out», subir por HTTPS con la sesión de `gh`, sin tocar la
configuración:
`git -c credential.helper= -c credential.helper='!gh auth git-credential' push https://github.com/santysos/informes-SEO.git main`

### Agentes en paralelo

Comparten el scratchpad y se pisan los scripts con el mismo nombre (pasó con `gen.py`). En el
prompt, pedir que usen una subcarpeta propia, y al final **revalidar todo el lote**.

### Firma electrónica

No pedir ni aceptar la clave del `.p12` por el chat (queda en el historial). Firmar con FirmaEC o
con un script que el usuario corre en su propia terminal.


### Bing Webmaster Tools (desde 2026-11-27)

42 sitios importados desde Search Console, todos verificados. Clave única en `.env`
(`BING_WMT_API_KEY`). `tracking/bing.py` compara Bing contra Google en los mismos días
(clics, impresiones, % de marca); `--consultas` lista las búsquedas de Bing. Bing tiene
**AI Performance (beta)**: citas en Copilot y búsqueda con IA (ChatGPT busca sobre el
índice de Bing). DentiLab tiene IndexNow en producción (`node scripts/indexnow.mjs`).
Volumen de búsqueda por país: `GetKeywordStats?q=…&country=ec&language=es-ES` (con `es-EC` da
error 400); devuelve 24 semanas.
