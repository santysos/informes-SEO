# OKCars: cambios del 14-dic-2026

Diagnóstico y línea base en `REVISION.md`. Respaldo de los 115 posts y de la página 520 en `antes/` (solo local).

| Qué | Cómo |
|---|---|
| 5 posts de traspaso (1118, 1408, 1604, 1615, 1841) | Costos oficiales y en usted. Títulos y direcciones sin cambios |
| Botón de WhatsApp en inicio, vehículos, financiamiento y contacto | Código personalizado de Elementor **1918** (`boton-whatsapp.html`). Elementor ignora las condiciones escritas por API y lo carga en todo el sitio: el CSS lo muestra solo en esas páginas |
| Botón «Whatsapp» de financiamiento | Llevaba a vehículos; ahora abre WhatsApp (widget b76d3f5) |
| Tablas | 40 posts de octubre y noviembre salieron con una letra por celda, y 12 de septiembre con una sola fila. Error nuestro en `octubre-2026/gutenberg.py`, corregido |
| Enlaces rotos y autos vendidos | `textos.py` (ROTOS, MOVIDOS, V) |
| «Le puede interesar» | 4 por artículo, mínimo 3 entradas cada uno (`armar.py`) |
| 5 posts de diciembre | Regenerados y programados: 16, 23 y 30-dic, 6 y 13-ene a las 09:00 |

## Costos del traspaso: fuentes
- 1 % de transferencia de dominio, sobre el mayor entre contrato y avalúo: SRI (gob.ec SRI-006-04-03 y preguntas frecuentes de
  impuestos vehiculares) y Movidelnor. La tarifa progresiva de la Ley Antipillos quedó sin efecto (sentencia 94-24-IN/25, 23-ene-2025).
- Tasa: $7 (Cuenca EMOV y Quito) a $12,98 (Guayaquil ATM). Matrícula nueva: $22 (EMOV, ATM). Movidelnor no publica valor.
- Notaría $20-40 y gravámenes $5-10: referenciales, vienen de los posts anteriores, sin tarifa oficial verificada.
- Atraso de más de 30 días: 5 % del SBU = $24,10 con $482 (COIP 392 núm. 13).

## Formulario
Funciona: 37 envíos guardados en Elementor, 6 en noviembre, con todas las acciones de correo correctas. GA4 no los registra (0 form_submit).

## Pendiente
- Etiquetas fuera de Google: Yoast → Ajustes → Etiquetas → desactivar «Mostrar etiquetas en los resultados». No se puede por API.
- 1396 (patio o particular) pone $120 de traspaso en su tabla: no cuadra con los nuevos costos.
- 1110, 1112, 1113, 1119, 1123 y 1126 todavía mencionan SOAT en vez de SPPAT.
- Número distinto en «Quiénes somos»: 593990970624.
- Medir 11-ene y 8-feb-2027.

## Resultado (14-dic-2026)
- 115 de 115 artículos actualizados y revisados en vivo: 0 problemas; 494 enlaces distintos comprobados, ninguno roto.
- Diciembre programado sin duplicados: 2038 RAV4 (16-dic), 2034 Escape (23-dic), 2037 SUV < $15.000 (30-dic), 2036 Sorento (6-ene), 2035 Creta (13-ene).
