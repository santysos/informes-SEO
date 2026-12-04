<?php
session_start();
if (empty($_SESSION['auth_paredes'])) {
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
<title>Su página web &mdash; Ing. Katherine Paredes</title>
<script src="https://cdn.tailwindcss.com"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<script>
tailwind.config={theme:{extend:{
  fontFamily:{sans:['Outfit','system-ui','sans-serif'],mono:['JetBrains Mono','monospace']},
  colors:{marca:{200:'#a7f3d0',300:'#6ee7b7',400:'#34d399',500:'#10b981',600:'#059669',700:'#047857'}}
}}}
</script>
<style>
html{scroll-behavior:smooth}
body{background:#07110f;overflow-x:hidden}
section{scroll-margin-top:70px}
.glass{background:rgba(14,30,27,.55);backdrop-filter:blur(18px)}
.nav a.on{color:#fff;background:rgba(16,185,129,.18)}
.eyebrow{font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.2em;text-transform:uppercase}
.hero-bg{background:radial-gradient(900px 600px at 15% 10%,rgba(16,185,129,.20),transparent 60%),radial-gradient(700px 500px at 90% 40%,rgba(56,189,248,.10),transparent 60%)}
.reveal{opacity:0;transform:translateY(24px);transition:opacity .7s ease,transform .7s ease}
.reveal.vis{opacity:1;transform:none}
.tab{transition:all .25s}
.tab.on{background:rgba(16,185,129,.14);border-color:rgba(52,211,153,.6);color:#fff}
.pantalla{display:none;animation:fade .45s ease}
.pantalla.on{display:block}
@keyframes fade{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.tel{width:260px;border-radius:34px;background:#14221f;padding:9px;box-shadow:0 30px 60px -20px rgba(0,0,0,.6)}
.tel .in{border-radius:27px;overflow:hidden;background:#f8fafc;color:#0f172a;min-height:440px}
.nav-scroll{scrollbar-width:none}.nav-scroll::-webkit-scrollbar{display:none}
</style>
</head>
<body class="text-slate-200 font-sans antialiased pb-20 lg:pb-0">

<nav class="nav sticky top-0 z-50 border-b border-slate-800/60 backdrop-blur-xl bg-[#07110f]/85">
  <div class="max-w-6xl mx-auto px-5 flex items-center gap-4">
    <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-6 w-auto hidden md:block">
    <div class="nav-scroll flex gap-1 overflow-x-auto py-3 text-[13px] font-medium">
      <a href="#pagina" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white whitespace-nowrap transition">Su página</a>
      <a href="#incluye" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white whitespace-nowrap transition">Qué incluye</a>
      <a href="#pasos" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white whitespace-nowrap transition">Cómo trabajamos</a>
      <a href="#inversion" class="px-3 py-1.5 rounded-lg text-slate-400 hover:text-white whitespace-nowrap transition">Inversión</a>
    </div>
    <a href="logout.php" class="ml-auto text-xs text-slate-500 hover:text-slate-300 whitespace-nowrap">Salir</a>
  </div>
</nav>

<!-- ══════════ PORTADA ══════════ -->
<header class="hero-bg">
  <div class="max-w-6xl mx-auto px-5 pt-16 pb-20 md:pt-24 md:pb-28">
    <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-8 w-auto mb-8 md:hidden">
    <p class="eyebrow text-marca-400 mb-5">Propuesta para la Ing. Katherine Paredes</p>
    <h1 class="text-[40px] md:text-7xl font-bold text-white leading-[1.03] tracking-tight max-w-4xl">Que sus clientes<br><span class="text-marca-400">la encuentren en Google</span></h1>
    <p class="text-lg md:text-xl text-slate-400 mt-6 max-w-2xl">Una página web profesional para sus servicios contables: clara, rápida en el celular y preparada para aparecer cuando alguien busca una contadora. Con su dominio y su hosting a su nombre.</p>
    <a href="#pagina" class="inline-flex items-center gap-2 mt-10 px-7 py-4 rounded-2xl bg-gradient-to-r from-marca-700 to-marca-500 text-white font-semibold hover:brightness-110 transition">Ver cómo quedaría <span aria-hidden="true">↓</span></a>
  </div>
</header>

<div class="max-w-6xl mx-auto px-5">

  <!-- ══════════ SU PÁGINA ══════════ -->
  <section id="pagina" class="pt-20 md:pt-28">
    <div class="reveal max-w-3xl mb-10">
      <p class="eyebrow text-marca-400 mb-3">Su página</p>
      <h2 class="text-3xl md:text-5xl font-bold text-white leading-tight">Lo que verá su próximo cliente</h2>
      <p class="text-lg text-slate-400 mt-5">Toque cada sección. Es un boceto: el diseño final se arma con su marca, sus fotos y sus servicios.</p>
    </div>

    <div class="grid lg:grid-cols-12 gap-6 lg:gap-10 items-start">
      <div class="lg:col-span-5 flex lg:flex-col gap-2 overflow-x-auto nav-scroll pb-2 lg:pb-0 -mx-5 px-5 lg:mx-0 lg:px-0" id="tabs">
        <button data-p="0" class="tab on shrink-0 w-60 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5"><span class="block text-white font-semibold">Inicio</span><span class="block text-sm text-slate-400">Quién es usted y cómo ayuda</span></button>
        <button data-p="1" class="tab shrink-0 w-60 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5"><span class="block text-white font-semibold">Servicios</span><span class="block text-sm text-slate-400">Cada servicio con su propia página</span></button>
        <button data-p="2" class="tab shrink-0 w-60 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5"><span class="block text-white font-semibold">Sus videos</span><span class="block text-sm text-slate-400">Lo que ya explica en TikTok</span></button>
        <button data-p="3" class="tab shrink-0 w-60 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5"><span class="block text-white font-semibold">Contacto</span><span class="block text-sm text-slate-400">WhatsApp y formulario</span></button>
        <button data-p="4" class="tab shrink-0 w-60 lg:w-auto text-left rounded-2xl border border-slate-700/60 px-4 py-3.5"><span class="block text-white font-semibold">En Google</span><span class="block text-sm text-slate-400">Cómo aparece en los resultados</span></button>
      </div>

      <div class="lg:col-span-7">
        <div class="rounded-3xl border border-slate-700/60 glass p-6 md:p-10 grid md:grid-cols-2 gap-8 items-center">
          <div class="flex justify-center">
            <div class="tel"><div class="in">
              <!-- inicio -->
              <div class="pantalla on text-sm">
                <div class="bg-emerald-700 text-white p-5 pb-6">
                  <p class="text-[10px] font-bold tracking-widest opacity-80">ING. KATHERINE PAREDES</p>
                  <p class="font-bold text-xl leading-tight mt-2">Sus impuestos al día, sin estrés</p>
                  <p class="text-xs opacity-80 mt-2">Declaraciones, contabilidad y asesoría tributaria</p>
                  <div class="mt-4 rounded-lg bg-white text-emerald-700 text-center py-2 text-xs font-bold">Escríbame por WhatsApp</div>
                </div>
                <div class="p-4 grid grid-cols-2 gap-2 text-xs">
                  <div class="rounded-lg bg-slate-100 p-3 font-semibold">Declaración de IVA</div>
                  <div class="rounded-lg bg-slate-100 p-3 font-semibold">Impuesto a la renta</div>
                  <div class="rounded-lg bg-slate-100 p-3 font-semibold">Gastos personales</div>
                  <div class="rounded-lg bg-slate-100 p-3 font-semibold">Contabilidad mensual</div>
                </div>
              </div>
              <!-- servicios -->
              <div class="pantalla p-5 text-sm">
                <p class="text-[10px] font-bold tracking-widest text-emerald-700">SERVICIOS</p>
                <p class="font-bold text-lg mt-1 leading-tight">Declaración de IVA mensual y semestral</p>
                <p class="text-xs text-slate-600 mt-2">Para quién es, qué documentos necesita y cómo trabajamos.</p>
                <div class="mt-3 space-y-1.5 text-xs">
                  <div class="flex gap-2"><span class="text-emerald-600">✓</span>Revisión de sus comprobantes</div>
                  <div class="flex gap-2"><span class="text-emerald-600">✓</span>Declaración a tiempo, sin multas</div>
                  <div class="flex gap-2"><span class="text-emerald-600">✓</span>Le envío el comprobante</div>
                </div>
                <div class="mt-4 rounded-lg bg-slate-100 p-3 text-xs"><b>¿Cuándo vence mi declaración?</b><br><span class="text-slate-500">Preguntas frecuentes en cada servicio</span></div>
                <div class="mt-3 rounded-lg bg-emerald-600 text-white text-center py-2 text-xs font-semibold">Cotizar este servicio</div>
              </div>
              <!-- videos -->
              <div class="pantalla p-5 text-sm">
                <p class="text-[10px] font-bold tracking-widest text-emerald-700">APRENDA CONMIGO</p>
                <p class="font-bold text-lg mt-1">Mis videos</p>
                <div class="mt-3 grid grid-cols-2 gap-2">
                  <div class="rounded-lg bg-slate-800 aspect-[9/14] grid place-items-center text-white text-2xl">▶</div>
                  <div class="rounded-lg bg-slate-700 aspect-[9/14] grid place-items-center text-white text-2xl">▶</div>
                </div>
                <p class="text-xs text-slate-600 mt-3">IVA y gastos personales, explicados en un minuto.</p>
                <p class="text-[11px] text-slate-400 mt-2">Quien llega desde TikTok encuentra dónde contratarla.</p>
              </div>
              <!-- contacto -->
              <div class="pantalla p-5 text-sm">
                <p class="text-[10px] font-bold tracking-widest text-emerald-700">CONTACTO</p>
                <p class="font-bold text-lg mt-1">¿En qué le ayudo?</p>
                <div class="mt-3 space-y-2 text-xs">
                  <div class="rounded-lg border p-2.5 text-slate-400">Nombre</div>
                  <div class="rounded-lg border p-2.5 text-slate-400">WhatsApp</div>
                  <div class="rounded-lg border p-2.5 text-slate-400">Servicio que necesita</div>
                </div>
                <div class="mt-3 rounded-lg bg-emerald-600 text-white text-center py-2 text-xs font-semibold">Enviar</div>
                <div class="mt-4 flex items-center justify-end"><span class="w-11 h-11 rounded-full bg-green-500 grid place-items-center text-white text-lg shadow-lg">✆</span></div>
                <p class="text-[11px] text-slate-400 text-right mt-1">Botón de WhatsApp en todas las páginas</p>
              </div>
              <!-- google -->
              <div class="pantalla p-4 text-sm">
                <div class="rounded-full border px-3 py-2 text-xs text-slate-500">contadora declaración de IVA</div>
                <div class="mt-4">
                  <p class="text-[11px] text-slate-500">www.su-dominio.com › servicios</p>
                  <p class="text-blue-700 font-semibold leading-tight mt-0.5">Declaración de IVA mensual | Ing. Katherine Paredes</p>
                  <p class="text-xs text-slate-600 mt-1">Declaro su IVA a tiempo y sin multas. Escríbame por WhatsApp y le digo qué documentos necesita.</p>
                </div>
                <div class="mt-4 opacity-40"><div class="h-2 w-24 bg-slate-300 rounded"></div><div class="h-3 w-48 bg-slate-300 rounded mt-1.5"></div><div class="h-2 w-52 bg-slate-200 rounded mt-1.5"></div></div>
                <div class="mt-3 opacity-30"><div class="h-2 w-24 bg-slate-300 rounded"></div><div class="h-3 w-44 bg-slate-300 rounded mt-1.5"></div></div>
              </div>
            </div></div>
          </div>
          <div>
            <div class="pantalla on"><p class="text-2xl font-bold text-white">En cinco segundos, sabe que está en buenas manos</p><p class="text-slate-400 mt-3">Su nombre, su foto, sus servicios y un botón para escribirle. Sin vueltas: el visitante entiende qué hace y cómo contratarla.</p></div>
            <div class="pantalla"><p class="text-2xl font-bold text-white">Una página por servicio</p><p class="text-slate-400 mt-3">Google muestra páginas, no sitios. Si la declaración de IVA tiene su propia página, puede aparecer cuando alguien busca exactamente eso. Cada una con sus preguntas frecuentes.</p></div>
            <div class="pantalla"><p class="text-2xl font-bold text-white">Sus videos trabajan dos veces</p><p class="text-slate-400 mt-3">Ya explica el IVA y los gastos personales en TikTok. En la página, esos videos le dan confianza a quien no la conoce, y quien la vio en TikTok encuentra dónde contratarla.</p></div>
            <div class="pantalla"><p class="text-2xl font-bold text-white">Le escriben directo</p><p class="text-slate-400 mt-3">El botón de WhatsApp acompaña cada página, y el formulario le llega a su correo. El cliente no tiene que buscar su número.</p></div>
            <div class="pantalla"><p class="text-2xl font-bold text-white">Así la encuentran</p><p class="text-slate-400 mt-3">Cada página sale con su título y su descripción pensados para lo que la gente escribe en Google. La registramos en Google para que empiece a aparecer.</p></div>
            <div class="flex gap-3 mt-8">
              <button id="ant" class="px-4 py-2.5 rounded-xl border border-slate-700 text-slate-300 text-sm hover:border-slate-500">← Anterior</button>
              <button id="sig" class="px-4 py-2.5 rounded-xl bg-marca-600 text-white text-sm font-semibold hover:brightness-110">Siguiente →</button>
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
      <h2 class="text-3xl md:text-5xl font-bold text-white leading-tight">Todo listo para recibir clientes</h2>
    </div>
    <div class="grid md:grid-cols-2 gap-4">
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7">
        <p class="text-white font-semibold text-lg mb-4">La página</p>
        <ul class="space-y-2 text-slate-300">
          <li>✓ Diseño profesional con su marca, para celular, tableta y computadora</li>
          <li>✓ Inicio, sobre usted, servicios, videos y contacto</li>
          <li>✓ Una página por cada servicio, con preguntas frecuentes</li>
          <li>✓ Botón de WhatsApp en todas las páginas y formulario de contacto</li>
          <li>✓ Sus videos de TikTok dentro de la página</li>
          <li>✓ Textos escritos con usted a partir de sus servicios</li>
        </ul>
      </div>
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7" style="transition-delay:.1s">
        <p class="text-white font-semibold text-lg mb-4">Lo que la mantiene funcionando</p>
        <ul class="space-y-2 text-slate-300">
          <li>✓ <b class="text-white">Dominio y hosting del primer año, registrados a su nombre</b></li>
          <li>✓ Correos con su dominio (hasta 10), por ejemplo katherine@su-dominio.com</li>
          <li>✓ SEO básico: títulos y descripciones por página y registro en Google</li>
          <li>✓ Certificado de seguridad (el candado del navegador)</li>
          <li>✓ Soporte por WhatsApp durante el primer año</li>
        </ul>
      </div>
    </div>
  </section>

  <!-- ══════════ CÓMO TRABAJAMOS ══════════ -->
  <section id="pasos" class="pt-24 md:pt-32">
    <div class="reveal max-w-3xl mb-10">
      <p class="eyebrow text-marca-400 mb-3">Cómo trabajamos</p>
      <h2 class="text-3xl md:text-5xl font-bold text-white leading-tight">En línea en 3 a 4 semanas</h2>
    </div>
    <div class="grid md:grid-cols-3 gap-4">
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7">
        <p class="font-mono text-marca-400 text-sm">01</p>
        <p class="text-white font-semibold text-lg mt-2">Conversamos</p>
        <p class="text-slate-400 mt-2">Nos cuenta sus servicios y elegimos su dominio. Lo registramos a su nombre.</p>
      </div>
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7" style="transition-delay:.1s">
        <p class="font-mono text-marca-400 text-sm">02</p>
        <p class="text-white font-semibold text-lg mt-2">Diseñamos y le mostramos</p>
        <p class="text-slate-400 mt-2">Armamos la página con sus textos y fotos. Usted revisa los avances y pide cambios.</p>
      </div>
      <div class="reveal rounded-3xl border border-slate-700/60 glass p-7" style="transition-delay:.2s">
        <p class="font-mono text-marca-400 text-sm">03</p>
        <p class="text-white font-semibold text-lg mt-2">Publicamos</p>
        <p class="text-slate-400 mt-2">La subimos, la registramos en Google y le enseñamos a usar sus correos.</p>
      </div>
    </div>
  </section>

  <!-- ══════════ INVERSIÓN ══════════ -->
  <section id="inversion" class="pt-24 md:pt-32">
    <div class="reveal max-w-3xl mb-10">
      <p class="eyebrow text-marca-400 mb-3">Inversión</p>
      <h2 class="text-3xl md:text-5xl font-bold text-white leading-tight">Un solo pago, con el primer año incluido</h2>
    </div>

    <div class="grid lg:grid-cols-12 gap-6 items-stretch">
      <div class="lg:col-span-7 rounded-3xl border border-marca-500/40 bg-gradient-to-b from-marca-500/15 to-transparent p-7 md:p-9">
        <p class="text-sm text-slate-400">Página web con SEO básico, dominio y hosting</p>
        <p class="text-6xl font-bold text-white mt-3">$480<span class="text-lg font-normal text-slate-400"> + IVA</span></p>
        <div class="mt-6 space-y-2 text-slate-300">
          <div class="flex justify-between border-b border-slate-700/60 pb-2"><span>Para empezar (60 %)</span><span class="font-mono text-white">$288</span></div>
          <div class="flex justify-between"><span>Al entregar la página (40 %)</span><span class="font-mono text-white">$192</span></div>
        </div>
        <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20revis%C3%A9%20la%20propuesta%20de%20la%20p%C3%A1gina%20web%20y%20quiero%20empezar" class="block text-center mt-8 px-6 py-4 rounded-2xl bg-gradient-to-r from-marca-700 to-marca-500 text-white font-semibold hover:brightness-110 transition">Quiero empezar</a>
      </div>
      <div class="lg:col-span-5 rounded-3xl border border-slate-700/60 glass p-7 md:p-9">
        <p class="text-white font-semibold text-lg">Desde el segundo año</p>
        <p class="text-slate-400 mt-1 text-sm">Solo se renueva lo que mantiene la página en línea:</p>
        <div class="mt-5 space-y-2 text-slate-300">
          <div class="flex justify-between"><span>Dominio .com</span><span class="font-mono text-white">$21,99</span></div>
          <div class="flex justify-between border-b border-slate-700/60 pb-2"><span>Hosting con 10 correos</span><span class="font-mono text-white">$59,99</span></div>
          <div class="flex justify-between font-semibold"><span class="text-white">Total al año</span><span class="font-mono text-marca-300">$81,98 + IVA</span></div>
        </div>
        <p class="text-slate-500 text-sm mt-4">Le avisamos un mes antes del vencimiento.</p>
      </div>
    </div>

    <div class="reveal mt-6 rounded-3xl border border-slate-700/60 p-7">
      <p class="eyebrow text-marca-400 mb-2">Opcional, para más adelante</p>
      <p class="text-white font-semibold text-lg">Plan de artículos para crecer en Google · 6 meses</p>
      <p class="text-slate-400 mt-2">Más de 20 artículos al mes que responden lo que la gente pregunta en Google, como «¿cuándo vence mi declaración?» o «¿qué gastos personales puedo deducir?». <b class="text-slate-200">$600 + IVA</b> en un solo pago o <b class="text-slate-200">$150 + IVA al mes</b>. No es obligatorio.</p>
    </div>

    <!-- detalles -->
    <div class="grid md:grid-cols-2 gap-4 mt-6 text-sm">
      <div class="rounded-2xl border border-slate-700/60 p-6">
        <p class="text-white font-semibold mb-3">Para empezar necesitamos</p>
        <ul class="space-y-1.5 text-slate-400">
          <li>› La lista de sus servicios, como se los explica a un cliente</li>
          <li>› Su logo, si lo tiene, y 2 o 3 fotos suyas</li>
          <li>› El dominio que prefiere y sus datos para registrarlo a su nombre</li>
          <li>› Los enlaces de los videos de TikTok que quiere mostrar</li>
        </ul>
      </div>
      <div class="rounded-2xl border border-slate-700/60 p-6">
        <p class="text-white font-semibold mb-3">Condiciones</p>
        <ul class="space-y-1.5 text-slate-400">
          <li>· Valores sin IVA. Propuesta válida por 15 días</li>
          <li>· El dominio, el hosting y la página quedan a su nombre: son suyos</li>
          <li>· Si prefiere un dominio .com.ec, la renovación del dominio es $48,99 al año</li>
          <li>· Lo que no está descrito aquí se cotiza aparte y por escrito</li>
        </ul>
      </div>
    </div>

    <div class="flex flex-wrap items-center justify-between gap-5 mt-12 mb-16 pt-8 border-t border-slate-800/70">
      <div class="flex items-center gap-3">
        <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" class="h-6 w-auto opacity-80">
        <p class="text-xs text-slate-500">Proforma 1-2-1341 &middot; Otavalo, Ecuador &middot; diciembre de 2026 &middot; Más de 60 sitios web y los sistemas SRIFlow y Quipuy</p>
      </div>
      <a href="pdf/proforma-1-2-1341.pdf" download="Proforma-1-2-1341-Katherine-Paredes.pdf" class="px-5 py-3 rounded-xl border border-slate-600 text-slate-200 font-semibold text-sm hover:border-slate-400 hover:text-white transition">&darr;&nbsp; Proforma formal en PDF</a>
    </div>
  </section>

</div>

<!-- barra fija en celular -->
<div class="lg:hidden fixed bottom-0 inset-x-0 z-50 border-t border-slate-800 bg-[#07110f]/95 backdrop-blur px-4 py-3" style="padding-bottom:max(12px,env(safe-area-inset-bottom))">
  <div class="grid grid-cols-2 gap-2 text-sm font-semibold">
    <a href="#inversion" class="text-center py-3 rounded-xl border border-slate-700 text-slate-200">Ver el precio</a>
    <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20revis%C3%A9%20la%20propuesta%20de%20la%20p%C3%A1gina%20web" class="text-center py-3 rounded-xl bg-marca-600 text-white">WhatsApp</a>
  </div>
</div>

<script>
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));

const btns=[...document.querySelectorAll('.tab')];
const tels=[...document.querySelectorAll('.tel .pantalla')];
const txts=[...document.querySelectorAll('.pantalla')].filter(p=>!p.closest('.tel'));
let cur=0;
function ir(i){
  cur=(i+btns.length)%btns.length;
  btns.forEach((b,k)=>b.classList.toggle('on',k===cur));
  tels.forEach((p,k)=>p.classList.toggle('on',k===cur));
  txts.forEach((p,k)=>p.classList.toggle('on',k===cur));
  const b=btns[cur], cont=document.getElementById('tabs');
  if(cont.scrollWidth>cont.clientWidth) cont.scrollTo({left:b.offsetLeft-20,behavior:'smooth'});
  document.getElementById('sig').textContent = cur===btns.length-1 ? 'Volver al inicio ↺' : 'Siguiente →';
}
btns.forEach((b,i)=>b.addEventListener('click',()=>ir(i)));
document.getElementById('sig').onclick=()=>ir(cur+1);
document.getElementById('ant').onclick=()=>ir(cur-1);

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
