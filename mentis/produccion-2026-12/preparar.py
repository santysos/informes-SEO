"""Genera la versión publicable de psicomentis.com a partir del diseño aprobado.
Uso: python3 preparar.py  ->  sitio/ y psicomentis-web.zip (contenido listo para el document root)."""
import glob, os, re, shutil, datetime
AQUI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(AQUI, '..', 'diseno-web-octubre-2026')
OUT = os.path.join(AQUI, 'sitio')
DOM = 'https://www.psicomentis.com'

shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(SRC, OUT, ignore=shutil.ignore_patterns('.DS_Store', '.htaccess'))

FORM_JS = """
<script>
// El formulario abre WhatsApp de la sede elegida con los datos ya escritos
document.getElementById('form-contacto').addEventListener('submit', e => {
  e.preventDefault();
  const d = new FormData(e.target), sede = d.get('sede');
  const num = sede === 'Ibarra' ? '593996808999' : '593961351744';
  let t = `Hola, Mentis. Soy ${d.get('nombre')} y quisiera agendar una cita.\\nSede: ${sede}\\nServicio: ${d.get('servicio')}\\nMi teléfono: ${d.get('telefono')}`;
  if (d.get('mensaje').trim()) t += `\\n${d.get('mensaje').trim()}`;
  location.href = `https://wa.me/${num}?text=` + encodeURIComponent(t);
});
</script>
"""
def uno(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a))
    return s.replace(a, b)

shutil.copy(os.path.join(AQUI, 'medicion.js'), os.path.join(OUT, 'assets', 'medicion.js'))
urls = []
for ruta in sorted(glob.glob(OUT + '/*.html')):
    f = os.path.basename(ruta); s = open(ruta, encoding='utf-8').read()
    url = DOM + '/' + ('' if f == 'index.html' else f)
    en_revision = 'Borrador: pendiente de revisión clínica' in s
    s, n = re.subn(r'<meta name="robots"[^>]*>\s*<!-- borrador:.*?-->',
        ('<meta name="robots" content="noindex, follow">\n' if en_revision else '') +
        f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n<meta property="og:type" content="website">', s)
    assert n == 1, f
    s = s.replace('<meta property="og:image" content="img/', f'<meta property="og:image" content="{DOM}/img/')
    s = s.replace(' · <span class="review">Borrador: pendiente de revisión clínica</span>', '')
    s = s.replace(' · Ciudad por confirmar', '')
    s = re.sub(r'https://www\.mentispsicologiaecuador\.com/servicios/([\w-]+)/', DOM + r'/servicio-\1.html', s)
    s = s.replace('https://www.mentispsicologiaecuador.com', DOM)
    if f == 'privacidad.html':
        s = uno(s, ' <b>[Razón social y RUC por confirmar]</b>', '')
        s, n = re.subn(r'\s*<p class="fade"[^>]*>Borrador de texto:.*?</p>', '', s); assert n == 1
    if f == 'contacto.html':
        s = uno(s, '<form class="form fade" onsubmit="return false">', '<form class="form fade" id="form-contacto">')
        s = uno(s, '<input type="text" autocomplete="name">', '<input type="text" name="nombre" autocomplete="name" required>')
        s = uno(s, '<input type="tel" autocomplete="tel">', '<input type="tel" name="telefono" autocomplete="tel" required>')
        s = uno(s, '<label>Sede<select>', '<label>Sede<select name="sede">')
        s = uno(s, '<label>Servicio<select>', '<label>Servicio<select name="servicio">')
        s = uno(s, '<textarea></textarea>', '<textarea name="mensaje"></textarea>')
        s = uno(s, '<button class="btn">Enviar ', '<button class="btn">Enviar por WhatsApp ')
        s = uno(s, '</body>', FORM_JS + '</body>')
    s = uno(s, '</body>', '<script src="assets/medicion.js?v=1" defer></script>\n</body>')
    for malo in ('orrador', 'por confirmar', 'mentispsicologiaecuador.com'):
        assert malo not in s, (f, malo)
    if not en_revision: urls.append(url)
    open(ruta, 'w', encoding='utf-8').write(s)

hoy = datetime.date.today().isoformat()
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{u}</loc><lastmod>{hoy}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n')
# cPanel no ofrece «Forzar HTTPS» para este dominio: se hace aquí (sin tocar la validación del certificado)
open(OUT + '/.htaccess', 'w').write("""DirectoryIndex index.html
Options -Indexes
AddDefaultCharset UTF-8
AddType image/webp .webp

<IfModule mod_rewrite.c>
RewriteEngine On
RewriteCond %{REQUEST_URI} !^/\\.well-known/
RewriteCond %{HTTPS} !=on
RewriteCond %{HTTP:X-Forwarded-Proto} !=https
RewriteRule ^ https://www.psicomentis.com%{REQUEST_URI} [R=301,L]
RewriteCond %{REQUEST_URI} !^/\\.well-known/
RewriteCond %{HTTP_HOST} ^psicomentis\\.com$ [NC]
RewriteRule ^ https://www.psicomentis.com%{REQUEST_URI} [R=301,L]
</IfModule>
""")
z = os.path.join(AQUI, 'psicomentis-web.zip')
if os.path.exists(z): os.remove(z)
shutil.make_archive(z[:-4], 'zip', OUT)
print(len(glob.glob(OUT + '/*.html')), 'páginas;', len(urls), 'en sitemap')
