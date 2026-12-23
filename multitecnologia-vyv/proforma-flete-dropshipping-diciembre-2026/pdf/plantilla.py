#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera la cotizacion de flete automatico y dropshipping de Multitecnologia VYV en el formato oficial
de proforma de Creative Web: una sola hoja A4, sin carta de presentación.
"""
import os, base64

HERE = os.path.dirname(os.path.abspath(__file__))

# ─── Datos que se cambian a mano ────────────────────────────────────────────
PROFORMA   = "1-2-1345"
CLIENTE    = "Multitecnología VYV"
FECHA      = "23 de diciembre de 2026"
VALIDEZ    = "30 días"
COBERTURA  = "10 a 12 semanas"
TELEFONO   = ""
RENOVACION = "PAGO ÚNICO"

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
  width: 210mm; height: 297mm; padding: 8mm 13mm 8mm;
  position: relative; overflow: hidden;
  display: flex; flex-direction: column;
}
.marca {
  position: absolute; left: -18mm; top: 92mm; width: 150mm;
  opacity: .045; transform: rotate(-8deg); z-index: 0;
}
.capa { position: relative; z-index: 1; display: flex; flex-direction: column; flex: 1 1 auto; min-height: 0; }

/* cabecera */
.logo { display: flex; align-items: center; justify-content: center; gap: 4mm; margin-bottom: 3mm; }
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
table.items td { border: .35mm solid #7fa9cc; padding: 1mm 4mm; vertical-align: middle; }
td.item  { width: 13mm; text-align: center; font-size: 10.5pt; }
td.valor { width: 27mm; text-align: center; font-size: 11.5pt; white-space: nowrap; }
td.desc  { font-size: 8.1pt; line-height: 1.27; }
td.desc b { font-size: 9pt; display: block; margin-bottom: .5mm; }

/* totales */
.cierre { display: flex; align-items: stretch; margin-top: -.35mm; }
.cierre .izq { flex: 1; border: .35mm solid #7fa9cc; border-right: 0; padding: 3mm 4.5mm; }
.cierre .izq h4 { font-size: 11pt; font-weight: 400; margin-bottom: 2.5mm; }
.cierre .izq p { font-size: 7.6pt; line-height: 1.4; color: #46586f; }
table.tot { border-collapse: collapse; width: 62mm; }
table.tot td { border: .35mm solid #7fa9cc; padding: 1mm 3mm; font-size: 10pt; }
table.tot td.et { border-left: 0; border-right: 0; text-align: right; }
table.tot td.nu { width: 27mm; text-align: center; white-space: nowrap; }
table.tot tr.total td { font-weight: 700; }

/* pie */
.pie { margin-top: auto; padding-top: 4mm; display: flex; align-items: flex-end; justify-content: space-between; }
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
ITEM_A = fila("a", "FLETE AUTOM&Aacute;TICO DE SERVIENTREGA EN LA TIENDA",
    ["<u>C&aacute;lculo:</u> flete seg&uacute;n el peso del carrito y el trayecto de la ciudad de entrega, con la tarifa vigente de VYV m&aacute;s IVA y sin seguro",
     "<u>Cobro:</u> el valor se suma al total de todos los pedidos web enviados por Servientrega. Se mantiene el env&iacute;o gratis en Quito desde $ 120 + IVA",
     "<u>GSC:</u> el flete se env&iacute;a como l&iacute;nea del pedido con el c&oacute;digo OS10",
     "<u>Pesos:</u> carga del peso de los productos desde el Excel de VYV, por SKU, y regla para productos sin peso",
     "Tarifas editables desde la administraci&oacute;n, pruebas con pedidos reales y gu&iacute;a breve para su equipo"],
    "284.50")

ITEM_B = fila("b",
    "CANAL DE DROPSHIPPING PARA REVENDEDORES",
    ["<u>Central en la tienda de VYV:</u> selecci&oacute;n de productos disponibles, revendedores autorizados con llave de acceso, costo de cada revendedor seg&uacute;n su grupo de precios, stock con margen de seguridad de 2 unidades, avisos autom&aacute;ticos de cambios y panel de control",
     "<u>Conector para WooCommerce</u> (tienda del revendedor): importaci&oacute;n de productos con fotos y variaciones, regla de ganancia, stock y costo sincronizados",
     "<u>Pedidos autom&aacute;ticos:</u> la venta del revendedor crea el pedido en VYV con su precio y el flete, con entrega al revendedor o al comprador final; control de duplicados y de stock, env&iacute;o ciego, estado y gu&iacute;a de vuelta",
     "<u>Conexi&oacute;n abierta (API)</u> documentada para revendedores con otras plataformas",
     "Piloto con un revendedor, manual para VYV, manual para el revendedor y una capacitaci&oacute;n"],
    "1,128.75")

ITEM_C = fila("c",
    "OPCIONAL &ndash; AJUSTE DE LA CONEXI&Oacute;N CON GSC",
    ["El stock que env&iacute;a GSC respeta las unidades apartadas por pedidos web a&uacute;n no facturados (evita vender m&aacute;s de lo disponible)"],
    "183.60")

ITEM_D = fila("d",
    "OPCIONAL &ndash; T&Eacute;RMINOS DEL PROGRAMA DE DROPSHIPPING",
    ["Borrador de las condiciones para revendedores: pagos, env&iacute;os, devoluciones, garant&iacute;a y uso de fotos. Se recomienda revisi&oacute;n legal final"],
    "118.40")

ITEM_E = fila("e",
    "OPCIONAL &ndash; ALTA ASISTIDA DE UN REVENDEDOR",
    ["Instalaci&oacute;n y configuraci&oacute;n del conector en la tienda WooCommerce de un revendedor. Valor por tienda"],
    "36.25")

ITEM_F = fila("f",
    "OPCIONAL &ndash; MANTENIMIENTO MENSUAL",
    ["Monitoreo de la central, actualizaciones de compatibilidad del conector y soporte a VYV. Valor por mes, desde la entrega"],
    "46.80")

NOTA = ("Forma de pago: 70 % al aprobar y 30 % a la entrega. Plazo estimado desde la aprobaci&oacute;n y la entrega del Excel "
        "con SKU y peso y de las respuestas pendientes. Los &iacute;tems c, d, e y f son opcionales y no est&aacute;n sumados en el total. "
        "<br>"
        "No incluye flete por peso de otros transportistas ni Gal&aacute;pagos, gu&iacute;as desde la tienda, conectores para Shopify, "
        "Tiendanube o Mercado Libre, soporte a tiendas de revendedores, pasarela de pago ni cambios dentro de GSC.")

DOCS = {
 "cotizacion": documento(
    PROFORMA, ITEM_A + ITEM_B + ITEM_C + ITEM_D + ITEM_E + ITEM_F,
    totales([("Subtotal:", "$ 1,413.25", ""), ("Descuento:", "", ""),
             ("IVA 15%:", "", ""), ("TOTAL SIN IVA:", "$ 1,413.25", "total")]),
    NOTA),
}

if __name__ == "__main__":
    for nombre, html in DOCS.items():
        ruta = os.path.join(HERE, nombre + ".html")
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(html)
        print("  escrito:", nombre + ".html")
