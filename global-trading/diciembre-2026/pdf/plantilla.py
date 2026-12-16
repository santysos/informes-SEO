#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera la proforma de la seccion Maquinaria Pesada y el plan SEO Latinoamerica de Global Trading Asia en el formato oficial
de proforma de Creative Web: una sola hoja A4, sin carta de presentación.
"""
import os, base64

HERE = os.path.dirname(os.path.abspath(__file__))

# ─── Datos que se cambian a mano ────────────────────────────────────────────
PROFORMA   = "1-2-1343"
CLIENTE    = "Global Trading Asia — Galo Salamea"
FECHA      = "16 de diciembre de 2026"
VALIDEZ    = "30 días"
COBERTURA  = "6 meses"
TELEFONO   = ""
RENOVACION = ""

def _b64(nombre):
    ruta = os.path.join(HERE, "assets", nombre)
    with open(ruta, "rb") as f:
        return base64.b64encode(f.read()).decode()

ISO = _b64("iso-creativeweb.png")

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: 'Poppins', 'Helvetica Neue', Helvetica, Arial, sans-serif;
  color: #22344f; background: #fff;
  -webkit-print-color-adjust: exact; print-color-adjust: exact;
}
.hoja {
  width: 210mm; height: 297mm; padding: 10mm 13mm 8mm;
  position: relative; overflow: hidden;
  display: flex; flex-direction: column;
}
.marca {
  position: absolute; left: -18mm; top: 92mm; width: 150mm;
  opacity: .045; transform: rotate(-8deg); z-index: 0;
}
.capa { position: relative; z-index: 1; display: flex; flex-direction: column; flex: 1 1 auto; min-height: 0; }

/* cabecera */
.logo { display: flex; align-items: center; justify-content: center; gap: 4mm; margin-bottom: 4mm; }
.logo img { height: 10.5mm; }
.logo span { font-size: 25pt; font-weight: 500; letter-spacing: -.015em; color: #1b2a4e; }

.barra {
  background: #1668c1; color: #fff; text-align: center;
  padding: 2.7mm; border-radius: 1.2mm; margin-bottom: 4.5mm;
  font-size: 13.5pt; font-weight: 700; letter-spacing: .01em;
}

/* datos */
.datos { display: flex; justify-content: space-between; margin: 0 6mm 4.5mm; font-size: 10pt; }
.datos .col { display: grid; grid-template-columns: auto auto; gap: 2.2mm 4mm; }
.datos .k { font-weight: 600; text-align: right; white-space: nowrap; }
.datos .v { white-space: nowrap; }

/* tabla */
table.items { width: 100%; border-collapse: collapse; }
table.items th {
  background: #c9e3f7; border: .35mm solid #7fa9cc; color: #22344f;
  font-size: 9.5pt; font-weight: 500; padding: 2mm;
}
table.items td { border: .35mm solid #7fa9cc; padding: 1.7mm 4.5mm; vertical-align: middle; }
td.item  { width: 13mm; text-align: center; font-size: 10.5pt; }
td.valor { width: 27mm; text-align: center; font-size: 11.5pt; white-space: nowrap; }
td.desc  { font-size: 9pt; line-height: 1.36; }
td.desc b { font-size: 9.8pt; display: block; margin-bottom: 1mm; }

/* totales */
.cierre { display: flex; align-items: stretch; margin-top: -.35mm; }
.cierre .izq { flex: 1; border: .35mm solid #7fa9cc; border-right: 0; padding: 3mm 4.5mm; }
.cierre .izq h4 { font-size: 11pt; font-weight: 400; margin-bottom: 2.5mm; }
.cierre .izq p { font-size: 8pt; line-height: 1.55; color: #46586f; }
table.tot { border-collapse: collapse; width: 62mm; }
table.tot td { border: .35mm solid #7fa9cc; padding: 1.5mm 3mm; font-size: 10.5pt; }
table.tot td.et { border-left: 0; border-right: 0; text-align: right; }
table.tot td.nu { width: 27mm; text-align: center; white-space: nowrap; }
table.tot tr.total td { font-weight: 700; }

/* pie */
.pie { margin-top: auto; padding-top: 5mm; display: flex; align-items: flex-end; justify-content: space-between; }
.pie .firma { font-size: 11pt; line-height: 1.5; }
.pie .firma .rubrica {
  font-family: 'Great Vibes', cursive; color: #000; font-size: 26pt; line-height: 1;
  border-bottom: .3mm solid #22344f; padding: 0 2mm 1.5mm; margin-bottom: 1.5mm;
  display: block; width: fit-content;
}
.pie .cont { display: flex; align-items: center; gap: 4mm; }
.pie .cont .txt { text-align: right; font-size: 9.5pt; font-weight: 600; line-height: 1.55; border-right: .4mm solid #b9c6d6; padding-right: 4mm; }
.pie .cont img { height: 13mm; }
"""

def fila(letra, titulo, lineas, valor):
    cuerpo = "<br>".join(lineas)
    return f"""<tr>
      <td class="item">{letra}</td>
      <td class="desc"><b>{titulo}</b>{cuerpo}</td>
      <td class="valor">$ {valor}</td>
    </tr>"""

def totales(filas):
    out = ""
    for et, nu, cls in filas:
        out += f'<tr class="{cls}"><td class="et">{et}</td><td class="nu">{nu}</td></tr>'
    return out

def documento(numero, filas_items, filas_tot, nota):
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=Great+Vibes&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="hoja">
  <img class="marca" src="data:image/png;base64,{ISO}">
  <div class="capa">
    <div class="logo">
      <img src="data:image/png;base64,{ISO}">
      <span>creative web</span>
    </div>

    <div class="barra">PROFORMA # {numero}</div>

    <div class="datos">
      <div class="col">
        <div class="k">Cliente:</div><div class="v">{CLIENTE}</div>
        <div class="k">Fecha:</div><div class="v">{FECHA}</div>
      </div>
      <div class="col">
        <div class="k">Cobertura:</div><div class="v">{COBERTURA}</div>
        <div class="k">Tiempo de Validez:</div><div class="v">{VALIDEZ}</div>
      </div>
    </div>

    <table class="items">
      <thead><tr><th>&Iacute;tem</th><th>Descripci&oacute;n</th><th>Valor</th></tr></thead>
      <tbody>{filas_items}</tbody>
    </table>

    <div class="cierre">
      <div class="izq">
        <h4><b>PRECIOS SIN IVA</b></h4>
        <p>{nota}</p>
      </div>
      <table class="tot">{filas_tot}</table>
    </div>

    <div class="pie">
      <div class="firma"><div class="rubrica">Santiago O&ntilde;a S</div>Ing. Santiago O&ntilde;a S&aacute;nchez<br>CREATIVE WEB</div>
      <div class="cont">
        <div class="txt">
          info@creativeweb.com.ec<br>
          Modesto Jaramillo 3-60 y<br>
          Abd&oacute;n Calder&oacute;n 2do piso, Otavalo<br>
          099 917 4980 &ndash; 062 924 887
        </div>
        <img src="data:image/png;base64,{ISO}">
      </div>
    </div>
  </div>
</div>
</body></html>"""

# ─── Contenido de los ítems ─────────────────────────────────────────────────
ITEM_A = fila("a",
    "GLOBALTRADING.ASIA PREPARADA PARA MAQUINARIA",
    ["Secci&oacute;n de maquinaria pesada, una p&aacute;gina por equipo (11) y p&aacute;ginas para M&eacute;xico, Per&uacute;, Chile y Colombia"],
    "280.00")

ITEM_B = fila("b",
    "GERTEXEQUIPMENT.COM EN ESPA&Ntilde;OL E INGL&Eacute;S, LISTA PARA GOOGLE",
    ["Toda la p&aacute;gina en los dos idiomas; las 58 m&aacute;quinas con nombre y explicaci&oacute;n clara; WhatsApp y conteo de cotizaciones"],
    "580.00")

ITEM_C = fila("c",
    "ART&Iacute;CULOS DE MAQUINARIA EN GLOBALTRADING.ASIA &ndash; 6 MESES (UN SOLO PAGO)",
    ["20 art&iacute;culos al mes, 120 en total, e informe mensual de c&oacute;mo avanza la p&aacute;gina en Google",
     "Opci&oacute;n mensual: $ 150.00 por mes durante 6 meses ($ 900.00)"],
    "600.00")

ITEM_D = fila("d",
    "ART&Iacute;CULOS DE MAQUINARIA EN GERTEX &ndash; 6 MESES (UN SOLO PAGO)",
    ["20 art&iacute;culos al mes (10 en espa&ntilde;ol y 10 en ingl&eacute;s), 120 en total, e informe mensual",
     "Opci&oacute;n mensual: $ 150.00 por mes durante 6 meses ($ 900.00)"],
    "600.00")

NOTA = ("<b>Precio especial pagando todo al empezar:</b> las dos p&aacute;ginas $ 1,790.00 (se ahorra $ 270.00); "
        "solo globaltrading.asia, &iacute;tems a + c, $ 790.00; solo Gertex, &iacute;tems b + d, $ 1,050.00.<br>"
        "Por separado: a y b un solo pago al empezar; c y d $ 600.00 en un pago o $ 150.00 al inicio de cada mes. "
        "Listo en 6 semanas desde que recibamos el acceso y los datos. No incluye publicidad pagada, fotos o videos nuevos, ni el plan de Wix.")

DOCS = {
 "proforma": documento(
    PROFORMA, ITEM_A + ITEM_B + ITEM_C + ITEM_D,
    totales([("Subtotal:", "$ 2,060.00", ""), ("Descuento:", "$ 270.00", ""),
             ("IVA 15%:", "", ""), ("TOTAL SIN IVA:", "$ 1,790.00", "total")]),
    NOTA),
}

if __name__ == "__main__":
    for nombre, html in DOCS.items():
        ruta = os.path.join(HERE, nombre + ".html")
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(html)
