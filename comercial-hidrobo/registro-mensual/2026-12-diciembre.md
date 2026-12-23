# Registro de trabajo — Diciembre 2026
**Cliente:** Comercial Hidrobo · comercialhidrobo.com
**Foco del mes:** ordenar el blog: enlazar los artículos entre sí y unir los repetidos
**Scripts y respaldos:** `comercial-hidrobo/revision-2026-12/`

## Línea base (antes de cambiar, 13-dic-2026)
- Search Console 13-nov → 10-dic: 3.326 clics (3.568 las 4 semanas anteriores, −7 %).
- Artículos publicados: 240. Sin ningún enlace desde otro artículo: 127. Con uno solo: 53. Sin indexar: 12.
- Citas de taller (personas en `/gracias-cita-taller/`): 1→18 nov 7 · **19 nov → 12 dic 19** (tras arreglar el formulario).
- Formulario dentro de los artículos: 1 cita, desde mantenimiento Renault. Sí se mide; convierte poco.

## Artículos que se unen (90 días: clics / impresiones del que desaparece)
| Desaparece | Queda | Dato |
|---|---|---|
| 8185 precio Duster Iconic | 7991 Duster precio (sin tocar el texto) | 9 / 2.205 |
| 8288 cómo leer una ficha técnica | 8230 qué incluye la ficha técnica | 2 / 936 |
| 9289 Nissan Frontier Ecuador | 8901 Frontier precio | 0 / 355 |
| 8577 cómo cuidar su auto nuevo | 8112 primer mantenimiento | 0 / 107 |
| 9551 seguros para autos nuevos | 8516 seguro de auto nuevo | 0 / 467 |
| 9018 Arrizo 5 Pro Max precio y garantía | 9396 Arrizo 5 Pro Max precio | 8 / 2.296 |
| 9151 valor reventa, qué marca | 9687 valor de reventa | 13 / 1.728 |
| 8092 y 8018 garantía de fábrica | 8282 qué cubre la garantía | 3 / 1.305 |
| 12436 y 8523 crédito | 8509 crédito vehicular | 6 / 2.509 |

Los pilares 9405 (eléctricos) y 9472 (chinos) no se tocan: en medición hasta el 17-dic. Solo reciben enlaces.
**Medir:** 11-ene y 8-feb-2027.

## Resultado (13-dic-2026)
- 226 artículos con «Le puede interesar» (923 enlaces) y 11 unidos en 9. Quedan 229 artículos.
- Revisión en vivo de las 240 direcciones: **0 problemas** (un H1, enlaces nuevos presentes, redirecciones directas a una página viva).
- Respaldo de los 240 artículos en `revision-2026-12/antes/` (solo local, no va al repo). Revertir enlaces: `enlazar.py --revertir`.

## OKCars (14-dic-2026)
- 5 artículos de traspaso con costos oficiales, WhatsApp en inicio, vehículos, financiamiento y contacto, 115 artículos conectados, tablas reparadas, 5 artículos programados del 16-dic al 13-ene.
- Detalle y pendientes: `okcars/revision-2026-12/README.md`. **Medir:** 11-ene y 8-feb-2027.

## Medición de los 2 pilares (23-dic-2026, datos hasta el 21-dic; no se cambió nada en el sitio)
Google tuvo dos actualizaciones generales seguidas: 10→24-nov y 24-nov→18-dic (status.search.google.com). Los pilares se reescribieron el 9-19 nov: **no se puede separar el efecto del texto del de Google**.

| Semana | Eléctricos 9405 (clics / pos.) | Chinos 9472 (clics / pos.) | Todo el sitio |
|---|---|---|---|
| 15-21 sep | 61 / 6,7 | 30 / 4,5 | |
| 3-9 nov (antes) | 25 / 9,2 | 44 / 5,1 | 855 |
| 24-30 nov | 8 / 14,7 | 25 / 4,6 | 797 |
| 8-14 dic | 9 / 18,5 | 34 / 5,9 | 896 |
| 15-21 dic | 9 / 24,2 | 8 / 9,8 | **579 (−35 %)** |

- Eléctricos ya caía antes de reescribirlo (61 → 25). Para «carros electricos ecuador» Google ahora muestra más `auto-electrico-mas-barato-ecuador-2026` (913 impresiones, pos. 5,8) que el pilar (60, pos. 31,9): 24-nov→21-dic.
- URLs con «electric»: 815 → 693 clics (12-oct→8-nov contra 24-nov→21-dic).
- La baja del sitio empieza el 16-17 dic y es igual en artículos (702 → 442) y en las demás páginas (138 → 87), que no se tocaron. Misma semana de 2025: 951 → 906 (−5 %). También bajaron otros sitios nuestros; OKCars no.
- Citas de taller (personas por día en `/gracias-cita-taller/`): oct 11 · nov 11 · **1→22 dic 27**. Semana 8-14 dic: 8; 15-21 dic: 7.
- **Decisión propuesta:** no tocar los pilares ahora. Revisar el 30-dic si el sitio se recupera y decidir el 11-ene. Google preanunció otra actualización para enero de 2027.
