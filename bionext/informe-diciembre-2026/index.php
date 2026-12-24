<?php
session_start();
if (empty($_SESSION['auth_bionext_informe'])) { header('Location: login.php'); exit; }
$articulos = require __DIR__ . '/articulos.php';
$grupos = ['2026-05' => 'Mayo', '2026-10' => 'Octubre', '2026-11' => 'Noviembre'];
// Google Search Console, solo Ecuador, semanas de lunes a domingo
$semanas = [
  ['28 sep', 27, 230], ['5 oct', 26, 157], ['12 oct', 31, 198], ['19 oct', 31, 216],
  ['26 oct', 40, 233], ['2 nov', 27, 217], ['9 nov', 31, 246], ['16 nov', 43, 718],
  ['23 nov', 31, 896], ['30 nov', 42, 852], ['7 dic', 57, 2024], ['14 dic', 61, 2111],
];
$num = fn($n) => number_format($n, 0, ',', '.');
function barras($semanas, $col, $que, $num) {
  $max = max(array_column($semanas, $col)); $n = count($semanas);
  $w = 600; $h = 210; $base = 176; $paso = $w / $n; $a = 24;
  $s = "<svg viewBox=\"0 0 $w $h\" role=\"img\" aria-label=\"$que por semana\"><line x1=\"0\" x2=\"$w\" y1=\"$base\" y2=\"$base\" stroke=\"#CBD5E1\"/>";
  foreach ($semanas as $i => $f) {
    $x = $i * $paso + ($paso - $a) / 2; $al = max(6, $f[$col] / $max * 140); $y = $base - $al; $c = $x + $a / 2;
    $s .= sprintf('<g><title>Semana del %s: %s</title><rect x="%.1f" y="0" width="%.1f" height="%d" fill="transparent"/><path d="M%.1f %dV%.1fq0-4 4-4h%dq4 0 4 4V%dz" fill="#1A4A7A"/>',
      $f[0], $num($f[$col]), $i * $paso, $paso, $h, $x, $base, $y + 4, $a - 8, $base);
    if ($i === 0 || $i >= $n - 1) $s .= sprintf('<text x="%.1f" y="%.1f" class="v">%s</text>', $c, $y - 8, $num($f[$col]));
    if ($i % 2 === 1) $s .= sprintf('<text x="%.1f" y="198" class="e">%s</text>', $c, $f[0]);
    $s .= '</g>';
  }
  return $s . '</svg>';
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Informe diciembre 2026 — Bionext</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--azul:#002856;--claro:#1A4A7A;--lima:#93D500;--lima-t:#4C7600;--tinta:#0A1628;--gris:#5A6470;--linea:#E2E8F0;--suave:#F5F7FA}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:400 17px/1.6 Outfit,system-ui,sans-serif;color:var(--tinta);background:#fff}
.c{max-width:940px;margin:0 auto;padding:0 20px}
header{background:var(--azul);color:#fff;padding:34px 0 46px}
.logos{display:flex;justify-content:space-between;align-items:center;gap:20px;margin-bottom:40px}
.logos img{height:32px;width:auto;display:block}.logos .b img{height:40px}
h1{font-size:clamp(30px,5vw,44px);line-height:1.15;margin:0 0 14px;font-weight:700;text-wrap:balance}
header p{max-width:62ch;margin:0;color:#D6E0EC}
nav{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--linea);z-index:5}
nav .c{display:flex;gap:4px;overflow-x:auto;padding-top:8px;padding-bottom:8px}
nav a{white-space:nowrap;padding:7px 12px;border-radius:8px;color:var(--gris);text-decoration:none;font-size:15px;font-weight:500}
nav a:hover,nav a:focus-visible{background:var(--suave);color:var(--azul)}
section{padding:52px 0 8px;scroll-margin-top:52px}
h2{font-size:28px;line-height:1.2;margin:0 0 10px;color:var(--azul)}h3{font-size:19px;margin:30px 0 8px;color:var(--azul)}
p{max-width:68ch;margin:0 0 14px}a{color:var(--claro)}
.cifras{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--linea);border-radius:12px;margin:24px 0}
.cifras div{padding:18px;border-left:1px solid var(--linea)}.cifras div:first-child{border:0}
.cifras b{display:block;font-size:34px;line-height:1.1;color:var(--azul)}.cifras span{font-size:15px;color:var(--gris);line-height:1.35;display:block;margin-top:4px}
.g{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin:24px 0}figure{margin:0;min-width:0}figcaption{font-weight:600;margin-bottom:8px}
svg{width:100%;height:auto;display:block}svg text{font-family:inherit;text-anchor:middle}.v{font-size:19px;font-weight:600;fill:var(--tinta)}.e{font-size:15px;fill:var(--gris)}
g:hover path{fill:var(--azul)}
.t{overflow-x:auto;margin:16px 0}table{border-collapse:collapse;width:100%;font-size:16px}
th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--linea);vertical-align:top}th{font-size:14px;color:var(--gris);font-weight:600}
td:first-child{font-weight:600}
ul,ol{padding-left:22px;margin:0 0 16px;max-width:70ch}li{margin:7px 0}
details{border-top:1px solid var(--linea);padding:12px 0}details:last-of-type{border-bottom:1px solid var(--linea)}summary{cursor:pointer;font-weight:600;color:var(--azul)}
.nota{font-size:15px;color:var(--gris)}
.boton{display:inline-block;background:var(--lima);color:var(--azul);font-weight:700;text-decoration:none;padding:13px 22px;border-radius:10px;margin:10px 0}
footer{background:var(--azul);color:#D6E0EC;margin-top:56px;padding:26px 0;font-size:15px}footer .c{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}footer img{height:26px}footer a{color:#fff}
@media(max-width:720px){.cifras{grid-template-columns:1fr 1fr}.cifras div:nth-child(3){border-left:0}.cifras div:nth-child(n+3){border-top:1px solid var(--linea)}.g{grid-template-columns:1fr}.logos img{height:26px}}
</style>
</head>
<body>
<header><div class="c">
  <div class="logos"><span class="b"><img src="assets/logo-bionext.png" alt="Bionext"></span><img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web"></div>
  <h1>Más agricultores están encontrando a Bionext en Google</h1>
  <p>Informe de avance al 24 de diciembre de 2026: qué hicimos, qué resultado dio y qué sigue.</p>
</div></header>
<nav aria-label="Secciones"><div class="c"><a href="#resultado">Resultado</a><a href="#articulos">Artículos</a><a href="#hecho">Lo trabajado</a><a href="#sigue">Lo que sigue</a><a href="#ustedes">Lo que necesitamos</a></div></nav>
<main class="c">

<section id="resultado">
<h2>Resultado</h2>
<p>Las visitas desde Google en Ecuador pasaron de unas 30 por semana a cerca de 60 en las dos últimas semanas completas.</p>
<div class="cifras">
  <div><b>31</b><span>artículos creados y publicados</span></div>
  <div><b>111 de 118</b><span>páginas del sitio en Google (eran 36 de 96 el 20 de noviembre)</span></div>
  <div><b>252</b><span>visitas desde Google en 4 semanas (antes 168)</span></div>
  <div><b>10.046</b><span>veces que Bionext apareció en Google en 4 semanas (antes 3.059)</span></div>
</div>
<p class="nota">Últimas 4 semanas: 24 de noviembre al 21 de diciembre. Antes: 23 de octubre al 19 de noviembre. Todos los países.</p>
<div class="g">
  <figure><figcaption>Visitas desde Google por semana, Ecuador</figcaption><?= barras($semanas, 1, 'Visitas desde Google', $num) ?></figure>
  <figure><figcaption>Veces que Bionext apareció por semana, Ecuador</figcaption><?= barras($semanas, 2, 'Apariciones en Google', $num) ?></figure>
</div>
<details><summary>Ver los números semana por semana</summary><div class="t"><table><tr><th>Semana del</th><th>Visitas desde Google</th><th>Apariciones</th></tr><?php foreach ($semanas as $f): ?><tr><td><?= $f[0] ?></td><td><?= $f[1] ?></td><td><?= $num($f[2]) ?></td></tr><?php endforeach; ?></table></div></details>
<h3>Lo que todavía falta</h3>
<p>Los contactos aún son pocos. Desde el 5 de noviembre, cuando empezamos a contarlos, unas 10 personas de Ecuador tocaron el botón de WhatsApp. Ya llega más gente; el siguiente paso es que más de ellas escriban.</p>
</section>

<section id="articulos">
<h2>Artículos: 31 creados, 31 publicados</h2>
<div class="t"><table>
<tr><th>Grupo</th><th>Creados</th><th>Publicados</th></tr>
<tr><td>Primeros artículos (mayo)</td><td>11</td><td>11</td></tr>
<tr><td>Plan editorial aprobado (octubre y noviembre)</td><td>20</td><td>20</td></tr>
<tr><td>Total</td><td><b>31</b></td><td><b>31</b></td></tr>
</table></div>
<p>El plan que ustedes aprobaron está completo y no queda ningún artículo en espera. Los 31 ya están en Google. En las últimas 4 semanas trajeron 79 visitas; en las 4 semanas de referencia habían traído 6.</p>
<p><b>Los tres más visitados:</b> calendario agrícola (28 visitas), fertilización del cacao (12) y bioestimulantes para rosas en Cayambe (7).</p>
<?php foreach ($grupos as $m => $nombre): $l = array_filter($articulos, fn($a) => $a[0] === $m); ?>
<details><summary><?= $nombre ?>: <?= count($l) ?> artículos</summary><ul><?php foreach ($l as $a): ?><li><a href="<?= htmlspecialchars($a[2]) ?>" target="_blank" rel="noopener"><?= htmlspecialchars($a[1]) ?></a></li><?php endforeach; ?></ul></details>
<?php endforeach; ?>
</section>

<section id="hecho">
<h2>Lo trabajado</h2>
<p>En mayo el sitio anterior se llenó de páginas falsas de apuestas creadas por terceros. Bionext pasó de aparecer unas 4.000 veces al mes en Google a 338 en junio. Desde entonces el trabajo fue recuperar ese espacio.</p>
<div class="t"><table>
<tr><th>Cuándo</th><th>Qué hicimos</th></tr>
<tr><td>Octubre</td><td>Pusimos en línea el sitio nuevo, limpio y sin las páginas falsas. Empezamos a publicar el plan editorial.</td></tr>
<tr><td>Noviembre</td><td>Completamos los 20 artículos del plan.<br>Ampliamos 12 fichas de producto con usos, dosis, mezclas y preguntas frecuentes.<br>Recuperamos 27 enlaces antiguos de hojas técnicas y 2 de categorías que daban error.<br>Empezamos a contar los toques al botón de WhatsApp.<br>Revisamos con Google que el sitio no tenga alertas de seguridad.</td></tr>
<tr><td>Diciembre</td><td>Pedimos a Google que volviera a visitar las fichas que había dejado de mostrar. De las 12 que ampliamos, ya están 10.<br>Mejoramos el título y la descripción con que salen en Google los 11 artículos de mayo.<br>Preparamos el borrador del calendario agrícola 2027.</td></tr>
</table></div>
</section>

<section id="sigue">
<h2>Lo que vamos a trabajar</h2>
<div class="t"><table>
<tr><th>Cuándo</th><th>Qué</th><th>Para qué</th></tr>
<tr><td>Apenas lo validen</td><td>Publicar el calendario agrícola 2027</td><td>Es su artículo más visto y la gente ya empieza a buscar el del próximo año.</td></tr>
<tr><td>Enero</td><td>Corregir las 6 fichas con datos distintos</td><td>Que el sitio y la hoja técnica digan lo mismo.</td></tr>
<tr><td>Enero</td><td>Hacer que el sitio abra más rápido</td><td>Hoy cada página tarda alrededor de 2 segundos en empezar a responder.</td></tr>
<tr><td>Enero</td><td>Lograr que entren Zinc 10 % y Fulvic 90</td><td>Son las dos fichas ampliadas que Google aún no muestra.</td></tr>
<tr><td>21 de enero</td><td>Medir los títulos nuevos</td><td>Ver si más gente entra a los artículos y ajustar los que no mejoren.</td></tr>
<tr><td>Enero y febrero</td><td>Ampliar los artículos de mayo, empezando por cacao y banano</td><td>Tienen la mitad del contenido que los más recientes.</td></tr>
<tr><td>Febrero</td><td>Mejorar la invitación a escribir por WhatsApp y proponerles nuevos temas</td><td>Convertir más visitas en consultas. Ustedes aprueban los temas antes de que escribamos.</td></tr>
</table></div>
</section>

<section id="ustedes">
<h2>Lo que necesitamos de ustedes</h2>
<h3>1. Validar el calendario 2027</h3>
<ol>
<li><b>Papa:</b> ¿siembra grande en marzo y abril con cosecha en agosto y septiembre, y siembra chica en octubre y noviembre con cosecha en febrero y marzo? ¿Aplicación por la hoja a los 30 y 60 días, y boro cuando se forma el tubérculo?</li>
<li><b>Cacao, floración:</b> encontramos fechas distintas (abril a junio y octubre a diciembre, o junio-julio y septiembre-octubre). ¿Cuáles ven en campo?</li>
<li><b>Cacao, poda:</b> ¿julio es correcto para sus zonas?</li>
<li><b>Café, floración:</b> ¿de septiembre a noviembre?</li>
<li><b>Banano:</b> ¿aminoácidos por la hoja cada 15 días, de enero a abril?</li>
<li><b>Lluvias fuertes por El Niño:</b> ¿recomiendan dividir el abono en dosis más pequeñas y apoyarse más en la aplicación por la hoja?</li>
<li><b>Productos:</b> ¿cuáles quieren nombrar en cada etapa?</li>
</ol>
<h3>2. Confirmar qué dato es el correcto</h3>
<p>En estas 6 fichas, la tabla del sitio y la hoja técnica en PDF no dicen lo mismo.</p>
<div class="t"><table>
<tr><th>Producto</th><th>Dato</th><th>En el sitio</th><th>En la hoja técnica</th></tr>
<tr><td rowspan="2">Citozyme</td><td>AATC</td><td>2 %</td><td>7,5 %</td></tr>
<tr><td style="font-weight:400">Aminoácidos</td><td>2,5 %</td><td>32,7 % (proteína verdadera)</td></tr>
<tr><td rowspan="3">Setting</td><td>Nitrógeno y fósforo</td><td>9,75 % cada uno</td><td>9,5 % cada uno</td></tr>
<tr><td style="font-weight:400">Potasio</td><td>8,75 %</td><td>9,5 %</td></tr>
<tr><td style="font-weight:400">Aminoácidos</td><td>2,2 %</td><td>1 %</td></tr>
<tr><td rowspan="3">Calcio Magnesio</td><td>Calcio</td><td>20 %</td><td>18 %</td></tr>
<tr><td style="font-weight:400">Aminoácidos</td><td>0,6 %</td><td>1 %</td></tr>
<tr><td style="font-weight:400">Registro</td><td>220-F-AGR-CH</td><td>F-2026-3996</td></tr>
<tr><td>Boro 6 %</td><td>Además del boro</td><td>Carbohidratos 2 %</td><td>Aminoácidos 1 % y ácidos carboxílicos 5 %</td></tr>
<tr><td>Zinc 10 %</td><td>Zinc</td><td>10 %</td><td>12 %</td></tr>
<tr><td>Fulvic 90</td><td>Registro</td><td>234-F-AGR-CH</td><td>1254-F-AGR</td></tr>
</table></div>
<a class="boton" href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20le%20escribo%20por%20el%20informe%20de%20Bionext.">Responder por WhatsApp</a>
</section>
</main>
<footer><div class="c"><img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web"><span>Otavalo, Ecuador · diciembre de 2026</span><a href="logout.php">Salir</a></div></footer>
</body></html>
