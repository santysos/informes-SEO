<?php
session_start();
if (empty($_SESSION['auth_suenos'])) {
    header('Location: login.php');
    exit;
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Sistema de clases en línea &middot; Sueños Bilingües</title>
<script src="https://cdn.tailwindcss.com"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700&family=Poppins:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  html{scroll-behavior:smooth}
  body{font-family:'Poppins',system-ui,sans-serif;background:#f4fafb;color:#1f2a5e}
  h1,h2,h3,.disp{font-family:'Lexend',sans-serif}
  .mono{font-family:'JetBrains Mono',monospace}
  section{scroll-margin-top:5rem}
  .card{background:#fff;border:1px solid #dcedef;border-radius:14px}
  .nav a.lk{transition:color .15s,background .15s}
  .nav a.lk:hover{color:#2f9aa2}
  .nav a.on{color:#263485;background:#e3f3f4}
</style>
</head>
<body class="antialiased">

<!-- ══ nav ══ -->
<nav class="nav sticky top-0 z-50 bg-[#f4fafb]/92 backdrop-blur border-b border-[#dcedef]">
  <div class="max-w-5xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-3">
    <img src="/informes/assets/creativeweb-iso.png" alt="Creative Web" class="h-8 shrink-0">
    <div class="flex gap-1 overflow-x-auto text-[13px] text-[#5a6a9c] whitespace-nowrap">
      <a href="#como"      class="lk px-3 py-1.5 rounded-lg">Cómo funciona</a>
      <a href="#planes"    class="lk px-3 py-1.5 rounded-lg">Planes</a>
      <a href="#profes"    class="lk px-3 py-1.5 rounded-lg">Profesores</a>
      <a href="#opciones"  class="lk px-3 py-1.5 rounded-lg">Opciones</a>
      <a href="#inversion" class="lk px-3 py-1.5 rounded-lg">Inversión</a>
    </div>
    <div class="flex items-center gap-3 shrink-0">
      <a href="pdf/cotizacion.pdf" target="_blank"
         class="text-xs font-semibold rounded-lg bg-[#263485] hover:bg-[#1b2668] text-white transition px-4 py-2">PDF</a>
      <a href="logout.php" class="hidden sm:inline text-xs text-[#93a1c4] hover:text-[#5a6a9c]">Salir</a>
    </div>
  </div>
</nav>

<div class="max-w-5xl mx-auto px-4 sm:px-6">

<!-- ══ hero ══ -->
<header class="pt-14 pb-10">
  <p class="mono text-xs tracking-[.2em] uppercase text-[#2f9aa2] mb-4">Proforma 1-2-1339 &middot; 30 de noviembre de 2026</p>
  <h1 class="text-4xl md:text-5xl font-bold leading-[1.08] mb-5 text-[#263485]">
    Clases en línea organizadas<br>para Sueños Bilingües
  </h1>
  <p class="text-lg text-[#5a6a9c] max-w-2xl leading-relaxed">
    Un sistema propio de la academia donde cada clase en vivo tiene su profesor, su horario y su
    enlace de Google Meet; cada alumno sabe cuántas clases le quedan; y los recordatorios salen
    solos por WhatsApp.
  </p>
</header>

<!-- ══ 01 · qué resuelve ══ -->
<section class="py-12 border-t border-[#e4f1f2]">
  <p class="mono text-xs text-[#2f9aa2] mb-2">01</p>
  <h2 class="text-2xl md:text-3xl font-semibold mb-3 text-[#263485]">Lo que hoy cuesta</h2>
  <p class="text-[#5a6a9c] mb-7 max-w-2xl">
    Varias clases al día, usted dando parte de ellas y nuevos profesores por sumar. En ese punto
    la agenda deja de caber en la cabeza y en el chat.
  </p>
  <div class="grid md:grid-cols-3 gap-4">
    <?php
    $puntos = [
      ['Quién da qué clase, y cuándo',
       'Una sola agenda con todos los profesores. Usted ve el día completo; cada profesor ve solo lo suyo.'],
      ['Cuántas clases le quedan a cada alumno',
       'Paquete, mensualidad o clase suelta: el sistema descuenta cada clase dada y avisa antes de que se acabe.'],
      ['Confirmar y recordar uno por uno',
       'El enlace de Meet y el recordatorio llegan solos por WhatsApp. Nadie tiene que escribirlos.'],
    ];
    foreach ($puntos as $p): ?>
      <div class="card p-5">
        <p class="disp font-semibold text-[#263485] mb-2"><?= $p[0] ?></p>
        <p class="text-sm text-[#5a6a9c] leading-relaxed"><?= $p[1] ?></p>
      </div>
    <?php endforeach; ?>
  </div>
</section>

<!-- ══ 02 · cómo funciona ══ -->
<section id="como" class="py-12 border-t border-[#e4f1f2]">
  <p class="mono text-xs text-[#2f9aa2] mb-2">02</p>
  <h2 class="text-2xl md:text-3xl font-semibold mb-3 text-[#263485]">Cómo funciona una clase</h2>
  <p class="text-[#5a6a9c] mb-8 max-w-2xl">Del pago a la clase dada, en seis pasos.</p>

  <div class="space-y-3">
    <?php
    $pasos = [
      ['El alumno entra con un plan',
       'Se registra su pago por transferencia (con la foto del comprobante) y el sistema le carga las clases de su plan.'],
      ['Se le asigna profesor y horario fijo',
       'Por ejemplo, martes y jueves a las 18:00 con la teacher Ana. El sistema solo ofrece las horas en que ese profesor está libre: <strong>no hay forma de cruzar dos clases</strong>.'],
      ['Cada clase tiene su enlace de Meet',
       'Se crea solo, en la cuenta de Google de la academia, y queda en el calendario del profesor y del alumno.'],
      ['Recordatorio por WhatsApp',
       'Antes de cada clase el alumno recibe la hora y el enlace. Sin que nadie lo escriba.'],
      ['El profesor marca la clase',
       'Dada, el alumno no se conectó, o cancelada con aviso. Con eso se descuenta la clase según las reglas de la academia.'],
      ['Aviso de renovación',
       'Cuando al alumno le quedan dos clases, o su mensualidad está por vencer, el sistema le avisa a él y a usted.'],
    ];
    foreach ($pasos as $i => $p): ?>
      <div class="card p-5 flex gap-5">
        <span class="mono text-sm text-[#2f9aa2] shrink-0 pt-0.5"><?= str_pad($i+1, 2, '0', STR_PAD_LEFT) ?></span>
        <div>
          <p class="disp font-semibold text-[#263485] mb-1"><?= $p[0] ?></p>
          <p class="text-sm text-[#5a6a9c] leading-relaxed"><?= $p[1] ?></p>
        </div>
      </div>
    <?php endforeach; ?>
  </div>

  <div class="grid md:grid-cols-12 gap-6 mt-6 items-start">
    <div class="md:col-span-7 card p-6 border-l-4 border-l-[#88ccd0]">
      <p class="disp font-semibold text-[#263485] mb-2">Y si el alumno necesita mover una clase</p>
      <p class="text-sm text-[#5a6a9c] leading-relaxed">
        El recordatorio trae un enlace personal, sin usuario ni contraseña, donde el alumno ve los
        horarios libres de <strong>su</strong> profesor y elige otro. Usted define las reglas: con
        cuántas horas de anticipación se puede mover y cuántas veces al mes. Fuera de esas reglas,
        el cambio lo hace solo la academia.
      </p>
    </div>
    <div class="md:col-span-5 card p-5 bg-[#f0f9fa]">
      <p class="text-xs uppercase tracking-wider text-[#2f9aa2] mb-3 disp">Ejemplo del recordatorio</p>
      <p class="text-sm text-[#3a4a7c] leading-relaxed">
        Hi, Daniela! Tu clase con <strong>teacher Ana</strong> es hoy a las <strong>18:00</strong>.
        Entra aquí: meet.google.com/abc-defg-hij. Te quedan <strong>5 clases</strong> de tu paquete.
        ¿Necesitas moverla? [enlace] — Sueños Bilingües
      </p>
    </div>
  </div>
</section>

<!-- ══ 03 · planes ══ -->
<section id="planes" class="py-12 border-t border-[#e4f1f2]">
  <p class="mono text-xs text-[#2f9aa2] mb-2">03</p>
  <h2 class="text-2xl md:text-3xl font-semibold mb-3 text-[#263485]">Las tres formas de cobrar</h2>
  <p class="text-[#5a6a9c] mb-7 max-w-2xl">
    Las tres conviven. Los precios y la cantidad de clases de cada plan los define y los cambia usted.
  </p>
  <div class="card overflow-hidden">
    <table class="w-full text-left text-sm">
      <thead class="bg-[#f0f9fa] text-xs uppercase tracking-wider text-[#5a6a9c]">
        <tr>
          <th class="px-5 py-4 disp font-semibold">Plan</th>
          <th class="px-5 py-4 disp font-semibold">Cómo se cuenta</th>
          <th class="px-5 py-4 disp font-semibold hidden sm:table-cell">Qué avisa el sistema</th>
        </tr>
      </thead>
      <tbody class="divide-y divide-[#eaf5f6] text-[#5a6a9c]">
        <tr>
          <td class="px-5 py-4 disp font-medium text-[#263485]">Paquete de clases</td>
          <td class="px-5 py-4">Saldo que baja con cada clase dada, con fecha de vencimiento</td>
          <td class="px-5 py-4 hidden sm:table-cell">Cuando quedan 2 clases o se acerca el vencimiento</td>
        </tr>
        <tr>
          <td class="px-5 py-4 disp font-medium text-[#263485]">Mensualidad</td>
          <td class="px-5 py-4">Clases por semana durante el mes pagado</td>
          <td class="px-5 py-4 hidden sm:table-cell">Pocos días antes de que venza el mes</td>
        </tr>
        <tr>
          <td class="px-5 py-4 disp font-medium text-[#263485]">Clase suelta</td>
          <td class="px-5 py-4">Una clase, pagada antes de darla</td>
          <td class="px-5 py-4 hidden sm:table-cell">Confirmación al registrar el pago</td>
        </tr>
      </tbody>
    </table>
  </div>
  <p class="text-sm text-[#5a6a9c] mt-5 max-w-3xl leading-relaxed">
    Los pagos se registran a mano, por transferencia, como hoy. Así no paga comisiones a una
    pasarela mientras arranca. Al final de cada mes ve cuánto entró, de quién, y quién tiene
    pagos pendientes.
  </p>
</section>

<!-- ══ 04 · profesores ══ -->
<section id="profes" class="py-12 border-t border-[#e4f1f2]">
  <p class="mono text-xs text-[#2f9aa2] mb-2">04</p>
  <h2 class="text-2xl md:text-3xl font-semibold mb-3 text-[#263485]">Sumar profesores sin perder el control</h2>
  <p class="text-[#5a6a9c] mb-7 max-w-2xl">
    Usted hoy es uno de los profesores. El sistema está pensado para que deje de serlo en todas
    las horas sin dejar de ver todo.
  </p>
  <div class="grid md:grid-cols-2 gap-5">
    <div class="card p-6">
      <p class="disp font-semibold text-[#263485] mb-4">Cada profesor</p>
      <ul class="space-y-2.5 text-sm text-[#5a6a9c]">
        <?php foreach ([
          'Entra con su propio usuario',
          'Carga su disponibilidad semanal',
          've solo sus clases del día, con el enlace de Meet',
          'Marca cada clase como dada o no dada',
          'Deja una nota corta de la clase: tema visto, tarea',
        ] as $i): ?>
          <li class="flex gap-3"><span class="text-[#2f9aa2] shrink-0">✓</span><span><?= ucfirst($i) ?></span></li>
        <?php endforeach; ?>
      </ul>
    </div>
    <div class="card p-6">
      <p class="disp font-semibold text-[#263485] mb-4">Usted, como director</p>
      <ul class="space-y-2.5 text-sm text-[#5a6a9c]">
        <?php foreach ([
          'Ve la agenda completa de todos los profesores',
          'Asigna y cambia profesor a cualquier alumno',
          'Ve las notas de clase de cada alumno, aunque cambie de profesor',
          'Reporte de horas dictadas por profesor, para pagarles',
          'Reporte de alumnos activos, por vencer y con pagos pendientes',
        ] as $i): ?>
          <li class="flex gap-3"><span class="text-[#2f9aa2] shrink-0">✓</span><span><?= $i ?></span></li>
        <?php endforeach; ?>
      </ul>
    </div>
  </div>
</section>

<!-- ══ 05 · opciones ══ -->
<section id="opciones" class="py-12 border-t border-[#e4f1f2]">
  <p class="mono text-xs text-[#2f9aa2] mb-2">05</p>
  <h2 class="text-2xl md:text-3xl font-semibold mb-3 text-[#263485]">Las opciones que revisamos</h2>
  <p class="text-[#5a6a9c] mb-7 max-w-2xl">
    Antes de proponer un desarrollo miramos lo que ya existe.
  </p>
  <div class="space-y-3">
    <?php
    $ops = [
      ['Moodle', 'Gratis y bueno para cursos grabados, tareas y exámenes.',
       'Está hecho para colegios y universidades. No resuelve lo que más necesita hoy: agenda de clases en vivo por profesor y saldo de clases por alumno. Además hay que mantenerlo y actualizarlo.', false],
      ['Juntar aplicaciones', 'Un calendario de reservas, Zoom, una plataforma de cursos y una hoja de Excel.',
       'Varias suscripciones mensuales en dólares que no se hablan entre sí. Nadie le dice cuántas clases le quedan a un alumno ni cuántas horas dio cada profesor: ese puente lo sigue haciendo usted.', false],
      ['Sistema propio + Google Meet', 'Lo que es su negocio se hace a su medida; la videollamada la pone Google.',
       'No reinventamos la videollamada: Meet funciona, es gratis para clases uno a uno y sus alumnos ya lo conocen. Es la opción que proponemos.', true],
    ];
    foreach ($ops as $o): ?>
      <div class="card p-5 <?= $o[3] ? 'border-l-4 border-l-[#2f9aa2]' : '' ?>">
        <p class="disp font-semibold text-[#263485] mb-1"><?= $o[0] ?><?= $o[3] ? ' <span class="text-xs mono text-[#2f9aa2] ml-2">RECOMENDADA</span>' : '' ?></p>
        <p class="text-sm text-[#3a4a7c] mb-1"><?= $o[1] ?></p>
        <p class="text-sm text-[#5a6a9c] leading-relaxed"><?= $o[2] ?></p>
      </div>
    <?php endforeach; ?>
  </div>
</section>

<!-- ══ 06 · inversión ══ -->
<section id="inversion" class="py-12 border-t border-[#e4f1f2]">
  <p class="mono text-xs text-[#2f9aa2] mb-2">06</p>
  <h2 class="text-2xl md:text-3xl font-semibold mb-7 text-[#263485]">Inversión</h2>

  <div class="card overflow-hidden">
    <table class="w-full text-left">
      <thead class="bg-[#f0f9fa] text-xs uppercase tracking-wider text-[#5a6a9c]">
        <tr>
          <th class="px-5 sm:px-6 py-4 disp font-semibold">Concepto</th>
          <th class="px-5 sm:px-6 py-4 disp font-semibold text-right whitespace-nowrap">Valor</th>
        </tr>
      </thead>
      <tbody class="divide-y divide-[#eaf5f6]">
        <?php
        $items = [
          ['Agenda de clases y profesores', 'Profesores con su disponibilidad, horarios fijos por alumno, reprogramación con reglas, registro de clases y notas.', '360,00'],
          ['Alumnos, planes y pagos', 'Paquetes, mensualidades y clases sueltas; saldo de clases, registro de transferencias y reportes.', '240,00'],
          ['Google Meet y WhatsApp', 'Enlace de Meet automático por clase y recordatorios, confirmaciones y avisos de renovación por WhatsApp.', '120,00'],
        ];
        foreach ($items as $it): ?>
          <tr>
            <td class="px-5 sm:px-6 py-5">
              <p class="disp font-medium text-[#263485]"><?= $it[0] ?></p>
              <p class="text-sm text-[#5a6a9c] mt-1"><?= $it[1] ?></p>
            </td>
            <td class="px-5 sm:px-6 py-5 text-right disp text-lg font-semibold whitespace-nowrap">$&nbsp;<?= $it[2] ?></td>
          </tr>
        <?php endforeach; ?>
      </tbody>
      <tfoot class="bg-[#f0f9fa]">
        <tr>
          <td class="px-5 sm:px-6 py-5 text-right disp font-semibold text-[#263485]">Total desarrollo</td>
          <td class="px-5 sm:px-6 py-5 text-right disp text-2xl font-bold text-[#263485] whitespace-nowrap">$&nbsp;720,00</td>
        </tr>
      </tfoot>
    </table>
  </div>
  <p class="text-sm text-[#93a1c4] mt-4">
    Los precios no incluyen IVA. Forma de pago: 60 % al iniciar ($432,00) y 40 % a la entrega ($288,00).
  </p>

  <div class="grid md:grid-cols-2 gap-5 mt-6">
    <div class="card p-6">
      <p class="disp font-semibold text-[#263485] mb-2">Desde el segundo mes</p>
      <p class="text-[#5a6a9c] text-sm leading-relaxed">
        <strong class="text-[#263485]">$25,00 + IVA al mes</strong>, o <strong class="text-[#263485]">$250,00 + IVA al año</strong>
        (dos meses gratis). Cubre el servidor, la base de datos, las copias de seguridad y el
        soporte por WhatsApp. El primer mes va incluido en el desarrollo.
      </p>
    </div>
    <div class="card p-6">
      <p class="disp font-semibold text-[#263485] mb-2">Lo que se paga directo a terceros</p>
      <p class="text-[#5a6a9c] text-sm leading-relaxed">
        <strong class="text-[#263485]">WhatsApp:</strong> Meta cobra cerca de un centavo de dólar
        por cada mensaje automático, a la tarjeta de la academia. Con diez clases al día y un
        recordatorio por clase son unos $3 al mes.
        <strong class="text-[#263485]">Google Meet</strong> no tiene costo para clases uno a uno.
      </p>
    </div>
  </div>
</section>

<!-- ══ 07 · alcance ══ -->
<section class="py-12 border-t border-[#e4f1f2]">
  <p class="mono text-xs text-[#2f9aa2] mb-2">07</p>
  <h2 class="text-2xl md:text-3xl font-semibold mb-6 text-[#263485]">Qué incluye y qué no</h2>
  <div class="grid md:grid-cols-2 gap-5">
    <div class="card p-6">
      <p class="disp font-semibold text-[#263485] mb-4">Incluido</p>
      <ul class="space-y-2.5 text-sm text-[#5a6a9c]">
        <?php foreach ([
          'Todo lo descrito en las secciones 02 a 04',
          'Usuarios para usted y para cada profesor, sin límite',
          'Funciona en celular, tablet y computadora',
          'Una dirección propia de la academia (por ejemplo, clases.sudominio.com)',
          'Carga de los alumnos y profesores actuales desde una lista',
          'Capacitación para usted y los profesores',
          'Un mes de soporte incluido tras la entrega',
        ] as $i): ?>
          <li class="flex gap-3"><span class="text-[#2f9aa2] shrink-0">✓</span><span><?= $i ?></span></li>
        <?php endforeach; ?>
      </ul>
    </div>
    <div class="card p-6">
      <p class="disp font-semibold text-[#263485] mb-4">No incluido en este valor</p>
      <ul class="space-y-2.5 text-sm text-[#5a6a9c]">
        <?php foreach ([
          'Cursos grabados (ver Fase 2)',
          'Pago con tarjeta en línea',
          'Facturación electrónica',
          'Clases grupales de más de 60 minutos en Meet: requieren una cuenta de Google Workspace, que se paga a Google',
          'Dominio, si la academia no tiene uno: $21,99 + IVA al año',
        ] as $i): ?>
          <li class="flex gap-3"><span class="text-[#c3ccdf] shrink-0">·</span><span><?= $i ?></span></li>
        <?php endforeach; ?>
      </ul>
    </div>
  </div>
</section>

<!-- ══ 08 · plazos y fase 2 ══ -->
<section class="py-12 border-t border-[#e4f1f2]">
  <p class="mono text-xs text-[#2f9aa2] mb-2">08</p>
  <h2 class="text-2xl md:text-3xl font-semibold mb-3 text-[#263485]">Plazos</h2>
  <p class="text-[#5a6a9c] mb-7 max-w-2xl">Tres a cuatro semanas desde el anticipo.</p>
  <div class="grid sm:grid-cols-3 gap-4">
    <?php
    $fases = [
      ['Semana 1', 'Profesores y agenda', 'Profesores, disponibilidad y horarios fijos. Usted ya puede ver la semana completa.'],
      ['Semanas 2-3', 'Planes, pagos y clases', 'Saldo de clases, registro de pagos, marcado de clases y reportes.'],
      ['Semana 4', 'Meet, WhatsApp y entrega', 'Enlaces y recordatorios automáticos, carga de sus alumnos y capacitación.'],
    ];
    foreach ($fases as $f): ?>
      <div class="card p-5">
        <p class="mono text-xs text-[#2f9aa2] mb-2"><?= $f[0] ?></p>
        <p class="disp font-semibold text-[#263485] mb-1.5"><?= $f[1] ?></p>
        <p class="text-sm text-[#5a6a9c] leading-relaxed"><?= $f[2] ?></p>
      </div>
    <?php endforeach; ?>
  </div>
  <p class="text-sm text-[#93a1c4] mt-5 max-w-3xl">
    Para empezar necesitamos: la lista de profesores y alumnos actuales, los planes con sus
    precios, la cuenta de Google de la academia y el número de WhatsApp desde el que saldrán los avisos.
  </p>

  <div class="card p-6 mt-8 border-l-4 border-l-[#88ccd0]">
    <p class="disp font-semibold text-[#263485] mb-2">Fase 2, cuando tenga el contenido: cursos grabados</p>
    <p class="text-sm text-[#5a6a9c] leading-relaxed">
      El mismo sistema puede mostrar cursos en video a los alumnos que los compren, con los videos
      protegidos para que no se descarguen ni se compartan, y venderlos también a quien no toma
      clases en vivo. Se cotiza aparte cuando tenga los primeros videos: así se diseña sobre lo
      que realmente va a vender.
    </p>
  </div>
</section>

<!-- ══ cierre ══ -->
<section class="py-12 border-t border-[#e4f1f2] pb-20">
  <div class="rounded-2xl bg-[#263485] text-white p-8 md:p-10 flex flex-col md:flex-row md:items-center justify-between gap-6">
    <div>
      <h2 class="text-2xl font-semibold mb-2">¿Arrancamos?</h2>
      <p class="text-[#b8c4ea]">En un mes la academia tiene su agenda, sus profesores y sus alumnos en un solo lugar.</p>
    </div>
    <div class="flex flex-wrap gap-3 shrink-0">
      <a href="https://wa.me/593999174980?text=Hola%20Santiago%2C%20le%20escribo%20de%20Sue%C3%B1os%20Biling%C3%BCes.%20Revisamos%20la%20propuesta%20del%20sistema%20de%20clases%20en%20l%C3%ADnea."
         target="_blank"
         class="inline-flex items-center gap-2 rounded-lg bg-[#88ccd0] hover:bg-[#6fbfc4] text-[#1b2668] font-semibold px-6 py-3 transition">
        <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
        Escribir por WhatsApp
      </a>
      <a href="pdf/cotizacion.pdf" target="_blank"
         class="inline-flex items-center rounded-lg border border-[#5a6ab0] hover:border-[#88ccd0] font-semibold px-6 py-3 transition">
        Descargar el PDF
      </a>
    </div>
  </div>
</section>

</div>

<!-- ══ footer ══ -->
<footer class="border-t border-[#e4f1f2] bg-white">
  <div class="max-w-5xl mx-auto px-6 py-9 flex flex-col md:flex-row items-center justify-between gap-5">
    <img src="/informes/assets/creativeweb-iso.png" alt="Creative Web" class="h-9">
    <div class="text-sm text-[#93a1c4] text-center md:text-right leading-relaxed">
      info@creativeweb.com.ec &middot; 099 917 4980 &middot; 062 924 887<br>
      Modesto Jaramillo 3-60 y Abdón Calderón, 2do piso &middot; Otavalo
    </div>
  </div>
  <p class="text-center text-xs text-[#b8c4d6] pb-7 mono">PROFORMA 1-2-1339 &middot; VALIDEZ 30 DÍAS</p>
</footer>

<script>
const secs=[...document.querySelectorAll('section[id]')];
const links=new Map([...document.querySelectorAll('.nav a.lk')].map(a=>[a.getAttribute('href').slice(1),a]));
const obs=new IntersectionObserver(es=>{
  const vis=es.filter(e=>e.isIntersecting).sort((a,b)=>a.boundingClientRect.top-b.boundingClientRect.top)[0];
  if(!vis) return;
  const a=links.get(vis.target.id);
  if(a){links.forEach(l=>l.classList.remove('on'));a.classList.add('on');}
},{rootMargin:'-80px 0px -55% 0px'});
secs.forEach(s=>obs.observe(s));
</script>
</body>
</html>
