<?php
session_start();
$error = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $pass = $_POST['password'] ?? '';
    if ($pass === 'Bionext-2026') {
        $_SESSION['auth_bionext_informe'] = true;
        header('Location: index.php');
        exit;
    } else {
        $error = 'Clave incorrecta. Intente nuevamente.';
    }
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>Informe diciembre 2026 — Bionext</title>
<script src="https://cdn.tailwindcss.com"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
* { font-family: 'Outfit', sans-serif; }
body {
    background: linear-gradient(135deg,#002856,#001A3B);
    min-height: 100vh;
    display: flex; align-items: center; justify-content: center;
}
.glass { background: rgba(255, 255, 255, 0.07); backdrop-filter: blur(24px); border: 1px solid rgba(125, 211, 252, 0.18); }
.glow { box-shadow: 0 0 80px rgba(56, 189, 248, 0.15); }
input:focus { outline: none; border-color: #38bdf8; box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.2); }
.brand-grad { background: #5C8E00; }
</style>
</head>
<body>
<div class="w-full max-w-md px-6">
    <div class="glass glow rounded-2xl p-10">
        <div class="text-center mb-8">
            <img src="/informes/assets/creativeweb-blanco.png" alt="Creative Web" style="height:34px;width:auto;display:block;margin:0 auto 22px">
            <h1 class="text-xl font-bold text-white">Informe de avance</h1>
            <p class="text-sky-200/80 text-sm font-medium mt-1">Bionext · diciembre de 2026</p>
        </div>
        <form method="POST" class="space-y-5">
            <div>
                <label class="block text-xs font-semibold text-sky-200/80 uppercase tracking-widest mb-2">Clave de acceso</label>
                <input type="password" name="password" placeholder="Ingrese su clave" required
                    class="w-full px-4 py-3 rounded-xl bg-slate-900/40 border border-sky-400/20 text-white placeholder-slate-400 text-sm">
            </div>
            <?php if ($error): ?>
            <div class="text-red-300 text-sm bg-red-500/15 border border-red-500/30 rounded-lg px-4 py-3"><?= htmlspecialchars($error) ?></div>
            <?php endif; ?>
            <button type="submit" class="w-full py-3 rounded-xl brand-grad text-white font-bold text-sm hover:opacity-90 transition">Ver el informe</button>
        </form>
        <div class="mt-6 text-center text-slate-300 text-xs">Confidencial · Solo Bionext</div>
        <div class="mt-4 pt-4 border-t border-sky-400/15 text-center text-slate-300 text-xs">Desarrollado por <span class="text-sky-300 font-semibold">Creative Web</span></div>
    </div>
</div>
</body>
</html>
