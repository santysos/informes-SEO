#!/usr/bin/env python3
"""
Agrega un bloque corto de WhatsApp justo después de la introducción (antes del primer H2)
en los posts que más impresiones traen, sin tocar el texto. Medición: data-cta="blog-arriba".

Respaldo del contenido anterior en backups/post-{id}-antes-{fecha}.json.

  python3 cta_arriba.py --dry-run
  python3 cta_arriba.py
"""
import json, os, sys, html, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from publish_batch import req, bloque, wa_link, NAVY, VERDE

AQUI = os.path.dirname(os.path.abspath(__file__))
MARCA = "cw-cta-arriba"

POSTS = {
    13148: ("¿Necesitas el pin de carga de una laptop?",
            "Envíanos el número de parte o el modelo y te confirmamos el pin compatible y el precio de distribuidor.",
            "Hola, necesito un pin de carga para laptop. Este es el número de parte o modelo:"),
    13136: ("¿Necesitas un cargador para una laptop?",
            "Envíanos el modelo de la laptop o una foto del cargador original y te confirmamos el compatible y el precio de distribuidor.",
            "Hola, necesito un cargador para laptop. Este es el modelo:"),
}


def caja(titulo, texto, wa):
    return bloque(
        f'<div class="{MARCA}" style="border:1px solid #CBD5E1;border-left:5px solid {VERDE};border-radius:14px;'
        f'padding:18px 20px;margin:22px 0 28px;background:#F8FAFC;color:{NAVY}">'
        f'<p style="margin:0 0 4px;font-size:17px;font-weight:700">{html.escape(titulo)}</p>'
        f'<p style="margin:0 0 12px;color:#475569;line-height:1.5">{html.escape(texto)}</p>'
        f'<a href="{wa_link(wa)}" target="_blank" rel="noopener" data-cta="blog-arriba" '
        f'style="display:inline-block;padding:10px 20px;border-radius:10px;font-weight:600;text-decoration:none;'
        f'background:{VERDE};color:#fff;font-size:15px">Escríbenos por WhatsApp</a></div>')


def main(dry):
    hoy = datetime.date.today().isoformat()
    for pid, (t, x, wa) in POSTS.items():
        post = req(f"/wp/v2/posts/{pid}?context=edit&_fields=id,slug,content")
        raw = post["content"]["raw"]
        if MARCA in raw:
            print(pid, post["slug"], "ya tiene el bloque; no se toca")
            continue
        i = raw.find("<h2")
        if i < 0:
            print(pid, "sin H2; no se toca"); continue
        nuevo = raw[:i] + caja(t, x, wa) + raw[i:]
        print(pid, post["slug"], f"bloque en el carácter {i} de {len(raw)} ({round(i / len(raw) * 100)} %)")
        if dry:
            continue
        json.dump(post, open(os.path.join(AQUI, "backups", f"post-{pid}-antes-{hoy}.json"), "w"), ensure_ascii=False)
        req(f"/wp/v2/posts/{pid}", "POST", {"content": nuevo})
        print("   actualizado")


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
