"""Regenera productos.json (catálogo público vía Store API) y enlaces.json (categorías, marcas y posts)."""
import json, time, urllib.request, os
UA = {"User-Agent": "Mozilla/5.0 (Macintosh) Chrome/141 Safari/537.36"}
S = "https://multitecnologiavyv.com"
def get(u):
    for i in range(4):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read())
        except Exception as e: print("reintento", e); time.sleep(20)
    raise SystemExit("falló " + u)
prods, pg = [], 1
while True:
    d = get(f"{S}/wp-json/wc/store/v1/products?per_page=100&page={pg}")
    for p in d:
        prods.append({"id": p["id"], "name": p["name"], "url": p["permalink"], "sku": p["sku"],
                      "cats": [c["name"] for c in p["categories"]], "img": (p["images"][0]["src"] if p["images"] else ""),
                      "stock": "instock" if p["is_in_stock"] else "outofstock"})
    print(pg, len(d)); 
    if len(d) < 100: break
    pg += 1; time.sleep(3)
json.dump(prods, open("productos.json", "w"), ensure_ascii=False, indent=0)
cats, pg = [], 1
while True:
    d = get(f"{S}/wp-json/wc/store/v1/products/categories?per_page=100&page={pg}")
    cats += [{"name": c["name"], "url": c["permalink"], "count": c["count"]} for c in d]
    if len(d) < 100: break
    pg += 1
marcas = []
for m in ["deltatech","tiandy","control-id","kingspec","aplus","lb-link","vt","1hora","rapoo","aoc","ampxl"]:
    u = f"{S}/marca/{m}/"
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)
        if r.status == 200 and r.geturl().rstrip("/") == u.rstrip("/"): marcas.append({"name": m, "url": u})
        else: print("marca redirige", m, r.geturl())
    except Exception as e: print("marca no existe", m, e)
    time.sleep(2)
mapa = json.load(open("mapa-urls.json"))
posts = [{"slug": p["slug"], "url": p["link"]} for p in mapa if p["status"] == "publish"]
fut = [p["slug"] for p in mapa if p["status"] == "future"]
json.dump({"categorias": cats, "marcas": marcas, "posts": posts, "programados_dic": fut}, open("enlaces.json", "w"), ensure_ascii=False, indent=1)
print(len(prods), "productos", sum(p["stock"]=="instock" and bool(p["img"]) for p in prods), "usables;", len(cats), "cats;", marcas)
