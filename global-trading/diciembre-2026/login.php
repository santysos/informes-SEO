<?php
session_start();
$error = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $pass = $_POST['password'] ?? '';
    if ($pass === 'GT-Salamea-2026') {
        $_SESSION['auth_gt_dic'] = true;
        header('Location: index.php');
        exit;
    }
    $error = 'Clave incorrecta. Intente nuevamente.';
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>Global Trading Asia — Resultados SEO y plan Maquinaria Pesada</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
body{font-family:'Inter',sans-serif;background:#0a0f16;min-height:100vh;display:flex;align-items:center;justify-content:center;
background-image:radial-gradient(circle at 20% 40%,rgba(59,130,246,.10),transparent 50%),radial-gradient(circle at 80% 75%,rgba(245,158,11,.07),transparent 50%)}
h1{font-family:'Outfit',sans-serif}
.card{background:rgba(17,24,39,.75);backdrop-filter:blur(18px);border:1px solid rgba(148,163,184,.12)}
input:focus{outline:none;border-color:#3b82f6;box-shadow:0 0 0 3px rgba(59,130,246,.2)}
</style>
</head>
<body>
<div class="w-full max-w-md px-6">
  <div class="card rounded-2xl p-8 md:p-10">
    <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" style="height:34px;width:auto;display:block;margin:0 auto 22px">
    <div class="text-center mb-8">
      <h1 class="text-xl font-bold text-white mb-1">Resultados SEO 2026 y plan Maquinaria Pesada</h1>
      <p class="text-slate-400 text-sm">Global Trading Asia</p>
    </div>
    <form method="POST" class="space-y-5">
      <div>
        <label class="block text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">Clave de acceso</label>
        <input type="password" name="password" placeholder="Ingrese su clave" required
          class="w-full px-4 py-3 rounded-xl bg-slate-800/60 border border-slate-600/50 text-white placeholder-slate-500 text-sm">
      </div>
      <?php if ($error): ?>
      <div class="text-red-400 text-sm bg-red-500/10 border border-red-500/20 rounded-lg px-4 py-3"><?= htmlspecialchars($error) ?></div>
      <?php endif; ?>
      <button type="submit" class="w-full py-3 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-semibold text-sm transition">Ver el documento</button>
    </form>
  </div>
</div>
</body>
</html>
