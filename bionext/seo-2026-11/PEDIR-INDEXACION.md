# Bionext — URLs para pedir indexación (Search Console → Inspección de URLs → «Solicitar indexación»)

Google deja ~10 solicitudes por día. Estado al 2026-11-20 (URL Inspection API): de 96 URLs del sitemap,
36 indexadas. Detalle en `indexacion-antes.json`.

## Día 1 — fichas ampliadas hoy (de ~300 a 615-667 palabras) y páginas clave
https://www.bionext.com.ec/producto/bionext-calcio-azufre/
https://www.bionext.com.ec/producto/bionext-power/
https://www.bionext.com.ec/producto/citozyme/
https://www.bionext.com.ec/producto/bionexteem/
https://www.bionext.com.ec/producto/bionext-silicio/
https://www.bionext.com.ec/producto/bionext-amino-80/
https://www.bionext.com.ec/tienda/
https://www.bionext.com.ec/categoria-producto/bioestimulantes/
https://www.bionext.com.ec/categoria-producto/elicitores-autodefensas/
https://www.bionext.com.ec/categoria-producto/enmiendas-suelo/

## Día 2 — artículos que enlazan las fichas
https://www.bionext.com.ec/blog/
https://www.bionext.com.ec/bioestimulantes/bionext-power-sequia-estres/
https://www.bionext.com.ec/bioestimulantes/bionext-silicio-paredes-celulares/
https://www.bionext.com.ec/tecnica-agricola/bionext-calcio-21-cuando-aplicar/
https://www.bionext.com.ec/bioestimulantes/que-es-un-bioestimulante/
https://www.bionext.com.ec/bioestimulantes/que-producto-bionext-usar-segun-necesidad/
https://www.bionext.com.ec/cultivos-ecuatorianos/deficiencia-calcio-rosas-sintomas/
https://www.bionext.com.ec/cultivos-ecuatorianos/botrytis-oidio-rosas-nutricion-preventiva/
https://www.bionext.com.ec/bioestimulantes/bioestimulante-vs-hormona-vegetal/
https://www.bionext.com.ec/quienes-somos/

## Día 3 — segunda tanda de fichas ampliadas (2026-11-23)
https://www.bionext.com.ec/producto/bionext-setting/
https://www.bionext.com.ec/producto/bionext-calcio-magnesio/
https://www.bionext.com.ec/producto/bionext-boro/
https://www.bionext.com.ec/producto/bionext-zinc-10/
https://www.bionext.com.ec/producto/bionext-magnesio-7/
https://www.bionext.com.ec/producto/bionext-fulvic-wp/
https://www.bionext.com.ec/categoria-producto/quelatos-correctores/
https://www.bionext.com.ec/tecnica-agricola/quelatos-vs-sulfatos-absorcion/
https://www.bionext.com.ec/tecnica-agricola/interpretar-analisis-foliar/
https://www.bionext.com.ec/tecnica-agricola/enmiendas-suelos-acidos-sierra-ecuador/

## Día 4 — 2026-12-08 (hecho a mano por Santi)
Estado 8-dic: 73 de 93 indexables dentro (`indexacion-2026-12-08.json`). Se pidieron las fichas que
siguen fuera y que más clics perdieron: Citozyme, Bionexteem, Silicio, Amino 80, Power, /tienda/,
Setting, Boro, Calcio Azufre, categoría Bioestimulantes y Calcio Magnesio (11).

## Día 5 — pendiente (no alcanzó el cupo del 8-dic)
https://www.bionext.com.ec/producto/bionext-zinc-10/
https://www.bionext.com.ec/producto/bionext-fulvic-wp/
https://www.bionext.com.ec/producto/bionext-k45/
https://www.bionext.com.ec/categoria-producto/enmiendas-suelo/
https://www.bionext.com.ec/blog/
https://www.bionext.com.ec/quienes-somos/
https://www.bionext.com.ec/bioestimulantes/bionext-silicio-paredes-celulares/

## Estado 2026-12-23 — reemplaza la lista del día 5
111 de 118 URLs del sitemap en Google (`indexacion-2026-12-23.json`; 3 de las 7 restantes son carrito, pago y cuenta, fuera a propósito). Ya volvieron las 10 fichas caídas salvo Zinc 10 y Fulvic. Pedir solo estas 4:
https://www.bionext.com.ec/producto/bionext-zinc-10/
https://www.bionext.com.ec/producto/bionext-fulvic-wp/
https://www.bionext.com.ec/quienes-somos/
https://www.bionext.com.ec/blog/

- Semanas (clics / impresiones): 30-nov 48 / 1.114 · 7-dic 73 / 2.804 · 14-dic 76 / 2.881.
- `whatsapp_click` 9→23-dic: 2 (1 de Ecuador). Botones, enlace y evento presentes en las 9 páginas revisadas; falta un clic de prueba real.
- Visitas de Ecuador: 50 → 63 → 77 por semana. El salto del total (326 usuarios la semana 51) es de fuera: no contarlo.
- Por corregir: 11 artículos de mayo (631, 636, 645, 653, 659, 664, 669, 675, 680, 689, 698) con título de 108-125 caracteres y sin descripción. El 680 (calendario agrícola) es el artículo con más impresiones (1.816 en 30 días, pos. 6,7) y dice 2026.
- Servidor: 1,6-2,3 s en responder cada página y ~5 s con 4 pedidos a la vez; sin señales de caché de página. Un PDF: 0,6 s.

## 2026-12-24 — títulos y descripciones de los 11 artículos de mayo
Publicados y verificados en vivo (`titulos_mayo.py`; respaldo en `antes/yoast-posts-mayo.json`; volver atrás con `--revertir`). No se tocó el texto ni la fecha. Guardar cada artículo toma ~1 minuto en el servidor. Medir el 21-ene-2027 contra 23-nov→22-dic: calendario 28 clics / 1.816 impr.; cacao 12 / 983.
Calendario 2027: `bionext/calendario-2027/BORRADOR.md`, sin publicar; espera OK del usuario y 7 validaciones de Bionext.
