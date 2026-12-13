# Creative Web: limpieza, relacionados y correos corporativos (publicado 2026-12-13)

**Estado: publicado el 2026-12-13.** Medir el 11-ene y el 8-feb de 2027.

- `textos.py`: textos nuevos y mapa de enlaces (lo que se edita).
- `preparar.py`: lee el sitio y arma `cambios.json` con el antes y el después. No escribe en el sitio.
- `vista.py` y `revision.py`: vistas previas en `borradores/`.
- `aplicar.py`: sin opciones, simula. Con `--aplicar`, publica (unos 25 min por las pausas). Con
  `--revertir --aplicar`, devuelve textos y vuelve a publicar; las 7 redirecciones nuevas se apagan a mano.
- Si alguien editó una página después de preparar, `aplicar.py` se detiene: correr `preparar.py` otra vez.

Contenido: 49 páginas · 7 redirecciones nuevas · 13 cadenas corregidas · 63 artículos a borrador.
No se tocan 4098 (sujeto obligado) ni 4094 (código de registro: medición hasta el 25-dic; ese día sumarle
4132 y 4134 a la serie).

Al publicar: anotar en `../registro-cambios.md` **antes**, y pedir al usuario que solicite en Search
Console la indexación de 4132, 4134, 2750, 2781 y la página de correos.

Base (12-nov a 9-dic): 148 clics, 18.077 impresiones, posición 15,5. Medir a 4 y 8 semanas.
Pendiente aparte: plantilla Elementor 2243 (precios viejos, «ilimitados desde $4,99») sigue en el artículo 3456.
