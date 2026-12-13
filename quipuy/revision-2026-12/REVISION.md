# Quipuy: revisión SEO con los 8 pasos (2026-12-13)
Solo lectura. Search Console 13-nov → 10-dic contra 16-oct → 12-nov; GA4 536146659; 199 URL del sitemap pedidas e inspeccionadas.

## Resultado
- Clics 1.442 vs 868 (+66 %). El post de multas del ATS aporta 488 (29 antes). Sin él: 954 vs 839 (+14 %).
- 1 al 11 dic: 79 clics/día. Marca: 63 % de los clics con consulta visible. El inicio vive de «quipuy» (665 de 668 clics).
- Registros GA4: sep 12 · oct 11 · nov 3 · dic 5 en 12 días (GA4 pierde altas; contar en la base). Casi todos entran por el inicio.
- Técnica sana: 199 en 200, un H1, descripción en todas, sin títulos repetidos, 0,5 s.

## Problemas
1. 58 de 199 URL sin indexar (36 descubiertas, 13 rastreadas, 9 desconocidas); 56 son posts. 34 de esos 56 no reciben enlaces.
2. Causa: `getRelatedPosts` (src/lib/blog.ts:69) toma siempre los 3 más nuevos de la categoría. 64 de 180 posts sin enlaces, 31 con uno.
   Además `/blog` (src/app/blog/page.tsx) muestra solo 31 de 180 posts (`slice(0, 30)`) y no tiene páginas siguientes ni categorías.
3. 101 posts con 0 clics en 90 días; 44 sin impresiones.
4. Compiten: nota de crédito/tutorial, DIMM (2), facturador SRI (varios), honorarios (2).
5. ATS: `ats-mensual-quipuy`, `ats-mensual-2026-guia-completa` y `src/lib/sri/calendario.ts:318` dicen «mes siguiente»; el instructivo del SRI dice mes subsiguiente.
6. `/contadores` está en el menú y es indexable, pero falta en el sitemap. `today` como lastmod en las páginas fijas.

## Propuesta
1. Corregir el plazo del ATS en los 2 posts y en el calendario.
2. `/blog` por categorías con todos los posts; relacionados por tema + página que vende; `/contadores` al sitemap. Una tanda, medir 4 y 8 semanas.
3. Enlazar desde el post de multas del ATS hacia la guía del ATS y /contadores (sin tocar título ni texto líder).
4. Unir repetidos y decidir los que no tienen impresiones.

## Publicado el 2026-12-13 (commit a5f6f0c6 de Quipuy, en producción)
- ATS en el mes subsiguiente (Res. NAC-DGERCGC16-00000278, art. 4, leída en el PDF del SRI): 3 posts y el calendario de contadores. En los mismos posts, multas ($30 a $180 por anexo) y meses sin movimientos corregidos.
- `/blog`: índice por tema con los 180 posts (antes 31). «Sigue leyendo»: 3 tarjetas + 3 enlaces por tema; mínimo 3 enlaces recibidos por post (antes 64 sin ninguno).
- `/contadores` en el sitemap y en los posts con `cta: contadores`. Post de multas: 2 enlaces a las guías del ATS; título y respuesta sin tocar.
- **Medir 11-ene y 8-feb-2027:** URL sin indexar (línea base 58), clics sin el post del ATS (954 en 28 días), registros en la base.
- Pendiente enero: unir repetidos (nota de crédito, DIMM, facturador SRI, honorarios, comparativas) y decidir los 44 sin impresiones.
