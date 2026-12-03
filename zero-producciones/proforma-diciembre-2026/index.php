<?php
session_start();
if (empty($_SESSION['auth_zero'])) {
    header('Location: login.php');
    exit;
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>Cero filas, cero boletos falsos &mdash; Zero Producciones</title>
<script src="https://cdn.tailwindcss.com"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<script>
tailwind.config={theme:{extend:{
  fontFamily:{sans:['Outfit','system-ui','sans-serif'],mono:['JetBrains Mono','monospace']},
  colors:{marca:{200:'#f5d0fe',300:'#f0abfc',400:'#e879f9',500:'#d946ef',600:'#c026d3',700:'#a21caf'}}
}}}
</script>
<style>
html{scroll-behavior:smooth}
body{background:#0b0812;overflow-x:hidden}
section{scroll-margin-top:70px}
.glass{background:rgba(24,18,36,.55);backdrop-filter:blur(18px)}
.nav a.on{color:#fff;background:rgba(217,70,239,.18)}
.eyebrow{font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.2em;text-transform:uppercase}
.hero-bg{background:radial-gradient(900px 600px at 15% 10%,rgba(217,70,239,.22),transparent 60%),radial-gradient(700px 500px at 90% 40%,rgba(99,102,241,.14),transparent 60%)}
.reveal{opacity:0;transform:translateY(24px);transition:opacity .7s ease,transform .7s ease}
.reveal.vis{opacity:1;transform:none}
.paso-btn{transition:all .25s}
.paso-btn.on{background:rgba(217,70,239,.12);border-color:rgba(232,121,249,.6)}
.paso-btn.on .num{background:#d946ef;color:#0b0812}
.pantalla{display:none;animation:fade .45s ease}
.pantalla.on{display:block}
@keyframes fade{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.tel{width:250px;border-radius:34px;background:#1e1b2e;padding:9px;box-shadow:0 30px 60px -20px rgba(0,0,0,.6)}
.tel .in{border-radius:27px;overflow:hidden;background:#f8fafc;color:#0f172a;min-height:420px}
.nav-scroll{scrollbar-width:none}.nav-scroll::-webkit-scrollbar{display:none}
.tog{width:44px;height:24px;border-radius:99px;background:#3b3450;position:relative;transition:.25s;flex:none}
.tog::after{content:'';position:absolute;top:3px;left:3px;width:18px;height:18px;border-radius:99px;background:#fff;transition:.25s}
input:checked + .tog{background:#d946ef}
input:checked + .tog::after{left:23px}
.modelo{transition:.25s}
.modelo:has(input:checked){border-color:rgba(232,121,249,.7);background:rgba(217,70,239,.08)}
input[type=range]{accent-color:#d946ef;width:100%}
</style>
</head>
<body class="text-slate-200 font-sans antialiased pb-20 lg:pb-0">

<nav class="nav sticky top-0 z-50 border-b border-slate-800/60 backdrop-blur-xl bg-[#0b0812]/85">
  <div class="max-w-6xl mx-auto px-5 flex items-center gap-4">
    <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-6 w-auto hidden md:block">
    <div class="nav-scroll flex gap-1 overflow-x-auto py-3 text-[13px] font-medium">
      <a href="#reto" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white whitespace-nowrap transition">El reto</a>
      <a href="#recorrido" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white whitespace-nowrap transition">Del clic a la puerta</a>
      <a href="#incluye" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white whitespace-nowrap transition">Qué incluye</a>
      <a href="#plan" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white whitespace-nowrap transition">Arma tu plan</a>
    </div>
    <a href="logout.php" class="ml-auto text-xs text-slate-500 hover:text-slate-300 whitespace-nowrap">Salir</a>
  </div>
</nav>

<!-- ══════════ PORTADA ══════════ -->
<header class="hero-bg">
  <div class="max-w-6xl mx-auto px-5 pt-16 pb-20 md:pt-24 md:pb-28">
    <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-8 w-auto mb-8 md:hidden">
    <p class="eyebrow text-marca-400 mb-5">Propuesta para Zero Producciones &middot; Fabián Maldonado</p>
    <h1 class="text-[40px] md:text-7xl font-bold text-white leading-[1.03] tracking-tight max-w-4xl">Cero filas eternas.<br><span class="text-marca-400">Cero boletos falsos.</span></h1>
    <p class="text-lg md:text-xl text-slate-400 mt-6 max-w-2xl">Tu propia plataforma para vender en línea y validar en la puerta, lista para el concierto del 13 de febrero en Peguche y para todos los eventos que vengan. Sin pagar nada para empezar.</p>
    <a href="#reto" class="inline-flex items-center gap-2 mt-10 px-7 py-4 rounded-2xl bg-gradient-to-r from-marca-700 to-marca-500 text-white font-semibold hover:brightness-110 transition">Empezar el recorrido <span aria-hidden="true">↓</span></a>
  </div>
</header>

<div class="max-w-6xl mx-auto px-5">

  <!-- ══════════ EL RETO ══════════ -->
  <section id="reto" class="pt-20 md:pt-28">
    <div class="reveal max-w-3xl">
      <p class="eyebrow text-marca-400 mb-3">El reto</p>
      <h2 class="text-3xl md:text-5xl font-bold text-white leading-tight">Más de 10.000 personas entrando en pocas horas</h2>
      <p class="text-lg text-slate-400 mt-5">Lo que necesita resolver el concierto de Peguche:</p>
    </div>
    <div class="grid md:grid-cols-3 gap-4 mt-10">
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7">
        <p class="text-4xl mb-4">🎟️</p>
        <p class="text-xl font-semibold text-white mb-2">Vender en línea sin tener web</p>
        <p class="text-slate-400">Tres localidades, preventa, códigos de descuento y cortesías, con pago por PayPhone.</p>
      </div>
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7" style="transition-delay:.1s">
        <p class="text-4xl mb-4">🖨️</p>
        <p class="text-xl font-semibold text-white mb-2">Físicos y online en la misma puerta</p>
        <p class="text-slate-400">Los boletos impresos y los comprados en línea se validan con el mismo sistema.</p>
      </div>
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7" style="transition-delay:.2s">
        <p class="text-4xl mb-4">🚪</p>
        <p class="text-xl font-semibold text-white mb-2">20 porteros a la vez</p>
        <p class="text-slate-400">Y que ningún boleto entre dos veces, aunque lo escaneen en dos puertas al mismo segundo.</p>
      </div>
    </div>
  </section>

  <!-- ══════════ RECORRIDO ══════════ -->
  <section id="recorrido" class="pt-24 md:pt-32">
    <div class="reveal max-w-3xl mb-10">
      <p class="eyebrow text-marca-400 mb-3">Del clic a la puerta</p>
      <h2 class="text-3xl md:text-5xl font-bold text-white leading-tight">Acompaña un boleto de principio a fin</h2>
      <p class="text-lg text-slate-400 mt-5">Toca cada paso para ver lo que pasa en el sistema.</p>
    </div>

    <div class="grid lg:grid-cols-12 gap-6 lg:gap-10 items-start">
      <div class="lg:col-span-5 flex lg:flex-col gap-2 overflow-x-auto nav-scroll pb-2 lg:pb-0 -mx-5 px-5 lg:mx-0 lg:px-0" id="pasos">
        <button data-p="0" class="paso-btn on shrink-0 w-64 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5 flex gap-3 items-start">
          <span class="num w-7 h-7 rounded-full bg-slate-800 text-slate-300 grid place-items-center text-sm font-bold shrink-0">1</span>
          <span><span class="block text-white font-semibold">Compra desde el celular</span><span class="block text-sm text-slate-400">Localidad, código de descuento y PayPhone</span></span>
        </button>
        <button data-p="1" class="paso-btn shrink-0 w-64 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5 flex gap-3 items-start">
          <span class="num w-7 h-7 rounded-full bg-slate-800 text-slate-300 grid place-items-center text-sm font-bold shrink-0">2</span>
          <span><span class="block text-white font-semibold">Recibe su boleto con QR</span><span class="block text-sm text-slate-400">Por correo y por WhatsApp</span></span>
        </button>
        <button data-p="2" class="paso-btn shrink-0 w-64 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5 flex gap-3 items-start">
          <span class="num w-7 h-7 rounded-full bg-slate-800 text-slate-300 grid place-items-center text-sm font-bold shrink-0">3</span>
          <span><span class="block text-white font-semibold">Sale su factura</span><span class="block text-sm text-slate-400">Electrónica, a nombre de Zero Producciones</span></span>
        </button>
        <button data-p="3" class="paso-btn shrink-0 w-64 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5 flex gap-3 items-start">
          <span class="num w-7 h-7 rounded-full bg-slate-800 text-slate-300 grid place-items-center text-sm font-bold shrink-0">4</span>
          <span><span class="block text-white font-semibold">La imprenta recibe sus códigos</span><span class="block text-sm text-slate-400">Para los boletos físicos</span></span>
        </button>
        <button data-p="4" class="paso-btn shrink-0 w-64 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5 flex gap-3 items-start">
          <span class="num w-7 h-7 rounded-full bg-slate-800 text-slate-300 grid place-items-center text-sm font-bold shrink-0">5</span>
          <span><span class="block text-white font-semibold">El portero escanea</span><span class="block text-sm text-slate-400">Verde, rojo o amarillo en un segundo</span></span>
        </button>
        <button data-p="5" class="paso-btn shrink-0 w-64 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5 flex gap-3 items-start">
          <span class="num w-7 h-7 rounded-full bg-slate-800 text-slate-300 grid place-items-center text-sm font-bold shrink-0">6</span>
          <span><span class="block text-white font-semibold">Tú ves todo en vivo</span><span class="block text-sm text-slate-400">Ventas, entradas y reportes</span></span>
        </button>
      </div>

      <div class="lg:col-span-7">
        <div class="rounded-3xl border border-slate-700/60 glass p-6 md:p-10 grid md:grid-cols-2 gap-8 items-center">
          <div class="flex justify-center">
            <div class="tel"><div class="in">

              <!-- 1 compra -->
              <div class="pantalla on p-5 text-sm">
                <p class="text-[11px] font-bold tracking-widest text-fuchsia-600">CONCIERTO · PEGUCHE</p>
                <p class="font-bold text-lg mt-1">13 de febrero de 2027</p>
                <div class="mt-4 space-y-2">
                  <div class="rounded-xl border p-3 flex justify-between"><span>General</span><span class="text-slate-500">$ —</span></div>
                  <div class="rounded-xl border-2 border-fuchsia-500 bg-fuchsia-50 p-3 flex justify-between font-semibold"><span>Localidad 2 · x2</span><span>$ —</span></div>
                  <div class="rounded-xl border p-3 flex justify-between"><span>Localidad 3</span><span class="text-slate-500">$ —</span></div>
                </div>
                <div class="mt-4 rounded-xl bg-slate-100 p-3 flex justify-between text-xs"><span>Código: PREVENTA</span><span class="text-emerald-600 font-semibold">aplicado ✓</span></div>
                <div class="mt-4 rounded-xl bg-fuchsia-600 text-white text-center py-3 font-semibold">Pagar con PayPhone</div>
                <p class="text-[10px] text-slate-400 text-center mt-2">Precio final con impuestos a la vista</p>
              </div>

              <!-- 2 boleto -->
              <div class="pantalla p-5 text-sm">
                <p class="text-xs text-slate-500">Correo recibido</p>
                <p class="font-bold mt-1">Tu entrada · Localidad 2 · N.º 0148</p>
                <div class="mt-4 mx-auto w-36 h-36 rounded-xl bg-[repeating-conic-gradient(#0f172a_0_25%,#fff_0_50%)] bg-[length:18px_18px] border-8 border-white shadow"></div>
                <p class="text-center font-mono tracking-widest mt-3">K7QM-4XRT-9WP</p>
                <p class="text-[11px] text-slate-500 text-center mt-1">Un código único por persona</p>
                <div class="mt-4 rounded-xl bg-emerald-500 text-white text-center py-2.5 text-xs font-semibold">Enviar por WhatsApp</div>
                <p class="text-[10px] text-slate-400 text-center mt-2">Tu equipo lo envía desde WhatsApp Web con un clic</p>
              </div>

              <!-- 3 factura -->
              <div class="pantalla p-5 text-sm">
                <p class="text-xs text-slate-500">Factura electrónica</p>
                <p class="font-bold mt-1">ZERO PRODUCCIONES</p>
                <div class="mt-3 rounded-xl border p-3 text-xs space-y-1.5">
                  <div class="flex justify-between"><span>2 entradas · Localidad 2</span><span>$ —</span></div>
                  <div class="flex justify-between"><span>Descuento preventa</span><span>– $ —</span></div>
                  <div class="flex justify-between"><span>IVA</span><span>según el evento</span></div>
                </div>
                <div class="mt-4 rounded-xl bg-emerald-50 border border-emerald-200 p-3 text-xs text-emerald-700 font-semibold text-center">✓ Autorizada por el SRI</div>
                <p class="text-[11px] text-slate-500 text-center mt-3">Llega al correo del comprador junto con su boleto</p>
              </div>

              <!-- 4 imprenta -->
              <div class="pantalla p-5 text-sm">
                <p class="text-xs text-slate-500">Panel · Boletos físicos</p>
                <p class="font-bold mt-1">Lote para la imprenta</p>
                <div class="mt-3 rounded-xl bg-slate-900 text-emerald-300 font-mono text-[11px] p-3 leading-5">
                  codigo,localidad<br>P3HX-7TQA-2MR,General<br>W9KD-XN4E-6FB,General<br>A2RC-8VJM-TQ5,Localidad 2<br>…
                </div>
                <div class="mt-4 rounded-xl bg-fuchsia-600 text-white text-center py-2.5 text-xs font-semibold">Descargar archivo</div>
                <p class="text-[11px] text-slate-500 text-center mt-2">Códigos al azar, nunca seguidos: no se pueden adivinar</p>
              </div>

              <!-- 5 puerta -->
              <div class="pantalla p-5 text-sm">
                <p class="text-xs text-slate-500">Puerta 3 · Portero: Andrea</p>
                <div class="mt-3 rounded-2xl bg-emerald-500 text-white p-4 text-center"><p class="text-3xl">✓</p><p class="font-bold">VÁLIDO · Localidad 2</p></div>
                <div class="mt-2 rounded-2xl bg-amber-400 text-slate-900 p-3 text-center text-xs"><p class="font-bold">YA USADO</p><p>20:41 · Puerta 1</p></div>
                <div class="mt-2 rounded-2xl bg-rose-500 text-white p-3 text-center text-xs"><p class="font-bold">NO EXISTE</p></div>
                <p class="text-[11px] text-slate-500 text-center mt-3">Funciona en el navegador del celular, sin instalar nada</p>
              </div>

              <!-- 6 panel -->
              <div class="pantalla p-5 text-sm">
                <p class="text-xs text-slate-500">Panel del organizador</p>
                <div class="grid grid-cols-2 gap-2 mt-3 text-xs">
                  <div class="rounded-xl bg-slate-100 p-3"><p class="text-slate-500">Online</p><p class="font-bold text-lg">— </p></div>
                  <div class="rounded-xl bg-slate-100 p-3"><p class="text-slate-500">Físicos</p><p class="font-bold text-lg">— </p></div>
                  <div class="rounded-xl bg-slate-100 p-3"><p class="text-slate-500">Cortesías</p><p class="font-bold text-lg">— </p></div>
                  <div class="rounded-xl bg-fuchsia-100 p-3"><p class="text-fuchsia-700">Adentro ahora</p><p class="font-bold text-lg text-fuchsia-700">● en vivo</p></div>
                </div>
                <div class="mt-3 h-16 rounded-xl bg-gradient-to-r from-fuchsia-200 via-fuchsia-400 to-fuchsia-600 opacity-80"></div>
                <p class="text-[11px] text-slate-500 text-center mt-3">Con reporte por evento para el impuesto municipal</p>
              </div>

            </div></div>
          </div>
          <div>
            <div class="pantalla on"><p class="text-2xl font-bold text-white">La venta abre cuando tú digas</p><p class="text-slate-400 mt-3">Tu página de venta con las tres localidades, la preventa con fecha de cierre y los códigos de descuento que crees. El pago lo procesa PayPhone y el dinero llega a la cuenta de Zero Producciones.</p></div>
            <div class="pantalla"><p class="text-2xl font-bold text-white">El QR llega solo al correo</p><p class="text-slate-400 mt-3">Apenas se confirma el pago, cada entrada sale con su código único. Para WhatsApp, tu equipo lo envía desde WhatsApp Web con un botón, sin copiar ni pegar.</p></div>
            <div class="pantalla"><p class="text-2xl font-bold text-white">Facturación sin tocarla</p><p class="text-slate-400 mt-3">Cada venta se factura en el momento con Quipuy, nuestro sistema de facturación electrónica, a nombre de Zero Producciones y con la tarifa de IVA que la productora defina para cada evento.</p></div>
            <div class="pantalla"><p class="text-2xl font-bold text-white">Los físicos, con el mismo control</p><p class="text-slate-400 mt-3">Generamos los códigos de los boletos impresos y se los entregamos a tu imprenta en un archivo. Las cortesías salen del mismo panel y quedan registradas.</p></div>
            <div class="pantalla"><p class="text-2xl font-bold text-white">Un boleto, una sola entrada</p><p class="text-slate-400 mt-3">Si dos porteros escanean el mismo boleto al mismo tiempo, solo uno lo deja pasar. El otro ve en amarillo a qué hora y por qué puerta ya entró. Cada portero tiene su usuario.</p></div>
            <div class="pantalla"><p class="text-2xl font-bold text-white">El concierto, en números</p><p class="text-slate-400 mt-3">Ventas por canal y localidad mientras dura la venta, y la gente que va entrando en tiempo real la noche del evento. Al final, el reporte que necesitas para el municipio.</p></div>
            <div class="flex gap-3 mt-8">
              <button id="ant" class="px-4 py-2.5 rounded-xl border border-slate-700 text-slate-300 text-sm hover:border-slate-500">← Anterior</button>
              <button id="sig" class="px-4 py-2.5 rounded-xl bg-marca-600 text-white text-sm font-semibold hover:brightness-110">Siguiente paso →</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ══════════ QUÉ INCLUYE ══════════ -->
  <section id="incluye" class="pt-24 md:pt-32">
    <div class="reveal max-w-3xl mb-10">
      <p class="eyebrow text-marca-400 mb-3">Qué incluye</p>
      <h2 class="text-3xl md:text-5xl font-bold text-white leading-tight">Pensado para la noche con más gente del año</h2>
    </div>
    <div class="grid md:grid-cols-2 gap-4">
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7">
        <p class="text-white font-semibold text-lg mb-4">La venta</p>
        <ul class="space-y-2 text-slate-300">
          <li>✓ Página de venta propia y dominio .com el primer año</li>
          <li>✓ Localidades con boletos numerados, preventa y códigos de descuento</li>
          <li>✓ Cortesías registradas en el mismo panel</li>
          <li>✓ Pago con PayPhone directo a tu cuenta, con reserva de 15 minutos mientras pagan</li>
          <li>✓ Boleto con QR por correo y botón para WhatsApp</li>
          <li>✓ Factura electrónica de cada venta con Quipuy</li>
          <li>✓ Eventos sin límite: el próximo se crea en minutos</li>
          <li>✓ <b class="text-white">Tu base de compradores es tuya:</b> la exportas cuando quieras y nadie más la usa</li>
        </ul>
      </div>
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7" style="transition-delay:.1s">
        <p class="text-white font-semibold text-lg mb-4">La puerta</p>
        <ul class="space-y-2 text-slate-300">
          <li>✓ Escáner en el navegador del celular, sin instalar app</li>
          <li>✓ Porteros sin límite, cada uno con su usuario</li>
          <li>✓ Boletos físicos y online en el mismo sistema</li>
          <li>✓ Un boleto no puede entrar dos veces</li>
          <li>✓ Respaldo sin internet: cada puerta valida su localidad</li>
          <li>✓ Capacitación y simulacro con tus porteros</li>
          <li>✓ Acompañamiento en la puerta el día del evento</li>
        </ul>
      </div>
    </div>
  </section>

  <!-- ══════════ ARMA TU PLAN ══════════ -->
  <section id="plan" class="pt-24 md:pt-32">
    <div class="reveal max-w-3xl mb-10">
      <p class="eyebrow text-marca-400 mb-3">Arma tu plan</p>
      <h2 class="text-3xl md:text-5xl font-bold text-white leading-tight">Nosotros ganamos cuando tú vendes</h2>
      <p class="text-lg text-slate-400 mt-5">Sin costo de desarrollo y sin mensualidad. Mueve los valores para verlo con tus números.</p>
    </div>

    <div class="reveal grid sm:grid-cols-3 gap-3 mb-8">
      <div class="rounded-2xl border border-marca-500/30 bg-marca-500/5 px-5 py-4">
        <p class="text-3xl font-bold text-white">$0</p>
        <p class="text-marca-300 font-semibold text-sm mt-1">para empezar: desarrollo e infraestructura van por nuestra cuenta</p>
      </div>
      <div class="rounded-2xl border border-slate-700/60 glass px-5 py-4">
        <p class="text-3xl font-bold text-white">$0</p>
        <p class="text-marca-300 font-semibold text-sm mt-1">por cortesías y por facturar con Quipuy</p>
      </div>
      <div class="rounded-2xl border border-slate-700/60 glass px-5 py-4">
        <p class="text-3xl font-bold text-white">$0</p>
        <p class="text-marca-300 font-semibold text-sm mt-1">por boletos físicos que no se usan</p>
      </div>
    </div>

    <div class="grid lg:grid-cols-12 gap-6 items-start">
      <div class="lg:col-span-7 space-y-3">
        <label class="modelo block cursor-pointer rounded-2xl border border-slate-700/60 glass p-5">
          <div class="flex gap-4">
            <input type="radio" name="modelo" value="a" class="mt-1.5 accent-fuchsia-500" checked>
            <div class="flex-1">
              <div class="flex justify-between gap-4 flex-wrap">
                <p class="text-white font-semibold text-lg">A · Por comisión <span class="text-xs font-normal text-marca-300 ml-1">recomendado</span></p>
                <p class="text-white font-bold">$0 <span class="text-sm font-normal text-slate-400">para empezar</span></p>
              </div>
              <ul class="text-sm text-slate-400 mt-2 space-y-1">
                <li>· <b class="text-slate-200">$1 + IVA por boleto vendido en línea</b>, que paga el comprador como cargo por servicio no reembolsable</li>
                <li>· <b class="text-slate-200">$0,25 + IVA por boleto físico que entra</b>, validado en la puerta</li>
                <li>· Plataforma, servidores, Quipuy, simulacro y acompañamiento incluidos</li>
              </ul>
            </div>
          </div>
        </label>
        <label class="modelo block cursor-pointer rounded-2xl border border-slate-700/60 glass p-5">
          <div class="flex gap-4">
            <input type="radio" name="modelo" value="b" class="mt-1.5 accent-fuchsia-500">
            <div class="flex-1">
              <div class="flex justify-between gap-4 flex-wrap">
                <p class="text-white font-semibold text-lg">B · Licencia anual, sin comisión</p>
                <p class="text-white font-bold">$4.000 <span class="text-sm font-normal text-slate-400">+ IVA</span></p>
              </div>
              <ul class="text-sm text-slate-400 mt-2 space-y-1">
                <li>· Primer año: puesta en marcha, uso, validación de todos los eventos y capacitación</li>
                <li>· Sin cargo por boleto, ni en línea ni físico</li>
                <li>· Desde el segundo año: $1.800 + IVA al año</li>
                <li>· Quipuy con el plan que corresponda al volumen de facturas</li>
              </ul>
            </div>
          </div>
        </label>

        <div class="rounded-2xl border border-slate-700/60 p-5 space-y-5">
          <div>
            <div class="flex justify-between text-sm"><span class="text-slate-300">Boletos vendidos en línea por evento</span><span id="vBol" class="text-white font-semibold">5.000</span></div>
            <input id="bol" type="range" min="500" max="15000" step="500" value="5000">
          </div>
          <div>
            <div class="flex justify-between text-sm"><span class="text-slate-300">Boletos físicos que entran por evento</span><span id="vFis" class="text-white font-semibold">5.000</span></div>
            <input id="fis" type="range" min="0" max="15000" step="500" value="5000">
          </div>
          <div>
            <div class="flex justify-between text-sm"><span class="text-slate-300">Eventos en el año</span><span id="vEv" class="text-white font-semibold">1</span></div>
            <input id="ev" type="range" min="1" max="8" step="1" value="1">
          </div>
        </div>
      </div>

      <div class="lg:col-span-5 lg:sticky lg:top-20">
        <div class="rounded-3xl border border-marca-500/40 bg-gradient-to-b from-marca-500/15 to-transparent p-7">
          <p class="text-sm text-slate-400">Para empezar</p>
          <p class="text-5xl font-bold text-white mt-2"><span id="ini">$0</span><span id="iniIva" class="text-base font-normal text-slate-400"></span></p>
          <p id="iniDet" class="text-sm text-slate-400 mt-2"></p>
          <div class="border-t border-slate-700/60 my-6"></div>
          <p class="text-sm text-slate-400">Lo que paga Zero Producciones en el año</p>
          <p class="text-3xl font-bold text-white mt-1"><span id="anio">$0</span><span class="text-base font-normal text-slate-400"> + IVA</span></p>
          <p id="det" class="text-sm text-slate-400 mt-1"></p>
          <p class="text-xs text-slate-500 mt-3">La comisión de PayPhone por cada pago la cobra PayPhone.</p>
          <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20vi%20la%20propuesta%20de%20boletos%20para%20Zero%20Producciones%20y%20quiero%20conversar" class="block text-center mt-6 px-6 py-4 rounded-2xl bg-gradient-to-r from-marca-700 to-marca-500 text-white font-semibold hover:brightness-110 transition">Quiero empezar</a>
        </div>
      </div>
    </div>

    <!-- detalles finos -->
    <div class="grid md:grid-cols-3 gap-4 mt-12 text-sm">
      <div class="rounded-2xl border border-slate-700/60 p-6">
        <p class="text-white font-semibold mb-3">Rumbo al 13 de febrero</p>
        <ol class="space-y-2 text-slate-400">
          <li><span class="text-marca-400">Semana 1</span> · Códigos de los boletos físicos para la imprenta</li>
          <li><span class="text-marca-400">Semana 3</span> · Venta en línea abierta, con preventa</li>
          <li><span class="text-marca-400">2 semanas antes</span> · Simulacro con los porteros</li>
          <li><span class="text-marca-400">13 de febrero</span> · Te acompañamos en la puerta</li>
        </ol>
        <p class="text-slate-500 mt-3">Semanas contadas desde la aprobación.</p>
      </div>
      <div class="rounded-2xl border border-slate-700/60 p-6">
        <p class="text-white font-semibold mb-3">Para empezar necesitamos</p>
        <ul class="space-y-1.5 text-slate-400">
          <li>› RUC y datos de facturación de la productora</li>
          <li>› Logo, arte del concierto, localidades y precios</li>
          <li>› Cuenta de PayPhone a nombre de Zero Producciones</li>
          <li>› Firma electrónica, para facturar con Quipuy</li>
          <li>› Cuántos boletos físicos se imprimen por localidad</li>
        </ul>
      </div>
      <div class="rounded-2xl border border-slate-700/60 p-6">
        <p class="text-white font-semibold mb-3">Para que no haya sorpresas</p>
        <ul class="space-y-1.5 text-slate-400">
          <li>· El dinero de las entradas va a tu cuenta de PayPhone; las comisiones se liquidan cada semana según el panel</li>
          <li>· En el modelo A, toda la venta en línea del evento se hace por la plataforma; la tarifa por boleto queda fija por 12 meses</li>
          <li>· Los datos de los compradores son de Zero Producciones; Creative Web solo los procesa para operar la venta</li>
          <li>· PayPhone aprueba una cuenta nueva en algunos días: conviene pedirla ya</li>
          <li>· El permiso de boletaje del Municipio de Otavalo lo tramita la productora; te damos los reportes y listados que pida</li>
          <li>· Los teléfonos de los porteros y el internet en el lugar los pone la productora</li>
        </ul>
      </div>
    </div>

    <div class="flex flex-wrap items-center justify-between gap-5 mt-12 mb-16 pt-8 border-t border-slate-800/70">
      <div class="flex items-center gap-3">
        <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-6 w-auto opacity-80">
        <p class="text-xs text-slate-500">Proforma 1-2-1340 &middot; Otavalo, Ecuador &middot; diciembre de 2026 &middot; Valores sin IVA &middot; Válida 10 días</p>
      </div>
      <a href="pdf/proforma-1-2-1340.pdf" download="Proforma-1-2-1340-Zero-Producciones.pdf" class="px-5 py-3 rounded-xl border border-slate-600 text-slate-200 font-semibold text-sm hover:border-slate-400 hover:text-white transition">&darr;&nbsp; Proforma formal en PDF</a>
    </div>
  </section>

</div>

<!-- barra fija en celular -->
<div class="lg:hidden fixed bottom-0 inset-x-0 z-50 border-t border-slate-800 bg-[#0b0812]/95 backdrop-blur px-4 py-3" style="padding-bottom:max(12px,env(safe-area-inset-bottom))">
  <div class="grid grid-cols-2 gap-2 text-sm font-semibold">
    <a href="#recorrido" class="text-center py-3 rounded-xl border border-slate-700 text-slate-200">Ver el recorrido</a>
    <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20vi%20la%20propuesta%20de%20boletos%20para%20Zero%20Producciones" class="text-center py-3 rounded-xl bg-marca-600 text-white">WhatsApp</a>
  </div>
</div>

<script>
// aparición al hacer scroll
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));

// recorrido
const btns=[...document.querySelectorAll('.paso-btn')];
const tels=[...document.querySelectorAll('.tel .pantalla')];
const txts=[...document.querySelectorAll('.pantalla')].filter(p=>!p.closest('.tel'));
let cur=0;
function ir(i){
  cur=(i+btns.length)%btns.length;
  btns.forEach((b,k)=>b.classList.toggle('on',k===cur));
  tels.forEach((p,k)=>p.classList.toggle('on',k===cur));
  txts.forEach((p,k)=>p.classList.toggle('on',k===cur));
  const b=btns[cur], cont=document.getElementById('pasos');
  if(cont.scrollWidth>cont.clientWidth) cont.scrollTo({left:b.offsetLeft-20,behavior:'smooth'});
  document.getElementById('sig').textContent = cur===btns.length-1 ? 'Volver al inicio ↺' : 'Siguiente paso →';
}
btns.forEach((b,i)=>b.addEventListener('click',()=>ir(i)));
document.getElementById('sig').onclick=()=>ir(cur+1);
document.getElementById('ant').onclick=()=>ir(cur-1);

// arma tu plan
const fmt=n=>'$'+Math.round(n).toLocaleString('en-US').replace(/,/g,'.');
const num=n=>n.toLocaleString('en-US').replace(/,/g,'.');
const $=id=>document.getElementById(id);
function calc(){
  const m=document.querySelector('input[name=modelo]:checked').value;
  const bol=+$('bol').value, fis=+$('fis').value, ev=+$('ev').value;
  $('vBol').textContent=num(bol); $('vFis').textContent=num(fis); $('vEv').textContent=ev;
  if(m==='a'){
    $('ini').textContent='$0'; $('iniIva').textContent='';
    $('iniDet').textContent='Sin desarrollo, sin servidores y sin mensualidad.';
    $('anio').textContent=fmt(0.25*fis*ev);
    $('det').textContent='Solo los boletos físicos que entran: '+num(fis*ev)+' × $0,25. Los compradores en línea pagan el cargo por servicio de $1 + IVA ('+fmt(1*bol*ev)+' en total).';
  }else{
    $('ini').textContent='$4.000'; $('iniIva').textContent=' + IVA';
    $('iniDet').textContent='60 % al empezar ($2.400) y 40 % a la entrega ($1.600).';
    $('anio').textContent='$4.000';
    $('det').textContent='Sin cargo por boleto. Desde el segundo año, $1.800 + IVA.';
  }
}
document.querySelectorAll('input[name=modelo],#bol,#fis,#ev').forEach(c=>{c.addEventListener('input',calc);c.addEventListener('change',calc)});
calc();

// menú activo
const secs=[...document.querySelectorAll('section')];
const links=new Map([...document.querySelectorAll('.nav a[href^="#"]')].map(a=>[a.getAttribute('href').slice(1),a]));
const obs=new IntersectionObserver(es=>{
  const vis=es.filter(e=>e.isIntersecting).sort((a,b)=>a.boundingClientRect.top-b.boundingClientRect.top)[0];
  if(!vis) return;
  const a=links.get(vis.target.id);
  if(a){links.forEach(l=>l.classList.remove('on'));a.classList.add('on');}
},{rootMargin:'-70px 0px -55% 0px'});
secs.forEach(s=>obs.observe(s));
</script>
</body>
</html>
