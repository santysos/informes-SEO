<?php
session_start();
if (empty($_SESSION['auth_gt_dic'])) {
    header('Location: login.php');
    exit;
}
$PROFORMA = '1-2-1343';

// Personas que llegaron desde Google cada mes (Search Console, www.globaltrading.asia)
$meses = [
  ['mar', 3], ['abr', 21], ['may', 49], ['jun', 98], ['jul', 154],
  ['ago', 156], ['sep', 125], ['oct', 118], ['nov', 123],
];
$maxM = 160;

// Búsquedas de maquinaria por país, últimos 6 meses (Bing, 11 términos)
$paises = [
  ['México', 14221], ['Perú', 4509], ['Chile', 3629], ['Colombia', 3471],
  ['Argentina', 1996], ['Ecuador', 1655],
];
$maxP = 14221;
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>Global Trading Asia — Lo que logramos en Google y el siguiente paso</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
html{scroll-behavior:smooth}
body{font-family:'Inter',sans-serif;background:#0a0f16;color:#cbd5e1}
h1,h2,.num{font-family:'Outfit',sans-serif}
section{scroll-margin-top:78px}
.glass{background:rgba(17,24,39,.7);border:1px solid rgba(148,163,184,.1);border-radius:16px}
.eyebrow{font-size:11px;letter-spacing:.14em;text-transform:uppercase;font-weight:600}
.nav a.on{color:#fff;background:rgba(59,130,246,.18)}
.bar{background:linear-gradient(to top,#2563eb,#60a5fa);border-radius:6px 6px 0 0}
.hbar{background:linear-gradient(to right,#d97706,#fbbf24);border-radius:0 6px 6px 0;height:14px}
</style>
</head>
<body>

<header class="max-w-3xl mx-auto px-5 pt-12 pb-8">
  <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-8 w-auto mb-5">
  <p class="eyebrow text-blue-400 mb-3">Para Galo Salamea · 16 de diciembre de 2026</p>
  <h1 class="text-3xl md:text-4xl font-bold text-white leading-tight">Global Trading: lo que logramos en Google y el siguiente paso para vender maquinaria</h1>
  <a href="logout.php" class="inline-block mt-4 text-xs text-slate-500 hover:text-slate-300">Salir</a>
</header>

<nav class="nav sticky top-0 z-50 border-b border-slate-800/60 backdrop-blur-xl bg-[#0a0f16]/85">
  <div class="max-w-3xl mx-auto px-5">
    <div class="flex gap-1 overflow-x-auto py-3 text-[13px] font-medium">
      <a href="#logros" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Lo logrado</a>
      <a href="#falta" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Lo que falta</a>
      <a href="#propuesta" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Propuesta</a>
      <a href="#inversion" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Inversión</a>
    </div>
  </div>
</nav>

<main class="max-w-3xl mx-auto px-5 pb-16">

<!-- 1 -->
<section id="logros" class="mt-10">
  <p class="eyebrow text-blue-400">1 · Lo que ya logramos</p>
  <h2 class="text-2xl font-bold text-white mt-2">Con 40 artículos, su página empezó a recibir clientes desde Google</h2>
  <p class="mt-3 text-slate-300">Hicimos su página web. Además, como prueba, escribimos <b class="text-white">40 artículos</b> de los 120 que le propusimos, para que su página aparezca cuando alguien busca en Google.</p>

  <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 mt-6">
    <div class="glass p-5"><p class="num text-3xl font-bold text-white">0 → 150</p><p class="text-sm text-slate-400 mt-1">personas al mes llegan desde Google</p></div>
    <div class="glass p-5"><p class="num text-3xl font-bold text-white">87.000</p><p class="text-sm text-slate-400 mt-1">veces apareció su página en Google este año</p></div>
    <div class="glass p-5"><p class="num text-3xl font-bold text-white">107</p><p class="text-sm text-slate-400 mt-1">veces tocaron el botón de WhatsApp</p></div>
  </div>

  <div class="glass p-5 mt-4">
    <p class="text-sm font-semibold text-white mb-4">Personas que llegaron desde Google cada mes</p>
    <div class="flex items-end gap-2 h-40">
      <?php foreach ($meses as $m): $h = max(2, round($m[1] / $maxM * 100)); ?>
      <div class="flex-1 flex flex-col items-center justify-end h-full">
        <span class="text-[11px] text-slate-300 mb-1"><?= $m[1] ?></span>
        <div class="bar w-full" style="height:<?= $h ?>%"></div>
      </div>
      <?php endforeach; ?>
    </div>
    <div class="flex gap-2 mt-2">
      <?php foreach ($meses as $m): ?><span class="flex-1 text-center text-[11px] text-slate-500"><?= $m[0] ?></span><?php endforeach; ?>
    </div>
  </div>

  <p class="mt-4 text-slate-300">Usted nos contó que ya le escriben clientes desde la página. <b class="text-white">La prueba funcionó.</b></p>
</section>

<!-- 2 -->
<section id="falta" class="mt-16">
  <p class="eyebrow text-blue-400">2 · Lo que falta</p>
  <h2 class="text-2xl font-bold text-white mt-2">Le escriben por trámites, no por maquinaria</h2>
  <ul class="mt-5 space-y-3 text-slate-300">
    <li class="glass p-4">Los 40 artículos hablan de cómo importar a Ecuador. Por eso le escriben para <b class="text-white">trámites básicos</b>.</li>
    <li class="glass p-4">No hay nada sobre <b class="text-white">maquinaria pesada</b>, ni nada para <b class="text-white">México</b> u otros países.</li>
    <li class="glass p-4">Desde marzo no se escribe nada nuevo, y desde agosto Google muestra su página <b class="text-white">31 % menos</b>.</li>
    <li class="glass p-4"><b class="text-white">Gertex</b> tiene 58 máquinas, pero cada una solo muestra un código y una tabla, casi todo en inglés y sin botón de WhatsApp. Así, Google no la muestra a quien busca «excavadora» en México.</li>
  </ul>

  <div class="glass p-5 mt-6">
    <p class="text-sm font-semibold text-white">Dónde está la oportunidad</p>
    <p class="text-sm text-slate-400 mt-1 mb-4">Cuántas veces se buscó «excavadora», «retroexcavadora», «montacargas» y otras máquinas en los últimos 6 meses:</p>
    <?php foreach ($paises as $p): $w = max(1, round($p[1] / $maxP * 100)); ?>
    <div class="flex items-center gap-3 py-1.5">
      <span class="w-24 text-sm text-slate-300 shrink-0"><?= $p[0] ?></span>
      <div class="flex-1"><div class="hbar" style="width:<?= $w ?>%"></div></div>
      <span class="w-14 text-right text-sm text-white num"><?= number_format($p[1], 0, ',', '.') ?></span>
    </div>
    <?php endforeach; ?>
    <p class="text-sm text-slate-300 mt-4"><b class="text-white">México busca casi tanto como los otros cinco países juntos.</b></p>
    <p class="text-xs text-slate-500 mt-2">Datos del buscador Bing. Google es más grande, pero no publica estas cifras.</p>
  </div>
</section>

<!-- 3 -->
<section id="propuesta" class="mt-16">
  <p class="eyebrow text-amber-400">3 · Nuestra propuesta</p>
  <h2 class="text-2xl font-bold text-white mt-2">Que quien busca maquinaria en Latinoamérica lo encuentre a usted</h2>

  <div class="glass p-5 mt-6">
    <p class="eyebrow text-amber-400">Paso 1 · 4 semanas</p>
    <p class="text-white font-semibold mt-1 text-lg">Dejar lista la página de Gertex</p>
    <ul class="mt-3 space-y-1.5 text-slate-300 list-disc pl-5">
      <li>Cada una de las 58 máquinas con el nombre que la gente busca y una explicación clara en español.</li>
      <li>Toda la página en buen español, pensada para México y Sudamérica.</li>
      <li>Botón de WhatsApp en cada máquina para pedir cotización.</li>
      <li>Contar cuántas personas piden cotización cada mes.</li>
    </ul>
  </div>

  <div class="glass p-5 mt-4">
    <p class="eyebrow text-amber-400">Paso 2 · 6 meses</p>
    <p class="text-white font-semibold mt-1 text-lg">20 artículos al mes sobre maquinaria</p>
    <ul class="mt-3 space-y-1.5 text-slate-300 list-disc pl-5">
      <li>Respuestas a lo que la gente busca: qué excavadora conviene, cuánto cuesta traerla a México, Perú o Colombia, repuestos.</li>
      <li>Se publican en globaltrading.asia, que Google ya conoce, y cada artículo lleva a las máquinas de Gertex.</li>
      <li>Algunos siguen con importación a Ecuador, para no perder lo que ya funciona.</li>
      <li>Cada mes le enviamos un informe corto: cuántas personas llegaron y cuántas pidieron cotización.</li>
    </ul>
  </div>

  <p class="mt-4 text-slate-400 text-sm">Las primeras visitas de maquinaria deberían llegar entre el mes 2 y el mes 4. En 2026, los artículos tardaron unos 4 meses en dar su mejor resultado.</p>
</section>

<!-- 4 -->
<section id="inversion" class="mt-16">
  <p class="eyebrow text-amber-400">4 · Inversión · Proforma <?= $PROFORMA ?></p>
  <h2 class="text-2xl font-bold text-white mt-2">Valores más IVA</h2>

  <div class="grid md:grid-cols-2 gap-4 mt-6 items-stretch">
    <div class="glass p-6 flex flex-col">
      <p class="eyebrow text-amber-400">Paso 1 · un solo pago</p>
      <p class="text-white font-semibold mt-1">Página de Gertex lista</p>
      <p class="num text-4xl font-bold text-white mt-3">$680</p>
      <p class="text-sm text-slate-400 mt-3 flex-1">60 % al empezar ($408) y 40 % al entregar ($272).</p>
    </div>
    <div class="glass p-6 flex flex-col">
      <p class="eyebrow text-amber-400">Paso 2 · 6 meses</p>
      <p class="text-white font-semibold mt-1">120 artículos de maquinaria</p>
      <p class="num text-4xl font-bold text-white mt-3">$150<span class="text-lg text-slate-400 font-medium"> al mes</span></p>
      <p class="text-sm text-slate-400 mt-3 flex-1">O <b class="text-white">$600 en un solo pago: se ahorra $300.</b></p>
    </div>
  </div>
  <p class="text-xs text-slate-500 mt-3">No incluye publicidad pagada, fotos o videos nuevos de maquinaria, ni el plan de Wix de Gertex.</p>

  <div class="glass p-5 mt-6">
    <p class="text-sm font-semibold text-white">Para empezar, necesitamos de usted</p>
    <ul class="mt-2 space-y-1 text-sm text-slate-300 list-disc pl-5">
      <li>Acceso a la página de Gertex.</li>
      <li>A qué países envía, en cuánto tiempo llega la máquina y qué garantía tiene.</li>
      <li>Fotos de máquinas que ya vendió.</li>
      <li>El WhatsApp que atenderá a clientes de otros países.</li>
    </ul>
  </div>
</section>

<footer class="mt-16 pt-6 border-t border-slate-800">
  <div class="flex items-center gap-3">
    <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-6 w-auto opacity-80">
    <p class="text-xs text-slate-500">Otavalo, Ecuador · diciembre de 2026 · Válida por 30 días · <a href="pdf/proforma.pdf" class="text-blue-400 hover:underline">Descargar proforma (PDF)</a></p>
  </div>
</footer>
</main>

<script>
const secs=[...document.querySelectorAll('section')];
const links=new Map([...document.querySelectorAll('.nav a')].map(a=>[a.getAttribute('href').slice(1),a]));
const obs=new IntersectionObserver(es=>{
  const vis=es.filter(e=>e.isIntersecting).sort((a,b)=>a.boundingClientRect.top-b.boundingClientRect.top)[0];
  if(!vis) return;
  const a=links.get(vis.target.id);
  if(a){links.forEach(l=>l.classList.remove('on'));a.classList.add('on');}
},{rootMargin:'-78px 0px -55% 0px'});
secs.forEach(s=>obs.observe(s));
</script>
</body>
</html>
