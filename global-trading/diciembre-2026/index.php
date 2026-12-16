<?php
session_start();
if (empty($_SESSION['auth_gt_dic'])) {
    header('Location: login.php');
    exit;
}
$PROFORMA = '1-2-1343';

// Personas que llegaron desde Google cada mes (Search Console, www.globaltrading.asia)
$meses = [
  ['Mar', 3], ['Abr', 21], ['May', 49], ['Jun', 98], ['Jul', 154],
  ['Ago', 156], ['Sep', 125], ['Oct', 118], ['Nov', 123],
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
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{--ink:#13203a;--muted:#5b6473;--line:#dcd8cf;--bg:#f6f4ef;--acc:#d2452d}
html{scroll-behavior:smooth}
body{font-family:'Inter',sans-serif;background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased}
h1,h2,.num,.big{font-family:'Outfit',sans-serif}
section{scroll-margin-top:64px}
.label{font-size:11px;letter-spacing:.18em;text-transform:uppercase;font-weight:600;color:var(--acc)}
.muted{color:var(--muted)}
.rule{border-top:1px solid var(--line)}
.nav a{color:var(--muted)}
@media(max-width:480px){.nav .flex{gap:18px}}
.nav a.on{color:var(--ink);box-shadow:inset 0 -2px 0 var(--acc)}
.bar{background:var(--ink);border-radius:3px 3px 0 0}
.bar.hi{background:var(--acc)}
.hbar{background:var(--acc);height:6px;border-radius:3px}
.secnum{font-family:'Outfit',sans-serif;font-weight:300;font-size:64px;line-height:1;color:transparent;-webkit-text-stroke:1px #b9b3a6}
.timeline{position:relative;padding-left:34px}
.timeline:before{content:"";position:absolute;left:7px;top:8px;bottom:8px;width:1px;background:var(--line)}
.dot{position:absolute;left:0;top:6px;width:15px;height:15px;border-radius:50%;background:var(--bg);border:2px solid var(--acc)}
.hero-img{-webkit-mask-image:linear-gradient(to bottom,#000 85%,transparent);mask-image:linear-gradient(to bottom,#000 85%,transparent);aspect-ratio:1005/470;object-fit:cover;object-position:top}
</style>
</head>
<body>

<div style="background:#0f1b2d">
  <div class="max-w-5xl mx-auto px-6 py-4 flex items-center justify-between">
    <img src="img/logo-global.webp" alt="Global Trading Asia" class="h-10 w-auto">
    <div class="flex items-center gap-4">
      <a href="logout.php" class="text-xs text-slate-400 hover:text-white">Salir</a>
      <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-6 w-auto opacity-90">
    </div>
  </div>
</div>

<header class="max-w-5xl mx-auto px-6 pt-14">
  <p class="label">Para Galo Salamea · 16 de diciembre de 2026</p>
  <h1 class="mt-4 text-4xl md:text-6xl font-semibold leading-[1.05] tracking-tight max-w-4xl">Lo que logramos en Google, y el siguiente paso: <span style="color:var(--acc)">vender maquinaria en Latinoamérica.</span></h1>
</header>
<img src="img/flota-gertex.jpg" alt="Maquinaria Gertex" class="hero-img block w-full max-w-5xl mx-auto mt-4 px-6">

<nav class="nav sticky top-0 z-50 backdrop-blur-md" style="background:rgba(246,244,239,.9);border-bottom:1px solid var(--line)">
  <div class="max-w-5xl mx-auto px-6 flex gap-7 overflow-x-auto text-sm font-medium">
    <a href="#logros" class="py-4 whitespace-nowrap transition">Lo logrado</a>
    <a href="#falta" class="py-4 whitespace-nowrap transition">Lo que falta</a>
    <a href="#propuesta" class="py-4 whitespace-nowrap transition">Propuesta</a>
    <a href="#inversion" class="py-4 whitespace-nowrap transition">Inversión</a>
  </div>
</nav>

<main class="max-w-5xl mx-auto px-6">

<!-- 1 -->
<section id="logros" class="grid md:grid-cols-[140px_1fr] gap-6 py-20">
  <div class="secnum hidden md:block">01</div>
  <div>
    <p class="label">Lo que ya logramos</p>
    <h2 class="mt-3 text-3xl md:text-4xl font-semibold leading-tight">Con 40 artículos, su página empezó a recibir clientes desde Google.</h2>
    <p class="mt-5 text-lg muted max-w-2xl">Hicimos su página web. En ese momento no se contrató el plan de 6 meses para aparecer en Google. Aun así, escribimos <b style="color:var(--ink)">40 artículos de los 120 del plan, sin costo para usted</b>, para demostrarle que funciona.</p>

    <div class="grid grid-cols-1 sm:grid-cols-3 mt-12 rule">
      <div class="pt-6 sm:pr-6"><p class="big text-5xl font-semibold">0<span class="muted font-light"> → </span>150</p><p class="mt-2 muted">personas al mes llegan desde Google</p></div>
      <div class="pt-6 sm:px-6 sm:border-l" style="border-color:var(--line)"><p class="big text-5xl font-semibold">87.000</p><p class="mt-2 muted">veces apareció su página en Google este año</p></div>
      <div class="pt-6 sm:pl-6 sm:border-l" style="border-color:var(--line)"><p class="big text-5xl font-semibold">107</p><p class="mt-2 muted">veces tocaron el botón de WhatsApp</p></div>
    </div>

    <div class="mt-16">
      <p class="text-sm font-semibold">Personas que llegaron desde Google cada mes, 2026</p>
      <div class="flex items-end gap-3 h-48 mt-6" style="border-bottom:1px solid var(--ink)">
        <?php foreach ($meses as $m): $h = max(2, round($m[1] / $maxM * 100)); ?>
        <div class="flex-1 flex flex-col items-center justify-end h-full">
          <span class="text-xs muted mb-1"><?= $m[1] ?></span>
          <div class="bar w-full<?= $m[1] >= 150 ? ' hi' : '' ?>" style="height:<?= $h ?>%"></div>
        </div>
        <?php endforeach; ?>
      </div>
      <div class="flex gap-3 mt-2">
        <?php foreach ($meses as $m): ?><span class="flex-1 text-center text-xs muted"><?= $m[0] ?></span><?php endforeach; ?>
      </div>
    </div>

    <p class="mt-12 text-2xl md:text-3xl font-light leading-snug max-w-3xl" style="font-family:Outfit">Usted nos contó que ya le escriben clientes desde la página. <span class="font-semibold">La prueba funcionó.</span></p>
  </div>
</section>

<!-- 2 -->
<section id="falta" class="grid md:grid-cols-[140px_1fr] gap-6 py-20 rule">
  <div class="secnum hidden md:block">02</div>
  <div>
    <p class="label">Lo que falta</p>
    <h2 class="mt-3 text-3xl md:text-4xl font-semibold leading-tight">Hoy le escriben por trámites, no por maquinaria.</h2>

    <ol class="mt-10">
      <li class="grid grid-cols-[48px_1fr] py-5 rule"><span class="big text-xl" style="color:var(--acc)">1</span><p class="text-lg">Los 40 artículos hablan de cómo importar a Ecuador. Por eso le escriben para <b>trámites básicos</b>.</p></li>
      <li class="grid grid-cols-[48px_1fr] py-5 rule"><span class="big text-xl" style="color:var(--acc)">2</span><p class="text-lg">No hay nada sobre <b>maquinaria pesada</b>, ni nada para <b>México</b> u otros países.</p></li>
      <li class="grid grid-cols-[48px_1fr] py-5 rule"><span class="big text-xl" style="color:var(--acc)">3</span><p class="text-lg">Desde marzo no se escribe nada nuevo, y desde agosto Google muestra su página <b>31 % menos</b>.</p></li>
      <li class="grid grid-cols-[48px_1fr] py-5 rule" style="border-bottom:1px solid var(--line)"><span class="big text-xl" style="color:var(--acc)">4</span><p class="text-lg"><b>Gertex</b> tiene 58 máquinas, pero cada una solo muestra un código y una tabla, casi todo en inglés y sin botón de WhatsApp. Google no tiene cómo mostrarla a quien busca «excavadora» en México.</p></li>
    </ol>

    <div class="mt-16">
      <p class="label">La oportunidad</p>
      <p class="mt-3 text-2xl md:text-3xl font-semibold leading-tight" style="font-family:Outfit">México busca maquinaria casi tanto como los otros cinco países juntos.</p>
      <p class="mt-3 muted">Cuántas veces se buscó «excavadora», «retroexcavadora», «montacargas» y otras máquinas en los últimos 6 meses.</p>
      <div class="mt-8 space-y-4">
        <?php foreach ($paises as $p): $w = max(1, round($p[1] / $maxP * 100)); ?>
        <div class="grid grid-cols-[100px_1fr_70px] items-center gap-4">
          <span class="text-sm font-medium"><?= $p[0] ?></span>
          <div style="background:#e6e2d9;border-radius:3px"><div class="hbar" style="width:<?= $w ?>%"></div></div>
          <span class="text-right big font-semibold"><?= number_format($p[1], 0, ',', '.') ?></span>
        </div>
        <?php endforeach; ?>
      </div>
      <p class="text-xs muted mt-6">Datos del buscador Bing. Google es más grande, pero no publica estas cifras.</p>
    </div>
  </div>
</section>

<!-- 3 -->
<section id="propuesta" class="grid md:grid-cols-[140px_1fr] gap-6 py-20 rule">
  <div class="secnum hidden md:block">03</div>
  <div>
    <p class="label">Nuestra propuesta</p>
    <h2 class="mt-3 text-3xl md:text-4xl font-semibold leading-tight">Sus dos páginas trabajando para vender maquinaria.</h2>
    <p class="mt-5 text-lg muted max-w-2xl">globaltrading.asia ya es conocida por Google. Gertex tiene las máquinas. Las preparamos a las dos y luego les damos 6 meses de artículos.</p>

    <div class="timeline mt-12 space-y-14">
      <div class="relative">
        <span class="dot" style="left:-34px"></span>
        <p class="label">Paso 1 · 6 semanas</p>
        <p class="mt-2 text-2xl font-semibold" style="font-family:Outfit">Preparar las dos páginas</p>
        <div class="grid sm:grid-cols-2 gap-8 mt-5">
          <div>
            <p class="font-semibold">globaltrading.asia</p>
            <ul class="mt-2 space-y-2 muted">
              <li>— Una sección nueva de maquinaria pesada: construcción, minería y agricultura.</li>
              <li>— Una página por equipo: excavadoras, retroexcavadoras, motoniveladoras, rodillos, minicargadoras, asfalto, trituradoras, plantas de hormigón y de asfalto, tractores y montacargas.</li>
              <li>— Páginas para México, Perú, Chile y Colombia.</li>
              <li>— La página deja de hablar solo de Ecuador.</li>
            </ul>
          </div>
          <div>
            <p class="font-semibold">gertexequipment.com</p>
            <ul class="mt-2 space-y-2 muted">
              <li>— Toda la página en <b style="color:var(--ink)">español y en inglés</b>, bien escrita en los dos idiomas.</li>
              <li>— Las 58 máquinas con el nombre que la gente busca y una explicación clara.</li>
              <li>— Botón de WhatsApp en cada máquina para pedir cotización.</li>
              <li>— Contar cuántas personas piden cotización cada mes.</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="relative">
        <span class="dot" style="left:-34px"></span>
        <p class="label">Paso 2 · 6 meses</p>
        <p class="mt-2 text-2xl font-semibold" style="font-family:Outfit">Artículos de maquinaria en las dos páginas</p>
        <div class="grid sm:grid-cols-2 gap-8 mt-5">
          <div>
            <p class="font-semibold">globaltrading.asia · 20 al mes</p>
            <p class="mt-2 muted">Qué máquina conviene según la obra, cuánto cuesta traerla a cada país, repuestos. Cada artículo lleva a las máquinas de Gertex.</p>
          </div>
          <div>
            <p class="font-semibold">gertexequipment.com · 20 al mes</p>
            <p class="mt-2 muted">10 en español y 10 en inglés, sobre los modelos y sus usos, para que Gertex aparezca por sí sola en Google.</p>
          </div>
        </div>
        <p class="mt-6"><b>Cada mes le enviamos un informe</b> <span class="muted">de cómo avanzan las dos páginas en Google: cuántas personas llegaron, desde qué países, en qué búsquedas aparecen y cuántas pidieron cotización.</span></p>
      </div>
    </div>

    <p class="mt-12 muted max-w-2xl">Las primeras visitas de maquinaria deberían llegar entre el mes 2 y el mes 4. En 2026, los artículos tardaron unos 4 meses en dar su mejor resultado.</p>
  </div>
</section>

<!-- 4 -->
<section id="inversion" class="grid md:grid-cols-[140px_1fr] gap-6 py-20 rule">
  <div class="secnum hidden md:block">04</div>
  <div>
    <p class="label">Inversión · Proforma <?= $PROFORMA ?></p>
    <h2 class="mt-3 text-3xl md:text-4xl font-semibold leading-tight">Elija cómo quiere empezar.</h2>
    <p class="mt-4 text-lg muted">Cada opción incluye preparar la página, 6 meses de artículos y un informe cada mes. Se paga una sola vez, al empezar. Valores más IVA.</p>

    <div class="grid md:grid-cols-3 gap-8 mt-12">
      <div class="pt-6" style="border-top:2px solid var(--line)">
        <p class="label" style="color:var(--muted)">Opción 1</p>
        <p class="mt-2 text-xl font-semibold" style="font-family:Outfit">Solo globaltrading.asia</p>
        <p class="big text-5xl font-semibold mt-5">$790</p>
        <p class="text-sm mt-2"><span class="muted line-through">$880</span> · <span style="color:var(--acc)">se ahorra $90</span></p>
        <ul class="mt-6 space-y-2 text-[15px]">
          <li>✓ Página preparada para maquinaria</li>
          <li>✓ 120 artículos en 6 meses</li>
          <li>✓ Informe cada mes</li>
        </ul>
        <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20soy%20Galo%20Salamea%20de%20Global%20Trading.%20Apruebo%20la%20opci%C3%B3n%201%3A%20solo%20globaltrading.asia%20%28%24790%20%2B%20IVA%29." target="_blank" rel="noopener" class="mt-7 inline-flex items-center justify-center w-full rounded-full px-5 py-3 text-sm font-semibold transition " style="border:1.5px solid var(--ink);color:var(--ink)">Elegir esta opción</a>
      </div>
      <div class="pt-6" style="border-top:2px solid var(--line)">
        <p class="label" style="color:var(--muted)">Opción 2</p>
        <p class="mt-2 text-xl font-semibold" style="font-family:Outfit">Solo Gertex</p>
        <p class="big text-5xl font-semibold mt-5">$1.050</p>
        <p class="text-sm mt-2"><span class="muted line-through">$1.180</span> · <span style="color:var(--acc)">se ahorra $130</span></p>
        <ul class="mt-6 space-y-2 text-[15px]">
          <li>✓ Página en español e inglés</li>
          <li>✓ 120 artículos en 6 meses</li>
          <li>✓ Informe cada mes</li>
        </ul>
        <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20soy%20Galo%20Salamea%20de%20Global%20Trading.%20Apruebo%20la%20opci%C3%B3n%202%3A%20solo%20Gertex%20%28%241.050%20%2B%20IVA%29." target="_blank" rel="noopener" class="mt-7 inline-flex items-center justify-center w-full rounded-full px-5 py-3 text-sm font-semibold transition " style="border:1.5px solid var(--ink);color:var(--ink)">Elegir esta opción</a>
      </div>
      <div class="pt-6" style="border-top:4px solid var(--acc)">
        <p class="label">Opción 3 · Recomendada</p>
        <p class="mt-2 text-xl font-semibold" style="font-family:Outfit">Las dos páginas</p>
        <p class="big text-5xl font-semibold mt-5" style="color:var(--acc)">$1.790</p>
        <p class="text-sm mt-2"><span class="muted line-through">$2.060</span> · <b style="color:var(--acc)">se ahorra $270</b></p>
        <ul class="mt-6 space-y-2 text-[15px]">
          <li>✓ Todo lo de la opción 1</li>
          <li>✓ Todo lo de la opción 2</li>
          <li>✓ Un solo informe con las dos páginas</li>
        </ul>
        <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20soy%20Galo%20Salamea%20de%20Global%20Trading.%20Apruebo%20la%20opci%C3%B3n%203%3A%20las%20dos%20p%C3%A1ginas%20%28%241.790%20%2B%20IVA%29." target="_blank" rel="noopener" class="mt-7 inline-flex items-center justify-center w-full rounded-full px-5 py-3 text-sm font-semibold transition text-white" style="background:var(--acc)">Elegir esta opción</a>
      </div>
    </div>

    <div class="mt-16 pt-8 rule">
      <p class="text-lg font-semibold">¿Prefiere pagar por partes?</p>
      <div class="mt-4">
        <div class="grid grid-cols-[1fr_auto] gap-4 py-3 rule"><p>Preparar globaltrading.asia para maquinaria</p><p class="font-semibold">$280</p></div>
        <div class="grid grid-cols-[1fr_auto] gap-4 py-3 rule"><p>Preparar Gertex en español e inglés</p><p class="font-semibold">$580</p></div>
        <div class="grid grid-cols-[1fr_auto] gap-4 py-3 rule" style="border-bottom:1px solid var(--line)"><p>Artículos e informe, por cada página, durante 6 meses</p><p class="font-semibold">$150 al mes</p></div>
      </div>
      <p class="text-sm muted mt-4">No incluye publicidad pagada, fotos o videos nuevos de maquinaria, ni el plan de Wix de Gertex.</p>
    </div>

    <div class="mt-14 py-10 text-center rule" style="border-bottom:1px solid var(--line)">
      <p class="text-2xl md:text-3xl font-semibold" style="font-family:Outfit">¿Listo para empezar o tiene preguntas?</p>
      <p class="mt-3 muted">Escríbanos directamente a Santiago Oña, 099 917 4980.</p>
      <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20soy%20Galo%20Salamea%20de%20Global%20Trading.%20Revis%C3%A9%20la%20propuesta%20de%20maquinaria%20y%20quiero%20conversar." target="_blank" rel="noopener" class="mt-6 inline-flex items-center gap-2 rounded-full px-7 py-3.5 text-white font-semibold" style="background:#25d366">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3a.5.5 0 0 0 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3z"/></svg>
        Escribir por WhatsApp
      </a>
    </div>

    <div class="mt-14">
      <p class="text-lg font-semibold">Para empezar, necesitamos de usted</p>
      <div class="grid sm:grid-cols-2 gap-x-10 mt-4">
        <p class="py-3 rule">Acceso a la página de Gertex.</p>
        <p class="py-3 rule">Fotos de máquinas que ya vendió.</p>
        <p class="py-3 rule">A qué países envía, en cuánto tiempo llega la máquina y qué garantía tiene.</p>
        <p class="py-3 rule">El WhatsApp que atenderá a clientes de otros países.</p>
      </div>
    </div>
  </div>
</section>

</main>

<footer style="background:#0f1b2d" class="mt-10">
  <div class="max-w-5xl mx-auto px-6 py-8 flex flex-wrap items-center justify-between gap-4">
    <div class="flex items-center gap-3">
      <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-6 w-auto opacity-90">
      <p class="text-xs text-slate-400">Otavalo, Ecuador · diciembre de 2026 · Válida por 30 días</p>
    </div>
    <div class="flex flex-wrap gap-3"><a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20soy%20Galo%20Salamea%20de%20Global%20Trading.%20Revis%C3%A9%20la%20propuesta%20de%20maquinaria%20y%20quiero%20conversar." target="_blank" rel="noopener" class="text-sm font-semibold text-white rounded-full px-5 py-2" style="background:#25d366">WhatsApp 099 917 4980</a><a href="pdf/proforma.pdf" class="text-sm font-medium text-white border border-white/30 rounded-full px-5 py-2 hover:bg-white hover:text-[#0f1b2d] transition">Descargar proforma (PDF)</a></div>
  </div>
</footer>

<script>
const secs=[...document.querySelectorAll('section')];
const links=new Map([...document.querySelectorAll('.nav a')].map(a=>[a.getAttribute('href').slice(1),a]));
const obs=new IntersectionObserver(es=>{
  const vis=es.filter(e=>e.isIntersecting).sort((a,b)=>a.boundingClientRect.top-b.boundingClientRect.top)[0];
  if(!vis) return;
  const a=links.get(vis.target.id);
  if(a){links.forEach(l=>l.classList.remove('on'));a.classList.add('on');}
},{rootMargin:'-64px 0px -55% 0px'});
secs.forEach(s=>obs.observe(s));
</script>
</body>
</html>
