#!/usr/bin/env python3
"""Títulos y descripciones Yoast de los 11 posts de mayo (2026-12-24). Respaldo en antes/yoast-posts-mayo.json.
Prueba con uno, lo verifica en vivo y solo entonces sigue. --revertir restaura el respaldo."""
import html, json, os, re, sys, time, urllib.request
from arreglos import api, PROD
AQUI = os.path.dirname(os.path.abspath(__file__)); RESP = os.path.join(AQUI, "antes", "yoast-posts-mayo.json")
KT, KD = "_yoast_wpseo_title", "_yoast_wpseo_metadesc"
N = {
631: ("Fertilizante para banano en Ecuador: cómo elegirlo", "Qué fertilizante necesita el banano en cada etapa, cómo influye el suelo de su finca y cuándo conviene aplicar al suelo o a la hoja."),
636: ("Bioestimulantes para papa en la sierra: cuándo aplicarlos", "Qué es un bioestimulante de verdad, en qué etapas de la papa conviene aplicarlo y cómo empezar en su finca de la sierra ecuatoriana."),
645: ("Quelatos o sulfatos: cuál absorbe mejor su cultivo", "En qué se diferencian un quelato y un sulfato, cuándo usar cada uno para corregir hierro, zinc o manganeso y cómo elegir sin gastar de más."),
653: ("Elicitores agrícolas: qué son y cuándo aplicarlos", "Cómo un elicitor activa las defensas naturales de la planta, qué tipos hay, cuándo aplicarlo y por qué es un complemento y no un reemplazo."),
659: ("Suelos ácidos en la sierra: qué enmienda usar y cuándo", "Cómo reconocer un suelo ácido en la sierra ecuatoriana, qué tipos de enmienda existen, cómo calcular la dosis y cuándo aplicarla."),
664: ("Fertilización foliar en cacao: qué aplicar y cuándo", "Qué nutrientes responden mejor por la hoja en cacao, calendario de aplicación, cómo preparar la mezcla y los errores que le quitan efecto."),
669: ("Deficiencia de hierro en cultivos: síntomas y corrección", "Hojas jóvenes amarillas con nervaduras verdes: cómo reconocer la falta de hierro, no confundirla con manganeso o nitrógeno y corregirla."),
675: ("Asesoría técnica agrícola en Imbabura: cómo elegir bien", "Qué hace un buen asesor agrícola, cómo cobra, cómo evaluarlo antes de contratarlo y por qué conviene que conozca la zona de Imbabura."),
680: ("Calendario agrícola Ecuador: qué aplicar en cada época", "Cuándo aplicar bioestimulantes, abono foliar y enmiendas en banano, papa, cacao y café, según las lluvias de la costa y la sierra."),
689: ("5 errores al fertilizar en la costa y cómo evitarlos", "Fertilizar antes de una lluvia fuerte, al mediodía o sin corregir la acidez cuesta dinero. Cinco errores comunes en la costa y cómo evitarlos."),
698: ("Productos agrícolas formulados en Ecuador: sus ventajas", "La diferencia entre envasar y formular en Ecuador, qué ventajas tiene para su cultivo y cómo evaluar a una empresa formuladora."),
}
def vivo(link):
    t = urllib.request.urlopen(urllib.request.Request(link + "?v=" + str(int(time.time())), headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read().decode()
    g = lambda r: html.unescape((re.findall(r, t) or [""])[0])
    return g(r"<title>(.*?)</title>"), g(r'name="description" content="(.*?)"')
def poner(i, t, d):
    r = api(PROD, f"/wp/v2/posts/{i}?_fields=id,link,modified,status", {"meta": {KT: t, KD: d}})
    if "_error" in r: sys.exit(f"{i} ERROR {r}")
    return r
if __name__ == "__main__":
    for i, (t, d) in N.items(): assert len(t) <= 60 and 110 <= len(d) <= 155, (i, len(t), len(d))
    if "--revertir" in sys.argv:
        for i, m in json.load(open(RESP)).items(): poner(i, m[KT], m[KD]); print("revertido", i)
        sys.exit()
    if not os.path.exists(RESP):
        L = api(PROD, "/wp/v2/posts?context=edit&per_page=20&_fields=id,meta,title&include=" + ",".join(map(str, N)))
        assert len(L) == len(N)
        for p in L: assert KT in p["meta"], ("Yoast no expuesto por REST", list(p["meta"]))
        json.dump({p["id"]: {KT: p["meta"][KT], KD: p["meta"][KD], "titulo": p["title"]["raw"]} for p in L}, open(RESP, "w"), ensure_ascii=False, indent=1)
    for i in sorted(N, key=lambda x: x != 698):  # el de menos impresiones va primero, como prueba
        r = poner(i, *N[i]); v = vivo(r["link"]); ok = v == N[i]
        print(i, r["status"], "OK" if ok else f"DISTINTO {v}", flush=True)
        if not ok: sys.exit("detenido")
