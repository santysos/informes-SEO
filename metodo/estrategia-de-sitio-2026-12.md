# Estrategia de sitio: 8 pasos y qué hacemos con cada uno

Origen: hilo de Noel Ceta comentado por @gu.ferrey (TikTok, dic-2026). Presume de «5 a 21.540
clics en 16 días», pero otro mensaje suyo dice que octubre ya tenía 18.269: **no prometer ese
salto a nadie**. Sirve como lista de control. Se contrastó con nuestros datos de Search Console.

| Paso del hilo | Qué hacemos nosotros | Estado |
|---|---|---|
| 1. La búsqueda exacta en el título y H1 del inicio; H2 como preguntas | Sí, si el inicio no vive de la marca. Si casi todos sus clics son de marca, el nombre se queda en el título y la búsqueda va en el H1 | Por medir |
| 2. Lo básico: un H1, menú con enlaces normales, página que llega completa, respuesta rápida | Auditoría antes de escribir (abajo) | Adoptado |
| 3. Quitar duplicados y redirigir | Enriquecer el destino → 301 → **pasar el viejo a borrador** → corregir enlaces | Adoptado |
| 4. Una página por comparación, con ficha previa | Solo si Search Console o Bing muestran esa búsqueda. 136 páginas de plantilla en un sitio chico es riesgo de contenido en masa | Con filtro |
| 5. Grupos: página guía + artículos relacionados | Sí. La serie UAFE (6 artículos + página que vende) trajo el 76 % de los clics de Creative Web en oct-nov 2026 | **Probado** |
| 6. Datos que nadie más tiene | Promedios anónimos de nuestros sitios o sistemas, o una medición propia. Publicar método, fecha y tamaño de la muestra | Pendiente de probar |
| 7. Traducir lo que funciona | Solo si ya hay impresiones de otro idioma y el negocio vende ahí (Bandolín) | Con filtro |
| 8. Constancia, gente real, «que la IA tipee, no decida» | 1-2 por semana, fecha real o futura, nunca hacia atrás. Una persona elige temas y aprueba datos | Adoptado |

## Auditoría de sitio (antes de proponer artículos)

1. **Bajar el sitemap y pedir cada URL.** Las que responden 301 no deben estar. En WordPress,
   Redirection no quita el post: si sigue publicado, aparece en el sitemap, el blog y
   «anterior/siguiente». En Creative Web eran 56 de 135.
2. **Cadenas de redirección:** el destino de un 301 no puede ser otro 301.
3. **Enlaces desde el texto, no desde el menú.** Contar cuántos artículos enlazan a cada uno.
   Menos de 2 = aislado. Los «últimos artículos» al pie no cuentan: son los mismos en todo el sitio.
4. **Cada artículo nuevo recibe enlaces el día que sale.** Al publicarlo, sumarlo a los artículos
   viejos de su grupo. Dos de la UAFE salieron sin eso: a los 6 y 13 días Google no los había visitado.
5. **Inspeccionar por API los recién publicados** a la semana: «Discovered – not indexed» o «unknown» =
   faltan enlaces internos.
6. **Un H1 por página, título y descripción sin repetir**, y el texto presente sin JavaScript.
7. **Bloques compartidos con precios** (plantillas de Elementor dentro de artículos): comparar contra
   la tienda. Suelen quedarse viejos en muchos artículos a la vez.

## Armar un grupo

- Una página que vende y 4-8 artículos, cada uno con **una** pregunta. Si dos responden lo mismo, se unen.
- Mirar las consultas de cada artículo (6 meses): si se repiten las mismas, es una sola página.
- La página que vende lleva la frase de búsqueda en H1 y título, el precio, preguntas y enlaces a las guías.
- Cada artículo termina con «Te puede servir»: 3 artículos del grupo + la página que vende.
- La guía se queda con la URL cuyo nombre responde mejor la búsqueda, y en empate la de más clics en 12 meses.

## Ficha antes de escribir (la decide una persona)

Búsqueda exacta y de dónde salió · qué URL la responde hoy · respuesta en una frase · secciones ·
tabla o dato propio · 4 preguntas · 3 enlaces que salen y **2 artículos viejos que lo van a enlazar** ·
página que vende · qué no se puede afirmar.

## Medir

Anotar antes: fecha, URL, clics, impresiones y posición. Una etapa por vez, 4 y 8 semanas, vista `page`.
Quitar páginas con impresiones basura. No tocar la página líder.

**Caso en curso:** Creative Web, `informes-SEO/creativeweb/limpieza-2026-12/`. Al medirlo, cambiar la
columna «Estado» de esta tabla según el resultado.
