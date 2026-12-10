"""Fotos del cliente -> WebP listos para el blog (enero 2027).
Destacada: 1200x800 (3:2). Interna: 1100x733 (3:2). Sin metadatos, cwebp q80 -m 6.
Uso: python3 optimizar_fotos.py  (lee ~/Downloads/Blog Ene 2027)"""
import os, subprocess, tempfile
from PIL import Image, ImageOps
SRC = os.path.expanduser("~/Downloads/Blog Ene 2027")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
# archivo, salida, tamaño, centro vertical del recorte (0-1, solo si hay que recortar alto)
FOTOS = [
    ("Multitecnologia VyV 15 años.jpg",        "vyv-15-anos-importador-tecnologia",       (1200, 800), .5),
    ("multitecnologia 15 años 2.jpeg",         "vyv-15-anos-historia-linea-tiempo",       (1100, 733), .55),
    ("Multitecnologia 15 años 3.jpg",          "vyv-15-anos-evento-clientes-quito",       (1100, 733), .5),
    ("TIANDY 2.jpg",                           "marcas-vyv-stand-tiandy-evento",          (1200, 800), .5),
    ("Deltatech en el sector corporativo 2.jpg","deltatech-accesorios-empresas",          (1200, 800), .5),
    ("Deltatech en el sector corporativo 1.jpg","deltatech-sector-corporativo-clientes",  (1100, 733), .5),
    ("TIANDY Ecuador.jpg",                     "tiandy-ecuador-camaras-nvr",              (1200, 800), .5),
    ("Tiandy en Ecuador 3.jpg",                "tiandy-ecuador-camara-bala",              (1100, 733), .5),
    ("Tiandy en Ecuador 2.jpg",                "camaras-ip-tiandy-domo-turret",           (1200, 800), .5),
    ("BLOG Reloj biométrico CONTROL ID.jpg",   "reloj-biometrico-control-id-asistencia",  (1200, 800), .5),
    ("Control ID.jpg",                         "control-id-terminal-reconocimiento-facial",(1100, 733), .5),
    ("Cable HDMI, DisplayPort o VGA.webp",     "cable-hdmi-displayport-vga-deltatech",    (1024, 683), .5),
    ("AUDIFONO CALL CENTER.jpeg",              "audifonos-call-center-vt",                (1200, 800), .62),
]
os.makedirs(OUT, exist_ok=True)
for src, name, (w, h), cy in FOTOS:
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, src))).convert("RGB")
    W, H = im.size; r = w / h
    if W / H > r:   # sobra ancho: recorte centrado
        nw = int(H * r); x = (W - nw) // 2; im = im.crop((x, 0, x + nw, H))
    else:           # sobra alto: recorte alrededor de cy
        nh = int(W / r); y = min(max(int(H * cy - nh / 2), 0), H - nh); im = im.crop((0, y, W, y + nh))
    im = im.resize((w, h), Image.LANCZOS)
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as t:
        im.save(t.name)
    dst = os.path.join(OUT, name + ".webp")
    subprocess.run(["cwebp", "-quiet", "-q", "80", "-m", "6", "-sharp_yuv", "-metadata", "none", t.name, "-o", dst], check=True)
    os.unlink(t.name)
    print(f"{os.path.getsize(os.path.join(SRC, src))/1e6:6.1f} MB -> {os.path.getsize(dst)/1e3:5.0f} KB  {w}x{h}  {name}.webp")
