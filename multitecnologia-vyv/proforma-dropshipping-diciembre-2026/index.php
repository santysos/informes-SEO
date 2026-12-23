<?php
session_start();
if (empty($_SESSION['auth_vyv_drop'])) {
    header('Location: login.php');
    exit;
}
$PROFORMA = '1-2-1342';
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>Canal de dropshipping para revendedores &mdash; Multitecnología VYV</title>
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
      <a href="#plazos"     class="navlink">Plazos</a>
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
  <p class="mono text-xs tracking-[.22em] uppercase text-[#e94560] mb-4">Proforma <?= $PROFORMA ?> &middot; 11 de diciembre de 2026</p>
  <h1 class="text-4xl md:text-5xl font-bold leading-[1.08] mb-5">
    Canal de dropshipping<br>para sus revendedores
  </h1>
  <p class="text-lg text-[#94a3b8] max-w-2xl leading-relaxed">
    Sus clientes publican los productos de VYV en sus propias tiendas, con stock al día y su
    precio de mayorista. Cuando venden, el pedido le llega solo y usted despacha.
  </p>

  <div class="grid sm:grid-cols-2 gap-4 mt-10">
    <a href="#inversion" class="card p-6 hover:border-[#e94560]/60 transition block">
      <p class="mono text-xs uppercase tracking-wider text-[#e94560] mb-2">Proyecto completo</p>
      <p class="font-semibold mb-1">Central, conector para WooCommerce, pedidos automáticos y piloto</p>
      <p class="text-3xl font-extrabold mono mt-3">$&nbsp;1.600</p>
    </a>
    <a href="#opcionales" class="card p-6 hover:border-[#94a3b8]/60 transition block">
      <p class="mono text-xs uppercase tracking-wider text-[#94a3b8] mb-2">Opcionales</p>
      <p class="font-semibold mb-1">Ajuste con GSC, términos del programa, alta asistida y mantenimiento</p>
      <p class="text-3xl font-extrabold mono mt-3">desde $&nbsp;35</p>
    </a>
  </div>
  <p class="text-sm text-[#5c6b84] mt-4">Valores sin IVA.</p>
</header>

<!-- ══ 01 · hoy ══ -->
<section id="hoy" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">01</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-6">Lo que hoy frena a un revendedor</h2>

  <div class="grid sm:grid-cols-3 gap-4">
    <?php foreach ([
      ['Copia los productos a mano', 'Para vender su catálogo en línea tiene que crear cada producto en su tienda, con fotos y descripción, uno por uno.'],
      ['No conoce el stock', 'Su tienda no sabe cuántas unidades tiene VYV. Puede vender algo agotado y quedar mal con su cliente.'],
      ['Digita el pedido dos veces', 'Vende en su tienda y luego entra a la de VYV a repetir el pedido, con la dirección de su cliente.'],
    ] as $c): ?>
      <div class="card p-6">
        <p class="font-semibold mb-2 text-[#e94560]"><?= $c[0] ?></p>
        <p class="text-sm text-[#94a3b8] leading-relaxed"><?= $c[1] ?></p>
      </div>
    <?php endforeach; ?>
  </div>
</section>

<!-- ══ 02 · cómo funciona ══ -->
<section id="funciona" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">02</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-8">De su catálogo a la puerta del comprador</h2>

  <div class="grid sm:grid-cols-2 md:grid-cols-3 gap-3">
    <?php foreach ([
      ['Usted elige los productos', 'Marca cuáles quedan disponibles para dropshipping, uno a uno o por categoría y marca.'],
      ['Usted autoriza al revendedor', 'Solo los clientes que apruebe reciben una llave de acceso. Puede suspenderla cuando quiera.'],
      ['El revendedor los importa', 'Conecta su tienda WooCommerce y trae los productos con fotos, descripción y variaciones.'],
      ['Pone su precio', 'Recibe su costo según el grupo de precios que ya tiene en VYV y define su ganancia.'],
      ['El stock se actualiza solo', 'Cada cambio de stock en su tienda llega a las tiendas conectadas en segundos.'],
      ['La venta le llega como pedido', 'A nombre del revendedor, con su precio y la dirección del comprador. Usted despacha sin datos de VYV y la guía vuelve al revendedor.'],
    ] as $i => $p): ?>
      <div class="card p-5">
        <p class="mono text-xs text-[#e94560] mb-2"><?= str_pad($i+1,2,'0',STR_PAD_LEFT) ?></p>
        <p class="font-semibold mb-1.5"><?= $p[0] ?></p>
        <p class="text-sm text-[#94a3b8] leading-relaxed"><?= $p[1] ?></p>
      </div>
    <?php endforeach; ?>
  </div>
</section>

<!-- ══ 03 · qué incluye ══ -->
<section id="incluye" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">03</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-8">Qué incluye</h2>

  <div class="grid md:grid-cols-2 gap-4 mb-8">
    <?php foreach ([
      ['Central de dropshipping', 'En la tienda de VYV', [
        'Selección de productos, individual y masiva',
        'Revendedores autorizados y llaves de acceso',
        'Costo de cada revendedor según su grupo de precios',
        'Stock con margen de seguridad configurable',
        'Avisos automáticos de stock, precio y productos retirados',
        'Panel con revendedores, pedidos y errores de conexión',
      ]],
      ['Conector para WooCommerce', 'En la tienda de cada revendedor', [
        'Catálogo con costo y stock, con buscador y filtros',
        'Importación con fotos, categoría, marca y variaciones',
        'Regla de ganancia general, por categoría o precio manual',
        'Stock y costo siempre al día; lo agotado se marca solo',
        'El revendedor puede cambiar nombres y descripciones',
      ]],
      ['Pedidos automáticos', 'Entre las dos tiendas', [
        'La venta cobrada crea el pedido en VYV',
        'Una venta nunca genera dos pedidos',
        'Si ya no hay stock, el revendedor recibe el aviso al instante',
        'Pedido marcado para despacho sin factura ni material de VYV',
        'Estado y número de guía de vuelta en la tienda del revendedor',
        'Con el RUC y la razón social del revendedor, para facturar desde GSC',
      ]],
      ['Puesta en marcha', 'Con su equipo', [
        'Conexión abierta (API) documentada, para otras plataformas',
        'Piloto con uno o dos revendedores que usted elija',
        'Manual para VYV y manual para el revendedor',
        'Una capacitación a su equipo',
      ]],
    ] as $b): ?>
      <div class="card p-6">
        <p class="font-semibold"><?= $b[0] ?></p>
        <p class="mono text-xs text-[#5c6b84] mb-3"><?= $b[1] ?></p>
        <ul class="text-sm text-[#94a3b8] space-y-1.5">
          <?php foreach ($b[2] as $l): ?><li class="flex gap-2"><span class="text-[#34d39e] shrink-0">✓</span><span><?= $l ?></span></li><?php endforeach; ?>
        </ul>
      </div>
    <?php endforeach; ?>
  </div>

  <h3 class="text-lg font-semibold mb-3">No incluye</h3>
  <div class="grid sm:grid-cols-2 gap-3 mb-8">
    <?php foreach ([
      'Conectores para Shopify, Tiendanube o Mercado Libre: esos revendedores usan la conexión abierta',
      'Creación, soporte o arreglos en las tiendas de los revendedores',
      'Cobro en línea al revendedor (pasarela de pago)',
      'Cambios dentro de GSC',
      'Atención al comprador final, devoluciones y garantías',
    ] as $i): ?>
      <div class="card p-4 flex gap-3 items-start">
        <span class="text-[#5c6b84] shrink-0">·</span>
        <span class="text-sm text-[#94a3b8]"><?= $i ?></span>
      </div>
    <?php endforeach; ?>
  </div>

  <div class="rounded-xl border border-[#e9a545]/40 bg-[#e9a545]/[.07] p-5">
    <p class="font-semibold text-[#f1c27d] mb-1.5">El stock de la tienda depende de GSC</p>
    <p class="text-sm text-[#cbd5e1] leading-relaxed">
      Los revendedores verán el stock que GSC envía a su tienda. GSC lo envía después de una venta
      o al usar «Sincronizar» en el artículo; un ingreso o ajuste de bodega que no se sincronice
      no llega a las tiendas conectadas.
    </p>
  </div>
</section>

<!-- ══ 04 · inversión ══ -->
<section id="inversion" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">04</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-7">Inversión</h2>

  <div class="card overflow-hidden mb-4">
    <table class="w-full text-left">
      <tbody class="divide-y divide-[#141d30]">
        <tr>
          <td class="px-6 py-5">
            <p class="font-semibold">a &middot; Canal de dropshipping para revendedores</p>
            <p class="text-sm text-[#94a3b8] mt-1">Central en la tienda de VYV, conector para WooCommerce, pedidos automáticos, conexión abierta documentada, piloto, manuales y capacitación.</p>
          </td>
          <td class="px-6 py-5 text-right text-lg font-bold mono whitespace-nowrap">$&nbsp;1.600</td>
        </tr>
      </tbody>
      <tfoot class="bg-[#111a2c]">
        <tr>
          <td class="px-6 py-4 text-right font-semibold">Total</td>
          <td class="px-6 py-4 text-right text-xl font-extrabold mono whitespace-nowrap">$&nbsp;1.600</td>
        </tr>
      </tfoot>
    </table>
  </div>
  <p class="text-sm text-[#94a3b8] mb-10">Forma de pago: <strong class="text-[#e8edf5]">70 % al aprobar</strong> y <strong class="text-[#e8edf5]">30 % a la entrega</strong>.</p>

  <h3 id="opcionales" class="text-lg font-semibold mb-4" style="scroll-margin-top:5.5rem">Opcionales</h3>
  <div class="grid sm:grid-cols-2 gap-4">
    <?php foreach ([
      ['b', 'Ajuste de la conexión con GSC', '$&nbsp;180', 'pago único', 'El stock que envía GSC respeta las unidades apartadas por pedidos web aún no facturados. Evita vender más de lo disponible, un caso que será más frecuente con los pedidos de dropshipping.'],
      ['c', 'Términos del programa', '$&nbsp;120', 'pago único', 'Borrador de las condiciones para sus revendedores: pagos, envíos, devoluciones, garantía y uso de fotos. Recomendamos una revisión legal final.'],
      ['d', 'Alta asistida de un revendedor', '$&nbsp;35', 'por tienda', 'Instalamos y configuramos el conector en la tienda WooCommerce del revendedor que lo solicite.'],
      ['e', 'Mantenimiento mensual', '$&nbsp;45', 'por mes', 'Monitoreo de la central, actualizaciones de compatibilidad del conector y soporte a VYV, desde la entrega.'],
    ] as $o): ?>
      <div class="card p-6 flex flex-col">
        <p class="mono text-xs text-[#94a3b8] mb-2"><?= $o[0] ?> &middot; opcional</p>
        <p class="font-semibold mb-2"><?= $o[1] ?></p>
        <p class="text-sm text-[#94a3b8] leading-relaxed flex-1"><?= $o[4] ?></p>
        <p class="mt-4"><span class="text-2xl font-extrabold mono"><?= $o[2] ?></span> <span class="text-sm text-[#5c6b84]"><?= $o[3] ?></span></p>
      </div>
    <?php endforeach; ?>
  </div>
  <p class="text-sm text-[#5c6b84] mt-5">Todos los valores no incluyen IVA. Los opcionales no están sumados en el total.</p>
</section>

<!-- ══ 05 · plazos ══ -->
<section id="plazos" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">05</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-3">Plazos</h2>
  <p class="text-[#94a3b8] mb-7 max-w-3xl leading-relaxed">
    Plazo estimado de 8 a 10 semanas, contado desde que recibamos sus respuestas a las decisiones
    de abajo.
  </p>
  <div class="grid sm:grid-cols-2 md:grid-cols-4 gap-3 mb-10">
    <?php foreach ([
      ['Semanas 1 a 3', 'Central', 'Selección de productos, llaves, costo por revendedor, stock y avisos.'],
      ['Semanas 4 a 6', 'Conector', 'Importación de productos, regla de ganancia y sincronización.'],
      ['Semanas 7 a 8', 'Pedidos', 'Pedido automático, control de stock, envío ciego, estado y guía.'],
      ['Semanas 9 a 10', 'Piloto', 'Prueba con revendedores reales, ajustes, manuales y capacitación.'],
    ] as $f): ?>
      <div class="card p-5">
        <p class="mono text-xs text-[#e94560] mb-2"><?= $f[0] ?></p>
        <p class="font-semibold mb-1.5"><?= $f[1] ?></p>
        <p class="text-sm text-[#94a3b8] leading-relaxed"><?= $f[2] ?></p>
      </div>
    <?php endforeach; ?>
  </div>

  <h3 class="text-lg font-semibold mb-3">Lo que necesitamos de usted para empezar</h3>
  <div class="grid sm:grid-cols-2 gap-3">
    <?php foreach ([
      ['Forma de pago del revendedor', 'Transferencia por pedido, crédito con corte o saldo prepagado.'],
      ['Flete', 'Quién paga el envío al comprador final y cómo se informa su valor.'],
      ['Precio para dropshipping', 'El grupo actual de cada cliente o un grupo propio.'],
      ['Margen de seguridad', 'Desde cuántas unidades se muestra disponible un producto.'],
      ['Pedidos sin pagar', 'En cuántas horas se anulan para liberar el stock.'],
      ['Revendedores del piloto', 'Con cuáles se prueba y cuántos usan WooCommerce.'],
    ] as $d): ?>
      <div class="card p-4">
        <p class="text-sm font-semibold mb-1"><?= $d[0] ?></p>
        <p class="text-sm text-[#94a3b8]"><?= $d[1] ?></p>
      </div>
    <?php endforeach; ?>
  </div>
  <p class="text-sm text-[#5c6b84] mt-4 max-w-3xl leading-relaxed">
    La lista completa, con el detalle de cada requerimiento, está en el documento de
    requerimientos y alcance que acompaña a esta proforma.
  </p>
</section>

<!-- ══ cierre ══ -->
<section class="py-12 border-t border-[#141d30] pb-20">
  <div class="rounded-2xl bg-gradient-to-br from-[#e94560]/15 to-[#0e1626] border border-[#e94560]/30 p-8 md:p-10
              flex flex-col md:flex-row md:items-center justify-between gap-6">
    <div>
      <h2 class="text-2xl font-bold mb-2">¿Avanzamos?</h2>
      <p class="text-[#94a3b8]">Con su aprobación y sus respuestas, iniciamos con la central.</p>
    </div>
    <div class="flex flex-wrap gap-3 shrink-0">
      <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20le%20escribo%20de%20Multitecnolog%C3%ADa%20VYV.%20Revisamos%20la%20proforma%20del%20canal%20de%20dropshipping."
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
