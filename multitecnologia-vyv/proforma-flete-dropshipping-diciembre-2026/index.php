<?php
session_start();
if (empty($_SESSION['auth_vyv_flete_drop'])) {
    header('Location: login.php');
    exit;
}
$PROFORMA = '1-2-1345';
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>Flete automático y canal de dropshipping &mdash; Multitecnología VYV</title>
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
      <a href="#flete"      class="navlink">Flete</a>
      <a href="#dropshipping" class="navlink">Dropshipping</a>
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
  <p class="mono text-xs tracking-[.22em] uppercase text-[#e94560] mb-4">Proforma <?= $PROFORMA ?> &middot; 23 de diciembre de 2026</p>
  <h1 class="text-4xl md:text-5xl font-bold leading-[1.08] mb-5">Flete automático y<br>canal de dropshipping</h1>
  <p class="text-lg text-[#94a3b8] max-w-2xl leading-relaxed">
    Primero, la tienda calcula y cobra sola el flete de Servientrega. Después, sus revendedores publican los productos de VYV y sus ventas le llegan como pedidos, con el flete incluido.
  </p>
  <div class="grid sm:grid-cols-3 gap-4 mt-10">
    <?php foreach ([
      ['#flete','a · Flete automático','En todos los pedidos web por Servientrega','284,50'],
      ['#dropshipping','b · Dropshipping','Central, conector, pedidos automáticos y piloto','1.128,75'],
      ['#inversion','Total','Pago único, sin opcionales','1.413,25'],
    ] as $t): ?>
    <a href="<?= $t[0] ?>" class="card p-6 hover:border-[#e94560]/60 transition flex flex-col">
      <p class="mono text-xs uppercase tracking-wider text-[#e94560] mb-2"><?= $t[1] ?></p>
      <p class="font-semibold flex-1"><?= $t[2] ?></p>
      <p class="text-3xl font-extrabold mono mt-3">$&nbsp;<?= $t[3] ?></p>
    </a>
    <?php endforeach; ?>
  </div>
  <p class="text-sm text-[#5c6b84] mt-4">Valores sin IVA.</p>
</header>

<!-- ══ 01 · flete ══ -->
<section id="flete" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">01 &middot; ÍTEM A</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-6">Flete automático de Servientrega</h2>
  <h3 class="text-lg font-semibold mb-3">Cómo se maneja hoy</h3>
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

  <h3 class="text-lg font-semibold mt-10 mb-3">Cómo funcionará</h3>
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

  <h3 class="text-lg font-semibold mt-10 mb-3">Qué incluye</h3>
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

<!-- ══ 02 · dropshipping ══ -->
<section id="dropshipping" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">02 &middot; ÍTEM B</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-6">Canal de dropshipping para sus revendedores</h2>
  <h3 class="text-lg font-semibold mb-3">Cómo funcionará</h3>

  <div class="grid sm:grid-cols-2 md:grid-cols-3 gap-3">
    <?php foreach ([
      ['Usted elige los productos', 'Marca cuáles quedan disponibles para dropshipping, uno a uno o por categoría y marca.'],
      ['Usted autoriza al revendedor', 'Solo los clientes que apruebe reciben una llave de acceso. Puede suspenderla cuando quiera.'],
      ['El revendedor los importa', 'Conecta su tienda WooCommerce y trae los productos con fotos y descripción, que puede editar.'],
      ['Pone su precio', 'Recibe su costo según el grupo de precios que ya tiene en VYV y define su ganancia.'],
      ['El stock se actualiza solo', 'Cada cambio de stock en su tienda llega a las tiendas conectadas en segundos.'],
      ['La venta le llega como pedido', 'A nombre del revendedor, con su precio y el flete calculado. El paquete sale sin datos de VYV.'],
    ] as $i => $p): ?>
      <div class="card p-5">
        <p class="mono text-xs text-[#e94560] mb-2"><?= str_pad($i+1,2,'0',STR_PAD_LEFT) ?></p>
        <p class="font-semibold mb-1.5"><?= $p[0] ?></p>
        <p class="text-sm text-[#94a3b8] leading-relaxed"><?= $p[1] ?></p>
      </div>
    <?php endforeach; ?>
  </div>

  <h3 class="text-lg font-semibold mt-10 mb-3">Qué incluye</h3>

  <div class="grid md:grid-cols-2 gap-4 mb-8">
    <?php foreach ([
      ['Central de dropshipping', 'En la tienda de VYV', [
        'Selección de productos, individual y masiva',
        'Revendedores autorizados y llaves de acceso',
        'Costo de cada revendedor según su grupo de precios actual',
        'Stock con margen de seguridad de 2 unidades, configurable',
        'Avisos automáticos de stock, precio y productos retirados',
        'Panel con revendedores, pedidos y errores de conexión',
      ]],
      ['Conector para WooCommerce', 'En la tienda de cada revendedor', [
        'Catálogo con costo y stock, con buscador y filtros',
        'Importación con fotos, categoría, marca y variaciones',
        'Regla de ganancia general, por categoría o precio manual',
        'Stock y costo siempre al día; lo agotado se marca solo',
        'El revendedor puede editar nombres, descripciones y fotos',
      ]],
      ['Pedidos automáticos', 'Entre las dos tiendas', [
        'La venta cobrada crea el pedido en VYV',
        'Entrega al revendedor o directa al comprador, con flete individual por pedido',
        'Cada revendedor marcado como contado o crédito',
        'Una venta nunca genera dos pedidos',
        'Si ya no hay stock, el revendedor recibe el aviso al instante',
        'Pedido marcado para despacho sin factura ni material de VYV',
        'Estado y número de guía de vuelta en la tienda del revendedor',
        'Con el RUC y la razón social del revendedor, para facturar desde GSC',
      ]],
      ['Puesta en marcha', 'Con su equipo', [
        'Conexión abierta (API) documentada, para otras plataformas',
        'Piloto con un revendedor, el que ya lo solicitó',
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
  <p class="mono text-xs text-[#e94560] mb-2">03</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-7">Inversión</h2>

  <div class="card overflow-hidden mb-4">
    <table class="w-full text-left">
      <tbody class="divide-y divide-[#141d30]">
        <tr>
          <td class="px-6 py-5">
            <p class="font-semibold">a &middot; Flete automático de Servientrega</p>
            <p class="text-sm text-[#94a3b8] mt-1">Carga de pesos, cálculo por trayecto, cobro en el pedido y línea OS10 en GSC.</p>
          </td>
          <td class="px-6 py-5 text-right text-lg font-bold mono whitespace-nowrap">$&nbsp;284,50</td>
        </tr>
        <tr>
          <td class="px-6 py-5">
            <p class="font-semibold">b &middot; Canal de dropshipping para revendedores</p>
            <p class="text-sm text-[#94a3b8] mt-1">Central en la tienda de VYV, conector para WooCommerce, pedidos automáticos, conexión abierta documentada, piloto, manuales y capacitación.</p>
          </td>
          <td class="px-6 py-5 text-right text-lg font-bold mono whitespace-nowrap">$&nbsp;1.128,75</td>
        </tr>
      </tbody>
      <tfoot class="bg-[#111a2c]">
        <tr>
          <td class="px-6 py-4 text-right font-semibold">Total</td>
          <td class="px-6 py-4 text-right text-xl font-extrabold mono whitespace-nowrap">$&nbsp;1.413,25</td>
        </tr>
      </tfoot>
    </table>
  </div>
  <p class="text-sm text-[#94a3b8] mb-10">Forma de pago: <strong class="text-[#e8edf5]">70 % al aprobar</strong> y <strong class="text-[#e8edf5]">30 % a la entrega</strong>.</p>

  <h3 id="opcionales" class="text-lg font-semibold mb-4" style="scroll-margin-top:5.5rem">Opcionales</h3>
  <div class="grid sm:grid-cols-2 gap-4">
    <?php foreach ([
      ['c', 'Ajuste de la conexión con GSC', '$&nbsp;183,60', 'pago único', 'El stock que envía GSC respeta las unidades apartadas por pedidos web aún no facturados. Sin este ajuste, el siguiente envío de GSC borra esa reserva. Lo recomendamos para dropshipping.'],
      ['d', 'Términos del programa', '$&nbsp;118,40', 'pago único', 'Borrador de las condiciones para sus revendedores: pagos, envíos, devoluciones, garantía y uso de fotos. Recomendamos una revisión legal final.'],
      ['e', 'Alta asistida de un revendedor', '$&nbsp;36,25', 'por tienda', 'Instalamos y configuramos el conector en la tienda WooCommerce del revendedor que lo solicite.'],
      ['f', 'Mantenimiento mensual', '$&nbsp;46,80', 'por mes', 'Monitoreo de la central, actualizaciones de compatibilidad del conector y soporte a VYV, desde la entrega.'],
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

<!-- ══ 04 · plazos ══ -->
<section id="plazos" class="anc py-12 border-t border-[#141d30]">
  <p class="mono text-xs text-[#e94560] mb-2">04</p>
  <h2 class="text-2xl md:text-3xl font-bold mb-3">Plazos</h2>
  <p class="text-[#94a3b8] mb-7 max-w-3xl leading-relaxed">Plazo estimado de 10 a 12 semanas, contado desde su aprobación y la entrega de lo indicado abajo.</p>
  <div class="grid sm:grid-cols-2 md:grid-cols-5 gap-3 mb-10">
    <?php foreach ([
      ['Semanas 1 a 2', 'Flete', 'Pesos, trayectos, cobro en el pedido y OS10.'],
      ['Semanas 3 a 5', 'Central', 'Productos, llaves, costo por revendedor y stock.'],
      ['Semanas 6 a 8', 'Conector', 'Importación, regla de ganancia y sincronización.'],
      ['Semanas 9 a 10', 'Pedidos', 'Pedido automático con flete, estado y guía.'],
      ['Semanas 11 a 12', 'Piloto', 'Prueba real, ajustes, manuales y capacitación.'],
    ] as $x): ?>
      <div class="card p-5"><p class="mono text-xs text-[#e94560] mb-2"><?= $x[0] ?></p><p class="font-semibold mb-1.5"><?= $x[1] ?></p><p class="text-sm text-[#94a3b8] leading-relaxed"><?= $x[2] ?></p></div>
    <?php endforeach; ?>
  </div>
  <h3 class="text-lg font-semibold mb-3">Lo que necesitamos de usted</h3>
  <div class="grid md:grid-cols-2 gap-4">
    <?php foreach ([
      ['Para el flete', [
        'Excel con SKU y peso, en kilos o gramos, y si incluye el empaque',
        'Qué cobrar si un producto no tiene peso: tarifa mínima de 2 kg o por confirmar',
        'Si el retiro en oficina cuesta lo mismo que a domicilio',
        'Confirmar que OS10 está habilitado en GSC para pedidos web']],
      ['Para el dropshipping', [
        'Revendedor del piloto y plataforma de su tienda',
        'Horas para anular un pedido de contado sin pagar (proponemos 48)',
        'Qué es el SISA y si basta marcar en la tienda quién es contado o crédito',
        'Remitente que irá en la guía: proponemos los datos del revendedor',
        'Plazo y condiciones para recibir devoluciones del revendedor']],
    ] as $g): ?>
      <div class="card p-6"><p class="font-semibold mb-3"><?= $g[0] ?></p><ul class="text-sm text-[#94a3b8] space-y-2"><?php foreach ($g[1] as $l): ?><li class="flex gap-2"><span class="text-[#e94560] shrink-0">·</span><span><?= $l ?></span></li><?php endforeach; ?></ul></div>
    <?php endforeach; ?>
  </div>
</section>

<!-- ══ cierre ══ -->
<section class="py-12 border-t border-[#141d30] pb-20">
  <div class="rounded-2xl bg-gradient-to-br from-[#e94560]/15 to-[#0e1626] border border-[#e94560]/30 p-8 md:p-10
              flex flex-col md:flex-row md:items-center justify-between gap-6">
    <div>
      <h2 class="text-2xl font-bold mb-2">¿Avanzamos?</h2>
      <p class="text-[#94a3b8]">Con su aprobación y el Excel de pesos, empezamos por el flete.</p>
    </div>
    <div class="flex flex-wrap gap-3 shrink-0">
      <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20le%20escribo%20de%20Multitecnolog%C3%ADa%20VYV.%20Revisamos%20la%20proforma%20del%20flete%20autom%C3%A1tico%20y%20dropshipping."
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
