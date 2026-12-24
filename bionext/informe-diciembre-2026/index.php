<?php
session_start();
if (empty($_SESSION['auth_bionext_informe'])) { header('Location: login.php'); exit; }
$articulos = require __DIR__ . '/articulos.php';
$temas = require __DIR__ . '/temas.php';
$nTemas = array_sum(array_map('count', $temas));
$meses = ['2026-05' => 'Mayo', '2026-10' => 'Octubre', '2026-11' => 'Noviembre'];
// Google Search Console, solo Ecuador, semanas de lunes a domingo
$semanas = [
  ['28 sep', 27, 230], ['5 oct', 26, 157], ['12 oct', 31, 198], ['19 oct', 31, 216],
  ['26 oct', 40, 233], ['2 nov', 27, 217], ['9 nov', 31, 246], ['16 nov', 43, 718],
  ['23 nov', 31, 896], ['30 nov', 42, 852], ['7 dic', 57, 2024], ['14 dic', 61, 2111],
];
$num = fn($n) => number_format($n, 0, ',', '.');
$e = fn($s) => htmlspecialchars($s, ENT_QUOTES);
function barras($semanas, $col, $num) {
  $max = max(array_column($semanas, $col)); $u = count($semanas) - 1; $s = '<div class="barras">';
  foreach ($semanas as $i => $f) {
    $fija = $i === 0 || $i === $u ? ' fija' : '';
    $s .= "<div class=\"col$fija\" tabindex=\"0\" aria-label=\"Semana del {$f[0]}: {$num($f[$col])}\"><i style=\"height:" . round($f[$col] / $max * 100, 1) . "%\"><b>{$num($f[$col])}</b></i><span>{$f[0]}</span></div>";
  }
  return $s . '</div>';
}
// Preguntas: [título, pregunta, opciones]. La última opción siempre abre el campo de texto.
$calendario = [
  ['Papa', 'Siembra grande en marzo y abril, con cosecha en agosto y septiembre. Siembra chica en octubre y noviembre, con cosecha en febrero y marzo. Por la hoja a los 30 y 60 días, y boro cuando se forma el tubérculo.', ['Correcto', 'Hay que corregir']],
  ['Floración del cacao', 'Encontramos dos versiones. ¿Cuál ven en campo?', ['Abr-jun y oct-dic', 'Jun-jul y sep-oct', 'Otra']],
  ['Poda del cacao', 'En julio.', ['Correcto', 'Hay que corregir']],
  ['Floración del café', 'De septiembre a noviembre.', ['Correcto', 'Hay que corregir']],
  ['Banano', 'Aminoácidos por la hoja cada 15 días, de enero a abril.', ['Correcto', 'Hay que corregir']],
  ['Lluvias fuertes por El Niño', 'Dividir el abono en dosis más pequeñas y apoyarse más en la aplicación por la hoja.', ['Lo recomendamos', 'Hay que corregir']],
  ['Productos', '¿Qué productos quieren que nombremos en cada etapa?', []],
];
$fichas = [
  ['Citozyme', 'AATC', '2 %', '7,5 %'],
  ['Citozyme', 'Aminoácidos', '2,5 %', '32,7 % (proteína verdadera)'],
  ['Setting', 'Nitrógeno y fósforo', '9,75 % cada uno', '9,5 % cada uno'],
  ['Setting', 'Potasio', '8,75 %', '9,5 %'],
  ['Setting', 'Aminoácidos', '2,2 %', '1 %'],
  ['Calcio Magnesio', 'Calcio', '20 %', '18 %'],
  ['Calcio Magnesio', 'Aminoácidos', '0,6 %', '1 %'],
  ['Calcio Magnesio', 'Registro', '220-F-AGR-CH', 'F-2026-3996'],
  ['Boro 6 %', 'Además del boro', 'Carbohidratos 2 %', 'Aminoácidos 1 % y ácidos carboxílicos 5 %'],
  ['Zinc 10 %', 'Zinc', '10 %', '12 %'],
  ['Fulvic 90', 'Registro', '234-F-AGR-CH', '1254-F-AGR'],
];
$total = count($calendario) + count($fichas);
// GA4, whatsapp_click solo Ecuador, 5-nov a 23-dic-2026: 26 toques, 11 personas
$contactos = [
  ['13 dic', 'Pichincha', 'Catálogo de productos', 'Google'],
  ['3 dic', 'La Concordia', 'Distribuidores', 'Google'],
  ['30 nov', 'Cuenca', 'Asesoría técnica', 'ChatGPT'],
  ['27 nov', 'Babahoyo', 'Cinco páginas del catálogo', 'Google'],
  ['27 nov', 'Pichincha', 'Catálogo de productos', 'Google'],
  ['24 nov', 'Guayaquil', 'Inmunor', 'Google'],
  ['17 nov', 'Guayaquil', 'Contacto', 'Google'],
  ['17 nov', 'Quito', 'Contacto', 'Google'],
  ['15 nov', 'Tungurahua', 'Quelatos correctores', 'Google'],
  ['10 nov', 'Imbabura (2 personas)', 'Inmunor y Elicitores', 'Google'],
];
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Informe diciembre 2026 — Bionext</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--azul:#002856;--claro:#1A4A7A;--lima:#93D500;--tinta:#0A1628;--gris:#526070;--linea:#DCE3EB;--suave:#F3F6F9;--m:clamp(20px,4.5vw,88px)}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:70px}
body{margin:0;font:400 17px/1.55 Outfit,system-ui,sans-serif;color:var(--tinta);background:#fff}
.c{width:100%;padding-left:var(--m);padding-right:var(--m)}
p{margin:0 0 14px;max-width:66ch}a{color:var(--claro)}
h1,h2,h3{line-height:1.15;margin:0;text-wrap:balance;letter-spacing:-.01em}
h2{font-size:clamp(28px,3vw,42px);color:var(--azul);margin-bottom:12px}h3{font-size:21px;color:var(--azul)}
:focus-visible{outline:3px solid var(--lima);outline-offset:2px}
button{font:inherit;cursor:pointer}
header{background:var(--azul);color:#fff;padding-top:28px;padding-bottom:clamp(36px,4vw,64px)}
.logos{display:flex;justify-content:space-between;align-items:center;margin-bottom:clamp(36px,5vw,80px)}
.logos img{height:44px;width:auto;display:block}.logos img+img{height:30px}
.heroe{display:grid;grid-template-columns:1.25fr 1fr;gap:clamp(32px,6vw,120px);align-items:end}
h1{font-size:clamp(34px,4.6vw,70px);font-weight:700}
.heroe p{color:#D6E0EC;font-size:19px;margin:20px 0 0}.heroe .arr{margin:0 0 14px;color:#fff;font-weight:500}.heroe .pie{font-size:15px;margin-top:14px}.salto small{display:block;font-size:17px;font-weight:500;letter-spacing:0;line-height:1.3;color:#D6E0EC;margin-top:6px}
.salto{display:flex;align-items:baseline;gap:18px;font-weight:700;line-height:1;font-variant-numeric:tabular-nums}
.salto .a{font-size:clamp(40px,4vw,60px);color:#9DB4CE}.salto .f{font-size:clamp(28px,3vw,44px);color:#9DB4CE;font-weight:400}
.salto .d{font-size:clamp(84px,10vw,160px);color:var(--lima);letter-spacing:-.03em}
nav{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--linea);z-index:5}
nav .c{display:flex;gap:28px;overflow-x:auto;scrollbar-width:none}
nav a{white-space:nowrap;padding:16px 0 13px;border-bottom:3px solid transparent;color:var(--gris);text-decoration:none;font-size:16px;font-weight:500}
nav a:hover{color:var(--azul)}nav a.on{color:var(--azul);border-color:var(--lima)}
nav a:nth-last-child(2){margin-left:auto}nav a:nth-last-child(-n+2){color:var(--azul);font-weight:600}
section{padding-top:clamp(48px,5.5vw,92px);padding-bottom:clamp(48px,5.5vw,92px)}
section.s{background:var(--suave)}
.cifras{display:grid;grid-template-columns:repeat(4,1fr);margin:28px 0 12px;border-top:2px solid var(--azul)}
.cifras div{padding:20px 24px 8px 0}
.cifras b{display:block;font-size:clamp(34px,3.6vw,56px);line-height:1.1;color:var(--azul);font-variant-numeric:tabular-nums;letter-spacing:-.02em;white-space:nowrap}
.cifras span{display:block;font-weight:500}.cifras small{font-size:15px;color:var(--gris)}
.nota{font-size:15px;color:var(--gris)}
.g{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,4vw,80px);margin:44px 0 20px}
figure{margin:0;min-width:0}figcaption{font-weight:600;font-size:18px;margin-bottom:6px}
.barras{display:flex;height:290px;gap:2px;border-bottom:1px solid #B8C4D2;margin-bottom:34px;padding-top:34px}
.col{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;position:relative;height:100%;min-width:0}
.col i{display:block;position:relative;flex:none;font-style:normal;width:min(62%,44px);background:var(--claro);border-radius:4px 4px 0 0;min-height:3px;transition:background .15s}
.col b{position:absolute;bottom:calc(100% + 4px);left:50%;transform:translateX(-50%);font-size:16px;opacity:0;font-variant-numeric:tabular-nums}.col.fija b,.col:hover b,.col:focus b{opacity:1}
.col:hover i,.col:focus i{background:var(--azul)}
.col span{position:absolute;top:calc(100% + 7px);font-size:14px;color:var(--gris);white-space:nowrap}
.barras:hover .fija:not(:hover) b{opacity:.35}
details summary{cursor:pointer;font-weight:600;color:var(--claro);padding:6px 0}
table{border-collapse:collapse;width:100%;max-width:640px}th,td{text-align:left;padding:8px 12px 8px 0;border-bottom:1px solid var(--linea)}th{font-size:15px;color:var(--gris)}
.falta{display:grid;grid-template-columns:auto 1fr;gap:clamp(20px,3vw,48px);align-items:center;background:var(--suave);border-radius:14px;padding:clamp(22px,2.6vw,40px);margin-top:36px}
.falta b{font-size:clamp(44px,5vw,76px);line-height:1;color:var(--azul)}.falta p{margin:6px 0 0;max-width:80ch}
.cab{display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap;margin-bottom:22px}.cab p{margin:0}
.filtros{display:flex;gap:8px;flex-wrap:wrap}
.filtros button{border:1px solid #B8C4D2;background:#fff;color:var(--azul);border-radius:99px;padding:9px 17px;font-weight:500;font-size:16px}
.filtros button[aria-pressed=true]{background:var(--azul);border-color:var(--azul);color:#fff}
.arts{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,400px),1fr));column-gap:clamp(24px,3vw,56px)}
.arts li{border-top:1px solid #CCD6E0}.arts li[hidden]{display:none}
.arts a{display:grid;grid-template-columns:58px 1fr;gap:14px;padding:15px 0;text-decoration:none;color:var(--tinta);height:100%}
.arts b{font-size:28px;line-height:1.1;color:var(--azul);font-variant-numeric:tabular-nums}.arts b small{display:block;font-size:13px;font-weight:400;color:var(--gris);line-height:1.3}
.arts strong{font-weight:500;line-height:1.35;display:block}.arts a:hover strong{text-decoration:underline;color:var(--claro)}.arts em{font-style:normal;font-size:14px;color:var(--gris)}
.mas{margin-top:22px;border:1px solid var(--azul);background:none;color:var(--azul);border-radius:10px;padding:12px 22px;font-weight:600}.mas:hover{background:var(--azul);color:#fff}.mas[hidden]{display:none}
.tres{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(24px,3vw,56px);margin-top:32px}
.tres>div{border-top:3px solid var(--azul);padding-top:16px}
.tres ul{list-style:none;padding:0;margin:14px 0 0}.tres li{padding:11px 0;border-top:1px solid var(--linea)}.tres li:first-child{border:0;padding-top:0}
.tres li b{display:block;font-weight:600}.tres li span{color:var(--gris)}
.oscura{background:var(--azul);color:#fff}.oscura h2,.oscura h3{color:#fff}.oscura p{color:#D6E0EC}
.oscura .tres>div{border-color:var(--lima)}.oscura .tres li{border-color:#2B4C73}.oscura .tres li span{color:#C3D1E0}
form h3{margin:44px 0 4px;font-size:25px}form fieldset{border:0;margin:0;padding:0;min-width:0}
.pre{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,430px),1fr));gap:16px;margin-top:18px}
.q{background:#fff;border:1px solid var(--linea);border-radius:12px;padding:20px 22px;display:flex;flex-direction:column}
.q.ok{border-color:#7AB300;box-shadow:inset 4px 0 0 var(--lima)}
.q legend,.q .tt{font-weight:600;font-size:18px;color:var(--azul);float:left;width:100%;padding:0}.q p{margin:4px 0 14px;clear:both}
.dos{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,5vw,96px);align-items:start}
.oscura .cifras{grid-template-columns:1fr 1fr;border-color:var(--lima)}.oscura .cifras b{color:#fff}.oscura .cifras small,.oscura .nota{color:#C3D1E0}.oscura .cifras div{padding-bottom:14px}
.tabla{overflow-x:auto}.tabla h3{margin-bottom:10px}.oscura table{max-width:none}.oscura th{color:#C3D1E0}.oscura th,.oscura td{border-color:#2B4C73}.oscura td:first-child{white-space:nowrap}
.tres>div>p{margin-top:12px}.oscura .saludos li{color:#fff}.oscura .saludos span{display:block;font-size:15px}
.lista{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,520px),1fr));column-gap:clamp(24px,4vw,72px);margin-top:14px}
form fieldset.tema{display:grid;grid-template-columns:1fr auto;column-gap:18px;align-items:center;border-top:1px solid var(--linea);padding:13px 0}
.tema legend{float:left;grid-column:1;font-weight:500;line-height:1.35;padding:0}.tema small{grid-column:1;color:var(--gris);font-size:15px}.tema .sn{grid-column:2;grid-row:1/3;display:flex}
.sn label{position:relative}.sn input{position:absolute;inset:0;width:100%;height:100%;opacity:0;margin:0;cursor:pointer}
.sn span{display:block;min-width:54px;text-align:center;padding:10px 14px;border:1px solid #A9B7C6;font-weight:600;background:#fff}.sn label:first-child span{border-radius:9px 0 0 9px}.sn label:last-child span{border-radius:0 9px 9px 0;border-left:0}
.sn label:hover span{background:var(--suave)}.sn input:focus-visible+span{outline:3px solid var(--lima);outline-offset:2px}
.sn input[value="Sí"]:checked+span{background:#4C7600;border-color:#4C7600;color:#fff}.sn input[value="No"]:checked+span{background:var(--gris);color:#fff}
.tema:has(input[value="No"]:checked) legend{color:var(--gris);text-decoration:line-through}
#otros{font:inherit;width:100%;border:1px solid #A9B7C6;border-radius:9px;padding:12px 14px;margin-top:10px;resize:vertical}
.ancha{grid-column:1/-1}.prod{background:#fff;border:1px solid var(--linea);border-radius:12px;padding:20px 22px 8px}.prod h4{margin:0 0 4px;font-size:20px;color:var(--azul)}
.prod .q{border:0;border-top:1px solid var(--linea);border-radius:0;padding:14px 0 16px;display:block}.prod h4+.q{border-top:0}.prod .q legend{font-size:16px;color:var(--tinta);margin-bottom:8px}.prod .q .ops{clear:both}.prod .q.ok{box-shadow:none}.prod .q.ok legend::after{content:" ✓";color:#4C7600}
.ops{display:flex;flex-wrap:wrap;gap:8px;margin-top:auto}
.ops label{position:relative;cursor:pointer}.ops input{position:absolute;opacity:0;inset:0;width:100%;height:100%;cursor:pointer;margin:0}
.ops span{display:block;border:1px solid #A9B7C6;border-radius:9px;padding:10px 15px;font-weight:500;background:#fff;line-height:1.3}
.ops span small{display:block;font-size:13px;color:var(--gris);font-weight:400}
.ops label:hover span{border-color:var(--claro)}.ops input:checked+span{background:var(--azul);border-color:var(--azul);color:#fff}.ops input:checked+span small{color:#D6E0EC}
.ops input:focus-visible+span{outline:3px solid var(--lima);outline-offset:2px}
.q textarea{font:inherit;width:100%;margin-top:10px;border:1px solid #A9B7C6;border-radius:9px;padding:10px 12px;min-height:50px;resize:vertical;color:var(--tinta)}
.q textarea[hidden]{display:none}
.envio{position:sticky;bottom:0;background:#fff;border-top:1px solid var(--linea);padding-top:14px;padding-bottom:14px;display:flex;align-items:center;gap:24px;z-index:4}
.envio progress{flex:1;height:8px;appearance:none;border:0;min-width:40px}.envio progress::-webkit-progress-bar{background:var(--linea);border-radius:9px}.envio progress::-webkit-progress-value{background:#7AB300;border-radius:9px}.envio progress::-moz-progress-bar{background:#7AB300}
.boton{background:var(--lima);color:var(--azul);font-weight:700;border:0;padding:14px 24px;border-radius:10px;white-space:nowrap}.boton:hover{background:#A6E617}.boton:disabled{background:var(--linea);color:var(--gris);cursor:not-allowed}
footer{background:var(--azul);color:#D6E0EC;padding-top:26px;padding-bottom:26px;font-size:15px}footer .c{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}footer img{height:26px}footer a{color:#fff}
@media(max-width:980px){.heroe,.g,.dos{grid-template-columns:1fr}.tres{grid-template-columns:1fr}.cifras{grid-template-columns:1fr 1fr}nav a:nth-last-child(2){margin-left:0}}
@media(max-width:640px){body{font-size:16px}.logos img{height:34px}.logos img+img{height:22px}.barras{height:220px}.col:nth-child(3n+2) span,.col:nth-child(3n) span{display:none}.col b{font-size:14px}.cifras div{padding-right:12px}.falta{grid-template-columns:1fr}.envio{gap:12px;flex-wrap:wrap}.envio progress{order:3;flex-basis:100%}.envio #cuenta{flex:1}.boton{padding:12px 16px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
</style>
</head>
<body>
<header class="c">
  <div class="logos"><img src="assets/logo-bionext.png" alt="Bionext"><img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web"></div>
  <div class="heroe">
    <div><h1>Más agricultores están encontrando a Bionext en Google</h1><p>Informe de avance al 24 de diciembre de 2026.</p></div>
    <div><p class="arr">Visitas por semana desde Google, Ecuador</p><div class="salto"><span class="a">30<small>octubre</small></span><span class="f" aria-label="a">→</span><span class="d">60<small>diciembre</small></span></div><p class="pie">Cifras aproximadas. Diciembre: promedio de las semanas del 7 y del 14.</p></div>
  </div>
</header>
<nav aria-label="Secciones"><div class="c"><a href="#resultado">Resultado</a><a href="#contactos">Contactos</a><a href="#articulos">Artículos</a><a href="#hecho">Lo trabajado</a><a href="#sigue">Lo que sigue</a><a href="#temas">Elegir artículos</a><a href="#ustedes">Confirmar datos</a></div></nav>
<main>

<section id="resultado" class="c">
<h2>Resultado</h2>
<div class="cifras">
  <div><b>31</b><span>artículos publicados</span><small>Todos los que se crearon</small></div>
  <div><b>111 de 118</b><span>páginas en Google</span><small>El 20 de noviembre: 36 de 96</small></div>
  <div><b>252</b><span>visitas desde Google</span><small>Antes: 168</small></div>
  <div><b>10.046</b><span>veces que apareció en Google</span><small>Antes: 3.059</small></div>
</div>
<p class="nota">Visitas y apariciones: 4 semanas, del 24 de noviembre al 21 de diciembre, todos los países. Antes: del 23 de octubre al 19 de noviembre.</p>
<div class="g">
  <figure><figcaption>Visitas desde Google por semana, Ecuador</figcaption><?= barras($semanas, 1, $num) ?></figure>
  <figure><figcaption>Veces que apareció en Google por semana, Ecuador</figcaption><?= barras($semanas, 2, $num) ?></figure>
</div>
<details><summary>Ver los números semana por semana</summary><table><tr><th>Semana del</th><th>Visitas</th><th>Apariciones</th></tr><?php foreach ($semanas as $f): ?><tr><td><?= $f[0] ?></td><td><?= $f[1] ?></td><td><?= $num($f[2]) ?></td></tr><?php endforeach; ?></table></details>
</section>

<section id="contactos" class="c oscura">
<div class="dos"><div>
<h2>Ahora sabemos cuántas personas los contactan desde la web</h2>
<p>El sitio nuevo cuenta cada toque al botón de WhatsApp desde el 5 de noviembre. También registra desde qué ciudad o provincia, en qué página y cómo llegó la persona. Antes no se medía.</p>
<div class="cifras"><div><b>11</b><span>personas tocaron WhatsApp</span><small>26 toques en total</small></div><div><b>40</b><span>descargaron hojas técnicas</span><small>65 descargas</small></div><div><b>2</b><span>tocaron el teléfono</span></div><div><b>0</b><span>formularios enviados</span></div></div>
<p class="nota">Solo Ecuador, del 5 de noviembre al 23 de diciembre. Todavía son pocos: con más visitas llegando, el siguiente paso es que más personas escriban.</p>
</div>
<div class="tabla"><h3>Desde dónde tocaron WhatsApp</h3><table><tr><th>Fecha</th><th>Desde</th><th>Página</th><th>Llegó por</th></tr><?php foreach ($contactos as $k): ?><tr><td><?= $k[0] ?></td><td><?= $e($k[1]) ?></td><td><?= $e($k[2]) ?></td><td><?= $k[3] ?></td></tr><?php endforeach; ?></table></div></div>
<div class="tres">
<div><h3>Cómo reconocerlos en su WhatsApp</h3><p>El mensaje llega ya escrito y dice de dónde viene:</p><ul class="saludos"><li>«Hola Bionext, me interesa cotizar el producto INMUNOR»<span>Desde un producto</span></li><li>«Hola Bionext, leí un artículo del blog y necesito asesoría técnica»<span>Desde un artículo</span></li><li>«Hola Bionext, me interesa obtener información»<span>Desde el resto del sitio</span></li></ul></div>
<div><h3>Lo que solo ustedes ven</h3><p>El nombre y el número de cada persona llegan a su WhatsApp, y los formularios a ventas1@bionext.com.ec. Nosotros no vemos sus conversaciones. Un toque tampoco asegura que la persona haya enviado el mensaje.</p></div>
<div><h3>Lo que les proponemos</h3><p>Anoten cuántos de esos mensajes reciben y cuántos terminan en venta, y nos lo pasan una vez al mes. Así sabremos qué productos y artículos traen clientes, no solo visitas.</p></div>
</div>
</section>

<section id="articulos" class="c s">
<div class="cab"><div><h2>31 artículos creados, 31 publicados</h2><p>11 de mayo y 20 que ustedes eligieron de los primeros 30 temas. Trajeron 79 visitas en 4 semanas; antes, 6.</p></div>
<div class="filtros" role="group" aria-label="Filtrar por mes"><button type="button" data-m="" aria-pressed="true">Más visitados</button><?php foreach ($meses as $k => $n): ?><button type="button" data-m="<?= $k ?>" aria-pressed="false"><?= $n ?> (<?= count(array_filter($articulos, fn($a) => $a[0] === $k)) ?>)</button><?php endforeach; ?></div></div>
<ul class="arts"><?php foreach ($articulos as $k => $a): ?><li<?= $k > 8 ? ' hidden' : '' ?> data-m="<?= $a[0] ?>"><a href="<?= $e($a[2]) ?>" target="_blank" rel="noopener"><b><?= $a[3] ?><small><?= $a[3] === 1 ? 'visita' : 'visitas' ?></small></b><span><strong><?= $e($a[1]) ?></strong><em><?= $meses[$a[0]] ?> · <?= $a[4] ? 'apareció ' . $num($a[4]) . ' veces' : 'aún sin apariciones' ?></em></span></a></li><?php endforeach; ?></ul>
<button type="button" class="mas">Ver los 31 artículos</button>
</section>

<section id="hecho" class="c">
<h2>Lo trabajado</h2>
<p>En mayo el sitio anterior se llenó de páginas falsas de apuestas creadas por terceros. Bionext pasó de aparecer unas 4.000 veces al mes en Google a 338 en junio. Desde entonces el trabajo fue recuperar ese espacio.</p>
<div class="tres">
<div><h3>Octubre</h3><ul><li>Pusimos en línea el sitio nuevo, limpio y sin las páginas falsas.</li><li>Empezamos a publicar el plan editorial.</li></ul></div>
<div><h3>Noviembre</h3><ul><li>Completamos los 20 artículos que ustedes eligieron.</li><li>Ampliamos 12 fichas de producto con usos, dosis, mezclas y preguntas frecuentes.</li><li>Recuperamos 27 enlaces antiguos de hojas técnicas y 2 de categorías que daban error.</li><li>Empezamos a contar los toques al botón de WhatsApp.</li><li>Revisamos con Google que el sitio no tenga alertas de seguridad.</li></ul></div>
<div><h3>Diciembre</h3><ul><li>Pedimos a Google que volviera a visitar las fichas que había dejado de mostrar. De las 12 que ampliamos, ya están 10.</li><li>Mejoramos el título y la descripción con que salen en Google los 11 artículos de mayo.</li><li>Preparamos el borrador del calendario agrícola 2027.</li></ul></div>
</div>
</section>

<section id="sigue" class="c oscura">
<h2>Lo que vamos a trabajar</h2>
<div class="tres">
<div><h3>Apenas nos respondan</h3><ul><li><b>Escribir los artículos que elijan</b><span>Se publican de forma espaciada, no todos el mismo día.</span></li><li><b>Publicar el calendario agrícola 2027</b><span>Es su artículo más visto y la gente ya empieza a buscar el del próximo año.</span></li><li><b>Corregir 6 fichas de producto</b><span>Para que el sitio y la hoja técnica digan lo mismo.</span></li></ul></div>
<div><h3>Enero</h3><ul><li><b>Hacer que el sitio abra más rápido</b><span>Hoy cada página tarda alrededor de 2 segundos en empezar a responder.</span></li><li><b>Lograr que entren Zinc 10 % y Fulvic 90</b><span>Son las dos fichas ampliadas que Google aún no muestra.</span></li><li><b>Probar los formularios de contacto</b><span>No hay ninguno registrado; queremos confirmar que llegan bien a su correo.</span></li><li><b>Medir los títulos nuevos, el 21 de enero</b><span>Y ajustar los que no mejoren.</span></li></ul></div>
<div><h3>Hasta febrero</h3><ul><li><b>Ampliar los artículos de mayo</b><span>Empezamos por cacao y banano. Tienen la mitad del contenido que los más recientes.</span></li><li><b>Mejorar la invitación a escribir por WhatsApp</b><span>Y que todos los mensajes lleguen con el saludo que dice de dónde vienen.</span></li></ul></div>
</div>
</section>

<form id="f">
<section id="temas" class="c">
<div class="cab"><div><h2>Elijan los próximos artículos</h2><p>Su plan de SEO es de 6 meses y ustedes deciden qué se escribe. Del primer grupo de 30 temas eligieron 20, y ya están publicados. Este es el segundo grupo: marquen «Sí» en los que quieren y «No» en los que no.</p></div>
<div class="filtros"><button type="button" id="todos">Marcar todos «Sí»</button><button type="button" id="limpiar">Borrar selección</button></div></div>
<p class="nota">El número indica cuántas veces apareció Bionext en Google con ese tema en el último año, en Ecuador.</p>
<?php $k = 0; foreach ($temas as $grupo => $lista): ?>
<h3><?= $e($grupo) ?></h3>
<div class="lista"><?php foreach ($lista as $t): $k++; ?>
<fieldset class="tema" data-n="<?= $k ?>" data-t="<?= $e($t[0]) ?>"><legend><?= $k ?>. <?= $e($t[0]) ?></legend><small><?= $e(implode(' · ', array_filter([$t[1] ? 'Apareció ' . $num($t[1]) . ' veces' : '', $t[2]]))) ?></small>
<div class="sn"><label><input type="radio" name="t<?= $k ?>" value="Sí"><span>Sí</span></label><label><input type="radio" name="t<?= $k ?>" value="No"><span>No</span></label></div></fieldset><?php endforeach; ?></div>
<?php endforeach; ?>
<h3><label for="otros">¿Falta algún tema?</label></h3>
<textarea id="otros" name="otros" rows="3" placeholder="Por ejemplo: un producto que quieran vender más o una pregunta que sus clientes repiten"></textarea>
</section>

<section id="ustedes" class="c s">
<h2>Datos por confirmar</h2>
<p>Marquen sus respuestas y toquen «Enviar por WhatsApp»: llegan junto con los artículos que eligieron. Pueden responder solo una parte y seguir después desde el mismo equipo.</p>
<h3>Calendario agrícola 2027</h3>
<div class="pre"><?php foreach ($calendario as $i => $q): $n = "c$i"; ?>
<fieldset class="q<?= $q[2] ? '' : ' ancha' ?>" data-t="<?= $e($q[0]) ?>"><legend><?= $e($q[0]) ?></legend><p><?= $e($q[1]) ?></p>
<?php if ($q[2]): ?><div class="ops"><?php foreach ($q[2] as $j => $o): ?><label><input type="radio" name="<?= $n ?>" value="<?= $e($o) ?>"<?= $j === count($q[2]) - 1 ? ' data-otra' : '' ?>><span><?= $e($o) ?></span></label><?php endforeach; ?></div><?php endif; ?>
<textarea name="<?= $n ?>t" rows="2" aria-label="<?= $e($q[0]) ?>: escriba su respuesta" placeholder="<?= $q[2] ? '¿Qué cambiamos?' : 'Por ejemplo: Calcio 21 en la formación del fruto' ?>"<?= $q[2] ? ' hidden' : '' ?>></textarea></fieldset>
<?php endforeach; ?></div>
<h3>¿Qué dato es el correcto?</h3>
<p>En estos 6 productos, la tabla del sitio y la hoja técnica en PDF no dicen lo mismo.</p>
<div class="pre"><?php $grupos = []; foreach ($fichas as $i => $q) $grupos[$q[0]][$i] = $q; foreach ($grupos as $prod => $filas): ?>
<div class="prod"><h4><?= $e($prod) ?></h4><?php foreach ($filas as $i => $q): $n = "d$i"; ?>
<fieldset class="q" data-t="<?= $e("$prod, $q[1]") ?>"><legend><?= $e($q[1]) ?></legend>
<div class="ops"><label><input type="radio" name="<?= $n ?>" value="<?= $e($q[2]) ?> (sitio)"><span><small>En el sitio</small><?= $e($q[2]) ?></span></label><label><input type="radio" name="<?= $n ?>" value="<?= $e($q[3]) ?> (hoja técnica)"><span><small>En la hoja técnica</small><?= $e($q[3]) ?></span></label><label><input type="radio" name="<?= $n ?>" value="Otro dato" data-otra><span><small>Ninguno</small>Otro dato</span></label></div>
<textarea name="<?= $n ?>t" rows="1" aria-label="<?= $e("$prod, $q[1]") ?>: dato correcto" placeholder="Escriba el dato correcto" hidden></textarea></fieldset><?php endforeach; ?></div>
<?php endforeach; ?></div>
</section>
<div class="envio c"><span id="cuenta" aria-live="polite"></span><progress id="prog" max="<?= $total + $nTemas ?>" value="0" aria-label="Avance"></progress><button class="boton" type="submit" disabled>Enviar por WhatsApp</button></div>
</form>
</main>
<footer><div class="c"><img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web"><span>Otavalo, Ecuador · diciembre de 2026</span><a href="logout.php">Salir</a></div></footer>
<script>
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
// Menú: sección visible
const enlaces=$$('nav a');
const marcar=()=>{let id='';$$('main section').forEach(s=>{if(s.getBoundingClientRect().top<140)id=s.id});enlaces.forEach(a=>{const on=a.hash==='#'+id;a.classList.toggle('on',on);on?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')})};
addEventListener('scroll',marcar,{passive:true});marcar();
// Filtro de artículos
const mas=document.querySelector('.mas'),lis=$$('.arts li');
$$('.filtros button').forEach(b=>b.onclick=()=>{$$('.filtros button').forEach(x=>x.setAttribute('aria-pressed',x===b));const m=b.dataset.m;lis.forEach((l,i)=>l.hidden=m?l.dataset.m!==m:i>8);mas.hidden=!!m});
mas.onclick=()=>{lis.forEach(l=>l.hidden=false);mas.hidden=true;lis[9].querySelector('a').focus({preventScroll:true})};
// Respuestas
const f=document.getElementById('f'),K='bionext-informe-2026-12';
const leer=q=>{const r=q.querySelector('input:checked'),t=q.querySelector('textarea'),x=t.value.trim();if(!q.querySelector('input'))return x;if(!r)return'';return 'otra' in r.dataset?(x?r.value+': '+x:''):r.value};
const pintar=()=>{let n=0;$$('.q',f).forEach(q=>{const r=q.querySelector('input:checked');if(q.querySelector('input'))q.querySelector('textarea').hidden=!(r&&'otra' in r.dataset);const ok=!!leer(q);q.classList.toggle('ok',ok);n+=ok});
const m=$$('.tema input:checked',f).length;document.getElementById('cuenta').textContent='Artículos: '+m+' de <?= $nTemas ?> · Datos: '+n+' de <?= $total ?>';document.getElementById('prog').value=n+m;f.querySelector('.boton').disabled=!(n+m||f.elements.otros.value.trim())};
const guardar=()=>{pintar();try{localStorage.setItem(K,JSON.stringify(Object.fromEntries(new FormData(f))))}catch(e){}};
document.getElementById('todos').onclick=()=>{$$('.tema input[value="Sí"]',f).forEach(x=>x.checked=true);guardar()};
document.getElementById('limpiar').onclick=()=>{$$('.tema input',f).forEach(x=>x.checked=false);guardar()};
try{const g=JSON.parse(localStorage.getItem(K)||'{}');for(const[k,v]of Object.entries(g)){const c=f.elements[k];if(c)c.value=v}}catch(e){}
pintar();
f.addEventListener('input',guardar);
f.addEventListener('change',e=>{if(e.target.dataset&&'otra' in e.target.dataset)e.target.closest('.q').querySelector('textarea').focus()});
const mensaje=()=>{const T=v=>$$('.tema',f).filter(x=>x.querySelector('input[value="'+v+'"]:checked')),si=T('Sí'),no=T('No'),o=f.elements.otros.value.trim(),l=$$('.q',f).map(q=>[q.dataset.t,leer(q)]).filter(x=>x[1]),p=['Hola Santiago, estas son las respuestas de Bionext.'];
if(si.length)p.push('*Artículos que SÍ ('+si.length+'):*\n'+si.map(x=>x.dataset.n+'. '+x.dataset.t).join('\n'));
if(no.length)p.push('*Artículos que NO ('+no.length+'):* '+no.map(x=>x.dataset.n).join(', '));
if(o)p.push('*Otros temas:* '+o);
if(l.length)p.push('*Datos:*\n'+l.map(x=>'• '+x[0]+': '+x[1]).join('\n'));return p.join('\n\n')};
f.addEventListener('submit',e=>{e.preventDefault();window.open('https://wa.me/593999174980?text='+encodeURIComponent(mensaje()),'_blank','noopener')});
</script>
</body></html>
