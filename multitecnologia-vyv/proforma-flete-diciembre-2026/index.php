<?php
session_start();
if (empty($_SESSION['auth_vyv_flete'])) {
    header('Location: login.php');
    exit;
}
$PROFORMA = '1-2-1344';
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>Flete automático de Servientrega &mdash; Multitecnología VYV</title>
<script src="https://cdn.tailwindcss.com"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  html{scroll-behavior:smooth}
  body{font-family:'Sora',system-ui,sans-serif;background:#0a0f1a;color:#e8edf5}
  .mono{font-family:'JetBrains Mono',monospace}
  .anc{scroll-margin-top:5.5rem}
  .card{background:#0e1626;border:1px solid #1b2740;border-radius:12px}
  .navlink{transition:color .15s} .navlink:hover{color:#e94560}
  .navlink.on{color:#e94560}
</style>
</head>
<body class="antialiased">

<!-- ══ nav ══ -->
<nav class="sticky top-0 z-50 bg-[#0a0f1a]/92 backdrop-blur border-b border-[#1b2740]">
  <div class="max-w-5xl mx-auto px-6 h-16 flex items-center justify-between gap-4">
    <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-7 shrink-0">
    <div class="flex-1 min-w-0 flex items-center md:justify-center gap-5 md:gap-7 text-sm text-[#94a3b8] overflow-x-auto whitespace-nowrap">
      <a href="#hoy"        class="navlink">Hoy</a>
      <a href="#funciona"   class="navlink">Cómo funciona</a>
      <a href="#incluye"    class="navlink">Qué incluye</a>
      <a href="#inversion"  class="navlink">Inversión</a>
      <a href="#plazos"     class="navlink">Plazo</a>
    </div>
    <div class="flex items-center gap-3 shrink-0">
      <a href="pdf/cotizacion.pdf" target="_blank"
         class="text-xs font-semibold rounded-lg bg-[#e94560] hover:bg-[#c81e43] transition px-4 py-2">PDF</a>
      <a href="logout.php" class="text-xs text-[#5c6b84] hover:text-[#94a3b8]">Salir</a>
    </div>
  </div>
</nav>

<div class="max-w-5xl mx-auto px-6">

<!-- ══ hero ══ -->
<header class="pt-16 pb-12">
  <p class="mono text-xs tracking-[.22em] uppercase text-[#e94560] mb-4">Proforma <?= $PROFORMA ?> &middot; 23 de diciembre de 2026</p>
  <h1 class="text-4xl md:text-5xl font-bold leading-[1.08] mb-5">Flete automático<br>de Servientrega en su tienda</h1>
  <p class="text-lg text-[#94a3b8] max-w-2xl leading-relaxed">
    La tienda calcula el flete por peso y destino, lo cobra dentro del pedido y lo envía a GSC con el código OS10.
  </p>
  <a href="#inversion" class="card p-6 mt-10 hover:border-[#e94560]/60 transition block max-w-md">
    <p class="mono text-xs uppercase tracking-wider text-[#e94560] mb-2">Pago único</p>
    <p class="font-semibold">Para todos los pedidos de la web</p>
    <p class="text-3xl font-extrabold mono mt-3">$&nbsp;250 <span class="text-sm font-normal text-[#5c6b84]">+ IVA</span></p>
  </a>
</header>

<!-- ══ 01 · hoy ══ -->
<section id="hoy" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">01</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-6">Cómo se maneja hoy el flete</h2>
  <div class="grid sm:grid-cols-3 gap-4">
    <?php foreach ([
      ['$ 0', 'es el flete con el que llega cada pedido web', 'Su equipo revisa el peso, calcula en Excel y agrega el código OS10 a mano.'],
      ['26 de 30', 'pedidos recientes eligieron Servientrega', 'Automatizar este transportista cubre la mayor parte del trabajo.'],
      ['103 de 165', 'ciudades de la tienda son trayecto Especial', 'Cuestan $ 3,74 + IVA hasta 2 kg. La tienda hoy muestra «Desde $ 3,00».'],
    ] as $c): ?>
      <div class="card p-6">
        <p class="text-3xl font-extrabold mono text-[#e94560]"><?= $c[0] ?></p>
        <p class="font-semibold mt-2 mb-2"><?= $c[1] ?></p>
        <p class="text-sm text-[#94a3b8] leading-relaxed"><?= $c[2] ?></p>
      </div>
    <?php endforeach; ?>
  </div>
</section>

<!-- ══ 02 · cómo funciona ══ -->
<section id="funciona" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">02</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-8">Cómo funcionará</h2>
  <div class="grid sm:grid-cols-2 md:grid-cols-4 gap-3 mb-10">
    <?php foreach ([
      ['Suma el peso', 'Con el peso de cada producto del carrito.'],
      ['Ubica el trayecto', 'Según la ciudad de entrega y la cobertura de Servientrega.'],
      ['Cobra el flete', 'El cliente ve el valor real y lo paga en el total del pedido.'],
      ['Lo envía a GSC', 'Como línea OS10, cuando su equipo envía el pedido a facturar.'],
    ] as $i => $p): ?>
      <div class="card p-5">
        <p class="mono text-xs text-[#e94560] mb-2"><?= str_pad($i+1,2,'0',STR_PAD_LEFT) ?></p>
        <p class="font-semibold mb-1.5"><?= $p[0] ?></p>
        <p class="text-sm text-[#94a3b8] leading-relaxed"><?= $p[1] ?></p>
      </div>
    <?php endforeach; ?>
  </div>

  <h3 class="text-lg font-semibold mb-3">Tarifa que se aplicará</h3>
  <div class="card overflow-x-auto">
    <table class="w-full text-left text-sm">
      <thead class="bg-[#111a2c] text-[#94a3b8]"><tr>
        <th class="px-5 py-3 font-medium">Trayecto desde Quito</th><th class="px-5 py-3 font-medium text-right">Hasta 2 kg</th><th class="px-5 py-3 font-medium text-right">Kg adicional</th><th class="px-5 py-3 font-medium text-right">Ejemplo 5 kg</th>
      </tr></thead>
      <tbody class="divide-y divide-[#141d30]">
        <?php foreach ([['Local',1.6932,.3237],['Cantonal',2.49,.4731],['Provincial',2.7639,.4814],['Regional',3.0793,.6059],['Especial',3.7433,.747]] as $t): $f=fn($n)=>'$&nbsp;'.number_format($n,2,',','.'); ?>
        <tr><td class="px-5 py-3 font-semibold"><?= $t[0] ?></td><td class="px-5 py-3 text-right mono"><?= $f($t[1]) ?></td><td class="px-5 py-3 text-right mono"><?= $f($t[2]) ?></td><td class="px-5 py-3 text-right mono"><?= $f($t[1]+3*$t[2]) ?></td></tr>
        <?php endforeach; ?>
      </tbody>
    </table>
  </div>
  <p class="text-sm text-[#5c6b84] mt-3">Tarifa de octubre de 2026 con su descuento del 17 %. Valores sin IVA y sin seguro.</p>
</section>

<!-- ══ 03 · qué incluye ══ -->
<section id="incluye" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">03</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-8">Qué incluye</h2>
  <div class="grid sm:grid-cols-2 gap-3 mb-8">
    <?php foreach ([
      'Carga del peso de los productos desde su Excel, por SKU',
      'Trayecto de Servientrega asignado a las ciudades de la tienda',
      'Cálculo del flete con IVA en el carrito y al finalizar la compra',
      'Flete como línea OS10 en los pedidos que se envían a GSC',
      'Tarifas editables desde la administración, para cuando Servientrega las cambie',
      'Regla para productos sin peso o que superen el límite del destino',
      'Envío gratis en Quito desde $ 120 + IVA, igual que hoy',
      'Pruebas con pedidos reales y una guía breve para su equipo',
    ] as $l): ?>
      <div class="card p-4 flex gap-3 items-start"><span class="text-[#34d39e] shrink-0">✓</span><span class="text-sm text-[#cbd5e1]"><?= $l ?></span></div>
    <?php endforeach; ?>
  </div>
  <h3 class="text-lg font-semibold mb-3">No incluye</h3>
  <div class="grid sm:grid-cols-2 gap-3">
    <?php foreach ([
      'Cálculo por peso de otros transportistas y de Galápagos: su flete queda por confirmar',
      'Generación de guías desde la tienda: se siguen generando en GSC',
      'Cálculo por volumen o medidas del paquete',
      'Cambios dentro de GSC',
    ] as $l): ?>
      <div class="card p-4 flex gap-3 items-start"><span class="text-[#5c6b84] shrink-0">·</span><span class="text-sm text-[#94a3b8]"><?= $l ?></span></div>
    <?php endforeach; ?>
  </div>
</section>

<!-- ══ 04 · inversión ══ -->
<section id="inversion" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">04</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-7">Inversión</h2>
  <div class="card overflow-hidden mb-4">
    <table class="w-full text-left"><tbody><tr>
      <td class="px-6 py-5"><p class="font-semibold">a &middot; Flete automático de Servientrega</p><p class="text-sm text-[#94a3b8] mt-1">Todo lo descrito en «Qué incluye». Pago único.</p></td>
      <td class="px-6 py-5 text-right text-xl font-extrabold mono whitespace-nowrap">$&nbsp;250</td>
    </tr></tbody></table>
  </div>
  <p class="text-sm text-[#94a3b8]">Valor sin IVA. Forma de pago: <strong class="text-[#e8edf5]">60 % al aprobar</strong> y <strong class="text-[#e8edf5]">40 % a la entrega</strong>.</p>
  <p class="text-sm text-[#94a3b8] mt-2">El canal de dropshipping (proforma 1-2-1342) usará este mismo cálculo.</p>
</section>

<!-- ══ 05 · plazos ══ -->
<section id="plazos" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">05</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-3">Plazo</h2>
  <p class="text-[#94a3b8] mb-7 max-w-3xl leading-relaxed">Dos semanas estimadas, desde que recibamos lo siguiente:</p>
  <div class="grid sm:grid-cols-2 gap-3">
    <?php foreach ([
      ['Excel con SKU y peso', 'Indique si está en kilos o gramos y si incluye el empaque.'],
      ['Productos sin peso', 'Se cobra la tarifa mínima de 2 kg o el flete queda por confirmar.'],
      ['Retiro en oficina', 'Si cuesta lo mismo que la entrega a domicilio.'],
      ['Código OS10', 'Confirmar que está habilitado en GSC para pedidos de la web.'],
    ] as $d): ?>
      <div class="card p-4"><p class="text-sm font-semibold mb-1"><?= $d[0] ?></p><p class="text-sm text-[#94a3b8]"><?= $d[1] ?></p></div>
    <?php endforeach; ?>
  </div>
</section>

<!-- ══ cierre ══ -->
<section class="py-12 border-t border-[#141d30] pb-20">
  <div class="rounded-2xl bg-gradient-to-br from-[#e94560]/15 to-[#0e1626] border border-[#e94560]/30 p-8 md:p-10
              flex flex-col md:flex-row md:items-center justify-between gap-6">
    <div>
      <h2 class="text-2xl font-bold mb-2">¿Avanzamos?</h2>
      <p class="text-[#94a3b8]">Con su aprobación y el Excel de pesos, empezamos.</p>
    </div>
    <div class="flex flex-wrap gap-3 shrink-0">
      <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20le%20escribo%20de%20Multitecnolog%C3%ADa%20VYV.%20Revisamos%20la%20proforma%20del%20flete%20autom%C3%A1tico."
         target="_blank"
         class="inline-flex items-center gap-2 rounded-lg bg-[#e94560] hover:bg-[#c81e43] font-semibold px-6 py-3 transition">
        <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
        Escribir por WhatsApp
      </a>
      <a href="pdf/cotizacion.pdf" target="_blank"
         class="inline-flex items-center rounded-lg border border-[#2b3a57] hover:border-[#e94560] font-semibold px-6 py-3 transition">
        Descargar el PDF
      </a>
    </div>
  </div>
</section>

</div>

<footer class="border-t border-[#141d30]">
  <div class="max-w-5xl mx-auto px-6 py-9 flex flex-col md:flex-row items-center justify-between gap-5">
    <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-8 opacity-75">
    <div class="text-sm text-[#5c6b84] text-center md:text-right leading-relaxed">
      info@creativeweb.com.ec &middot; 099 917 4980 &middot; 062 924 887<br>
      Modesto Jaramillo 3-60 y Abdón Calderón, 2do piso &middot; Otavalo
    </div>
  </div>
  <p class="text-center text-xs text-[#3c4a63] pb-7 mono">PROFORMA <?= $PROFORMA ?> &middot; VALIDEZ 30 DÍAS</p>
</footer>

<script>
const secs=[...document.querySelectorAll('section[id]')];
const links=new Map([...document.querySelectorAll('.navlink')].map(a=>[a.getAttribute('href').slice(1),a]));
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
