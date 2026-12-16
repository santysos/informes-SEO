<?php
session_start();
if (empty($_SESSION['auth_gt_dic'])) {
    header('Location: login.php');
    exit;
}
$PROFORMA = '1-2-1343';

// Clics desde Google por mes (Search Console, www.globaltrading.asia)
$meses = [
  ['mar', 3, 174], ['abr', 21, 2521], ['may', 49, 4268], ['jun', 98, 7823],
  ['jul', 154, 14719], ['ago', 156, 14915], ['sep', 125, 14057], ['oct', 118, 12623],
  ['nov', 123, 10351], ['dic*', 32, 5806],
];
$maxClics = 160;

// Búsquedas en Bing, 24 semanas, 11 términos de maquinaria (GetKeywordStats)
$paises = [
  ['México', 14221], ['Perú', 4509], ['Chile', 3629], ['Colombia', 3471],
  ['Argentina', 1996], ['Ecuador', 1655], ['Guatemala', 948], ['Bolivia', 564],
  ['Rep. Dominicana', 528], ['Panamá', 507],
];
$maxPais = 14221;
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>Global Trading Asia — Resultados SEO 2026 y plan Maquinaria Pesada</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
html{scroll-behavior:smooth}
body{font-family:'Inter',sans-serif;background:#0a0f16;color:#cbd5e1}
h1,h2,h3,.num{font-family:'Outfit',sans-serif}
section{scroll-margin-top:78px}
.glass{background:rgba(17,24,39,.7);border:1px solid rgba(148,163,184,.1);border-radius:16px}
.eyebrow{font-size:11px;letter-spacing:.14em;text-transform:uppercase;font-weight:600}
.nav a.on{color:#fff;background:rgba(59,130,246,.18)}
table{border-collapse:collapse;width:100%}
th{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:#64748b;font-weight:600;text-align:left;padding:8px 10px;border-bottom:1px solid #1e293b}
td{padding:9px 10px;border-bottom:1px solid rgba(30,41,59,.6);font-size:14px}
td.r,th.r{text-align:right}
.bar{background:linear-gradient(to top,#2563eb,#60a5fa);border-radius:6px 6px 0 0}
.hbar{background:linear-gradient(to right,#d97706,#fbbf24);border-radius:0 6px 6px 0;height:14px}
</style>
</head>
<body>

<header class="max-w-4xl mx-auto px-5 pt-12 pb-8">
  <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-8 w-auto mb-5">
  <p class="eyebrow text-blue-400 mb-3">Informe y propuesta · Proforma <?= $PROFORMA ?></p>
  <h1 class="text-3xl md:text-4xl font-bold text-white leading-tight">Global Trading Asia: lo que logró el SEO en 2026 y cómo llevarlo a la maquinaria pesada en Latinoamérica</h1>
  <p class="mt-4 text-slate-400">Para Galo Salamea · 16 de diciembre de 2026 · Datos de Google Search Console y Google Analytics hasta el 14 de diciembre.</p>
  <a href="logout.php" class="inline-block mt-4 text-xs text-slate-500 hover:text-slate-300">Salir</a>
</header>

<nav class="nav sticky top-0 z-50 border-b border-slate-800/60 backdrop-blur-xl bg-[#0a0f16]/85">
  <div class="max-w-4xl mx-auto px-5">
    <div class="flex gap-1 overflow-x-auto py-3 text-[13px] font-medium">
      <a href="#resultados" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Resultados</a>
      <a href="#pendiente" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Lo que falta</a>
      <a href="#maquinaria" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Maquinaria</a>
      <a href="#plan" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Plan</a>
      <a href="#inversion" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Inversión</a>
      <a href="#datos" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/60 whitespace-nowrap transition">Para empezar</a>
    </div>
  </div>
</nav>

<main class="max-w-4xl mx-auto px-5 pb-16">

<!-- Resumen -->
<div class="grid md:grid-cols-3 gap-4 mt-8">
  <a href="#resultados" class="glass p-5 hover:border-blue-500/40 transition">
    <p class="eyebrow text-blue-400">2026</p>
    <p class="num text-3xl font-bold text-white mt-2">879 clics</p>
    <p class="text-sm text-slate-400 mt-1">desde Google, partiendo de cero en marzo</p>
  </a>
  <a href="#esc1" class="glass p-5 hover:border-amber-500/40 transition">
    <p class="eyebrow text-amber-400">Sección maquinaria</p>
    <p class="num text-3xl font-bold text-white mt-2">$680</p>
    <p class="text-sm text-slate-400 mt-1">+ IVA · pago único · 16 páginas</p>
  </a>
  <a href="#esc2" class="glass p-5 hover:border-amber-500/40 transition">
    <p class="eyebrow text-amber-400">Plan SEO 6 meses</p>
    <p class="num text-3xl font-bold text-white mt-2">$150<span class="text-lg text-slate-400">/mes</span></p>
    <p class="text-sm text-slate-400 mt-1">+ IVA · 120 artículos · o $600 en un pago</p>
  </a>
</div>

<!-- 1. Resultados -->
<section id="resultados" class="mt-16">
  <p class="eyebrow text-blue-400">1 · Resultados</p>
  <h2 class="text-2xl font-bold text-white mt-2">De un sitio que Google no podía leer a 150 clics al mes</h2>
  <p class="mt-3 text-slate-400">En marzo el sitio tenía 0 visitas desde Google: el servidor bloqueaba a Google. Lo desbloqueamos y publicamos 42 artículos. El primer clic llegó el 24 de marzo.</p>

  <div class="grid grid-cols-2 md:grid-cols-4 gap-3 mt-6">
    <div class="glass p-4"><p class="num text-2xl font-bold text-white">87.259</p><p class="text-xs text-slate-400 mt-1">veces que el sitio apareció en Google</p></div>
    <div class="glass p-4"><p class="num text-2xl font-bold text-white">469</p><p class="text-xs text-slate-400 mt-1">búsquedas en la primera página (119 en el top 3)</p></div>
    <div class="glass p-4"><p class="num text-2xl font-bold text-white">107</p><p class="text-xs text-slate-400 mt-1">clics al botón de WhatsApp medidos</p></div>
    <div class="glass p-4"><p class="num text-2xl font-bold text-white">91</p><p class="text-xs text-slate-400 mt-1">visitas enviadas por ChatGPT y otras IA</p></div>
  </div>

  <div class="glass p-5 mt-6">
    <p class="text-sm font-semibold text-white mb-4">Clics desde Google, por mes</p>
    <div class="flex items-end gap-2 h-44">
      <?php foreach ($meses as $m): $h = max(2, round($m[1] / $maxClics * 100)); ?>
      <div class="flex-1 flex flex-col items-center justify-end h-full">
        <span class="text-[11px] text-slate-300 mb-1"><?= $m[1] ?></span>
        <div class="bar w-full" style="height:<?= $h ?>%"></div>
      </div>
      <?php endforeach; ?>
    </div>
    <div class="flex gap-2 mt-2">
      <?php foreach ($meses as $m): ?><span class="flex-1 text-center text-[11px] text-slate-500"><?= $m[0] ?></span><?php endforeach; ?>
    </div>
    <p class="text-xs text-slate-500 mt-3">* Diciembre: del 1 al 14.</p>
  </div>

  <div class="glass p-5 mt-4 overflow-x-auto">
    <p class="text-sm font-semibold text-white mb-2">Los artículos que más visitas trajeron</p>
    <table>
      <thead><tr><th>Artículo</th><th class="r">Clics</th><th class="r">Posición</th></tr></thead>
      <tbody>
        <tr><td>Cuánto cuesta importar desde China a Ecuador</td><td class="r">127</td><td class="r">5,6</td></tr>
        <tr><td>Importar ropa y textiles de China</td><td class="r">112</td><td class="r">6,2</td></tr>
        <tr><td>Importar repuestos automotrices de China</td><td class="r">67</td><td class="r">8,3</td></tr>
        <tr><td>Regulaciones INEN para productos importados</td><td class="r">57</td><td class="r">6,7</td></tr>
        <tr><td>Importar tecnología y electrónicos</td><td class="r">50</td><td class="r">11,7</td></tr>
        <tr><td>Importar maquinaria industrial de China</td><td class="r">35</td><td class="r">6,3</td></tr>
        <tr><td>Importar materiales de construcción</td><td class="r">34</td><td class="r">5,8</td></tr>
        <tr><td class="text-slate-500">Ecuapass: cómo registrarse</td><td class="r text-slate-500">193</td><td class="r text-slate-500">8,8</td></tr>
      </tbody>
    </table>
  </div>

  <div class="grid md:grid-cols-2 gap-4 mt-4">
    <div class="glass p-5">
      <p class="eyebrow text-slate-500">Visitas totales al sitio</p>
      <p class="mt-2 text-white"><span class="num text-2xl font-bold">85</span> en marzo → <span class="num text-2xl font-bold">351</span> en julio</p>
      <p class="text-sm text-slate-400 mt-1">En octubre, 2 de cada 3 visitas llegaron desde Google.</p>
    </div>
    <div class="glass p-5">
      <p class="eyebrow text-slate-500">Frente a la meta de marzo</p>
      <p class="mt-2 text-sm text-slate-300">La meta era 800 visitas desde Google al mes con 100 artículos. Se publicaron 42 y se llegó a 206. El trabajo se detuvo antes de llegar.</p>
    </div>
  </div>
</section>

<!-- 2. Lo que falta -->
<section id="pendiente" class="mt-16">
  <p class="eyebrow text-blue-400">2 · Lo que falta</p>
  <h2 class="text-2xl font-bold text-white mt-2">El sitio dejó de crecer en agosto y no habla de maquinaria pesada</h2>
  <div class="grid md:grid-cols-2 gap-4 mt-6">
    <div class="glass p-5">
      <p class="num text-xl font-bold text-white">−31 %</p>
      <p class="text-sm text-slate-400 mt-1">de apariciones en Google entre agosto (14.915) y noviembre (10.351). No se publica nada desde el 23 de marzo, y sin artículos nuevos Google empieza a mostrar menos el sitio.</p>
    </div>
    <div class="glass p-5">
      <p class="num text-xl font-bold text-white">22 %</p>
      <p class="text-sm text-slate-400 mt-1">de los clics son de gente buscando entrar a Ecuapass. Traen visitas, pero quien busca eso casi nunca viene a comprar.</p>
    </div>
    <div class="glass p-5">
      <p class="num text-xl font-bold text-white">0 páginas</p>
      <p class="text-sm text-slate-400 mt-1">de maquinaria pesada. El único artículo de maquinaria es de máquinas para fábrica, y ninguna búsqueda de equipos pesados (excavadora, retroexcavadora, motoniveladora) trajo una visita en el año.</p>
    </div>
    <div class="glass p-5">
      <p class="num text-xl font-bold text-white">5 clics</p>
      <p class="text-sm text-slate-400 mt-1">desde México en los últimos 3 meses, con 912 apariciones. Colombia: 2 clics y 981 apariciones. Todo el sitio dice «a Ecuador», y quien busca desde otro país pasa de largo.</p>
    </div>
  </div>
</section>

<!-- 3. Maquinaria -->
<section id="maquinaria" class="mt-16">
  <p class="eyebrow text-amber-400">3 · La oportunidad</p>
  <h2 class="text-2xl font-bold text-white mt-2">México busca maquinaria pesada casi tanto como Perú, Chile, Colombia, Argentina y Ecuador juntos</h2>
  <p class="mt-3 text-slate-400">Cuántas veces se buscaron 11 términos de maquinaria (excavadora, retroexcavadora, motoniveladora, montacargas, marcas chinas…) en los últimos 6 meses.</p>

  <div class="glass p-5 mt-6">
    <?php foreach ($paises as $p): $w = max(1, round($p[1] / $maxPais * 100)); ?>
    <div class="flex items-center gap-3 py-1.5">
      <span class="w-32 text-sm text-slate-300 shrink-0"><?= $p[0] ?></span>
      <div class="flex-1"><div class="hbar" style="width:<?= $w ?>%"></div></div>
      <span class="w-16 text-right text-sm text-white num"><?= number_format($p[1], 0, ',', '.') ?></span>
    </div>
    <?php endforeach; ?>
    <p class="text-xs text-slate-500 mt-3">Fuente: herramienta de palabras clave de Bing (Microsoft). Google es varias veces más grande, pero no publica sus volúmenes sin una campaña pagada. Sirve para comparar países y equipos entre sí.</p>
  </div>

  <div class="glass p-5 mt-4 overflow-x-auto">
    <p class="text-sm font-semibold text-white mb-2">Qué equipo se busca más</p>
    <table>
      <thead><tr><th>Búsqueda</th><th class="r">Total</th><th class="r">México</th><th class="r">Perú</th><th class="r">Chile</th><th class="r">Colombia</th></tr></thead>
      <tbody>
        <tr><td>Retroexcavadora</td><td class="r">9.719</td><td class="r">3.946</td><td class="r">1.160</td><td class="r">1.317</td><td class="r">936</td></tr>
        <tr><td>Montacargas</td><td class="r">9.638</td><td class="r">5.534</td><td class="r">812</td><td class="r">306</td><td class="r">1.086</td></tr>
        <tr><td>Excavadora(s)</td><td class="r">5.581</td><td class="r">1.931</td><td class="r">887</td><td class="r">697</td><td class="r">478</td></tr>
        <tr><td>Motoniveladora</td><td class="r">2.788</td><td class="r">619</td><td class="r">552</td><td class="r">491</td><td class="r">314</td></tr>
        <tr><td>Maquinaria pesada</td><td class="r">2.035</td><td class="r">847</td><td class="r">416</td><td class="r">197</td><td class="r">276</td></tr>
        <tr><td>SANY · XCMG · LiuGong · Shantui</td><td class="r">2.741</td><td class="r">879</td><td class="r">379</td><td class="r">327</td><td class="r">343</td></tr>
        <tr><td>Rodillo compactador</td><td class="r">981</td><td class="r">355</td><td class="r">178</td><td class="r">277</td><td class="r">22</td></tr>
      </tbody>
    </table>
    <p class="text-xs text-slate-500 mt-3">Plantas de hormigón y de asfalto, trituradoras y minicargadoras tienen muy pocos datos en Bing. Se buscan menos, pero cada venta vale más: van igual en el plan.</p>
  </div>

  <div class="glass p-5 mt-4 border-amber-500/30">
    <p class="text-sm text-white font-semibold">Recomendación: una sección dentro de globaltrading.asia, no un sitio nuevo</p>
    <p class="text-sm text-slate-400 mt-2">globaltrading.asia ya aparece en Google 10.000 a 15.000 veces al mes. Un dominio nuevo empieza sin ese historial y tarda meses en ganarse la confianza de Google. La sección nueva hereda lo ganado.</p>
  </div>
</section>

<!-- 4. Plan -->
<section id="plan" class="mt-16">
  <p class="eyebrow text-amber-400">4 · El plan</p>
  <h2 class="text-2xl font-bold text-white mt-2">Primero las páginas que venden, después los artículos que las alimentan</h2>

  <div class="glass p-5 mt-6">
    <p class="eyebrow text-amber-400">Fase 1 · semanas 1 a 4</p>
    <p class="text-white font-semibold mt-1">Sección Maquinaria Pesada</p>
    <ul class="mt-3 space-y-1.5 text-sm text-slate-300 list-disc pl-5">
      <li><b class="text-white">Página principal</b> de maquinaria para construcción, minería y agricultura.</li>
      <li><b class="text-white">11 páginas por equipo:</b> excavadoras, retroexcavadoras, motoniveladoras, rodillos, minicargadoras, maquinaria de asfalto, trituradoras, plantas de hormigón, plantas de asfalto, tractores y montacargas.</li>
      <li><b class="text-white">4 páginas por país:</b> México, Perú, Chile y Colombia. Cómo llega la máquina, en cuánto tiempo y con qué papeles.</li>
      <li><b class="text-white">Formulario de cotización</b> (equipo, país, uso) y WhatsApp. Cada pedido queda medido en Google Analytics.</li>
      <li>El inicio y los datos de la empresa para Google dejan de decir solo «Ecuador» y nombran Latinoamérica.</li>
    </ul>
  </div>

  <div class="glass p-5 mt-4">
    <p class="eyebrow text-amber-400">Fase 2 · meses 1 a 6</p>
    <p class="text-white font-semibold mt-1">20 artículos al mes, uno por día hábil</p>
    <table class="mt-3">
      <tbody>
        <tr><td class="text-white font-semibold w-16">14/mes</td><td>Maquinaria: guías por equipo, marcas chinas comparadas, cuánto cuesta traer una máquina a cada país, repuestos, minería y agricultura.</td></tr>
        <tr><td class="text-white font-semibold">6/mes</td><td>Importación a Ecuador, para recuperar lo que ya funcionaba.</td></tr>
        <tr><td class="text-white font-semibold">Cada mes</td><td>Títulos nuevos en las páginas que aparecen mucho y reciben pocos clics, e informe con clics por país, cotizaciones y posiciones.</td></tr>
      </tbody>
    </table>
    <p class="text-xs text-slate-500 mt-3">Los datos de aduana y de impuestos de cada país salen de fuentes oficiales. Precios de máquinas, solo los que usted autorice.</p>
  </div>

  <div class="glass p-5 mt-4">
    <p class="text-sm text-white font-semibold">Qué esperar</p>
    <p class="text-sm text-slate-400 mt-2">Las primeras visitas de maquinaria deberían llegar entre el mes 2 y el 4. En 2026, los artículos tardaron unos 4 meses en llegar a su mejor nivel. No prometemos un número de cotizaciones: lo medimos y se lo mostramos cada mes.</p>
  </div>
</section>

<!-- 5. Inversión -->
<section id="inversion" class="mt-16">
  <p class="eyebrow text-amber-400">5 · Inversión · Proforma <?= $PROFORMA ?></p>
  <h2 class="text-2xl font-bold text-white mt-2">Dos partes que se contratan juntas</h2>

  <div class="grid md:grid-cols-2 gap-4 mt-6 items-stretch">
    <div id="esc1" class="glass p-6 flex flex-col" style="scroll-margin-top:78px">
      <p class="eyebrow text-amber-400">a · Pago único</p>
      <p class="text-white font-semibold mt-1">Sección Maquinaria Pesada</p>
      <p class="num text-4xl font-bold text-white mt-3">$680 <span class="text-base text-slate-400 font-medium">+ IVA</span></p>
      <ul class="mt-4 space-y-1.5 text-sm text-slate-300 flex-1">
        <li>✓ 16 páginas: principal, 11 equipos, 4 países</li>
        <li>✓ Formulario de cotización y WhatsApp medidos</li>
        <li>✓ Ajuste del inicio y de los datos para Google</li>
        <li>✓ Entrega en 4 semanas desde que recibimos sus datos</li>
      </ul>
      <p class="text-xs text-slate-500 mt-4">60 % al empezar ($408) y 40 % a la entrega ($272).</p>
    </div>
    <div id="esc2" class="glass p-6 flex flex-col" style="scroll-margin-top:78px">
      <p class="eyebrow text-amber-400">b · 6 meses</p>
      <p class="text-white font-semibold mt-1">Plan SEO Latinoamérica</p>
      <p class="num text-4xl font-bold text-white mt-3">$150 <span class="text-base text-slate-400 font-medium">/mes + IVA</span></p>
      <ul class="mt-4 space-y-1.5 text-sm text-slate-300 flex-1">
        <li>✓ 20 artículos al mes, 120 en total</li>
        <li>✓ Títulos y descripciones ajustados cada mes</li>
        <li>✓ Informe mensual de resultados</li>
        <li>✓ <b class="text-white">O $600 + IVA en un solo pago: se ahorra $300</b></li>
      </ul>
      <p class="text-xs text-slate-500 mt-4">Mensual: se paga al inicio de cada mes.</p>
    </div>
  </div>

  <div class="grid md:grid-cols-2 gap-4 mt-4">
    <div class="glass p-5">
      <p class="text-sm font-semibold text-white">Incluye</p>
      <ul class="mt-2 space-y-1 text-sm text-slate-400">
        <li>Redacción, diseño y publicación en su WordPress</li>
        <li>Fotos de las que usted entregue o de fábricas que lo autoricen</li>
        <li>Medición de cotizaciones y WhatsApp</li>
      </ul>
    </div>
    <div class="glass p-5">
      <p class="text-sm font-semibold text-white">No incluye</p>
      <ul class="mt-2 space-y-1 text-sm text-slate-400">
        <li>Publicidad pagada en Google o Meta</li>
        <li>Sitio en portugués (Brasil) o inglés</li>
        <li>Sesión de fotos o video de maquinaria</li>
      </ul>
    </div>
  </div>
</section>

<!-- 6. Para empezar -->
<section id="datos" class="mt-16">
  <p class="eyebrow text-amber-400">6 · Para empezar</p>
  <h2 class="text-2xl font-bold text-white mt-2">Lo que necesitamos de usted</h2>
  <p class="mt-3 text-slate-400">Sin estos datos las páginas quedan genéricas, y una página genérica de maquinaria no compite.</p>
  <div class="grid md:grid-cols-2 gap-x-6 gap-y-2 mt-5 text-sm text-slate-300">
    <p>1. Marcas y fábricas con las que trabaja</p>
    <p>2. ¿Máquinas nuevas, usadas o ambas?</p>
    <p>3. A qué países ya envió y dónde entrega: puerto o destino final</p>
    <p>4. Tiempos reales: fábrica → puerto → cliente</p>
    <p>5. Garantía, repuestos y servicio técnico en cada país</p>
    <p>6. Rangos de precio que se pueden publicar (o ninguno)</p>
    <p>7. Fotos de máquinas que ya despachó y 2 o 3 casos reales</p>
    <p>8. Qué WhatsApp y horario atienden a México y Sudamérica</p>
  </div>
</section>

<footer class="mt-20 pt-6 border-t border-slate-800">
  <p class="text-xs text-slate-500">Valores sin IVA. Proforma <?= $PROFORMA ?>, válida por 30 días. Fuentes: Google Search Console y Google Analytics de globaltrading.asia (1-ene al 14-dic-2026) y herramienta de palabras clave de Bing (junio a diciembre de 2026).</p>
  <div class="flex items-center gap-3 mt-3">
    <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-6 w-auto opacity-80">
    <p class="text-xs text-slate-500">Otavalo, Ecuador · diciembre de 2026 · <a href="pdf/proforma.pdf" class="text-blue-400 hover:underline">Descargar proforma (PDF)</a></p>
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
