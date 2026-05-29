"""Parsea productos del PDF, asocia imagen por orden, y genera JSON limpio."""
import re
import json
from pathlib import Path

ROOT = Path(__file__).parent
PAGES = json.loads((ROOT / "pdf_extracted" / "pages.json").read_text(encoding="utf-8"))
IMG_DIR = ROOT / "pdf_extracted" / "images"

# Regex: linea de producto debe contener un precio
PRICE_RE = re.compile(r"\$\s*([\d\s.]+)")

def parse_price(text):
    m = PRICE_RE.search(text)
    if not m:
        return None
    raw = m.group(1).replace(" ", "").replace(".", "")
    try:
        return int(raw)
    except ValueError:
        return None

def parse_page(text):
    """Cada producto puede ocupar varias lineas. Se separa por la linea con $."""
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    products = []
    buffer = []
    for line in lines:
        buffer.append(line)
        if "$" in line:
            block = " ".join(buffer)
            buffer = []
            price = parse_price(block)
            if price is None or price < 1000:
                continue
            # quitar el precio y la cantidad de caja
            cleaned = PRICE_RE.sub("", block).strip()
            # quitar numeros sueltos al final (cantidad caja mayor) y precio numerico
            # patron: "<ref> <nombre> <color(s)> <numero_caja>"
            products.append({"raw": block.strip(), "cleaned": cleaned, "price": price})
    return products

all_products = []
for page_data in PAGES:
    pno = page_data["page"]
    if pno == 1:
        # primera pagina tiene cabecera
        text = page_data["text"].replace("IMAGEN REFERENCIA PRODUCTO COLOR CAJA MAYOR", "")
    else:
        text = page_data["text"]
    prods = parse_page(text)
    # Asociar imagenes de la misma pagina en orden
    imgs = sorted(IMG_DIR.glob(f"p{pno:02d}_*"))
    # Algunas paginas tienen mas imagenes que productos (logo, etc) — saltar las primeras si excede
    extra = len(imgs) - len(prods)
    if extra > 0:
        imgs = imgs[extra:]  # asume que las extras son al inicio (logo arriba)
    for i, prod in enumerate(prods):
        img = imgs[i].name if i < len(imgs) else None
        prod["page"] = pno
        prod["image"] = img
        all_products.append(prod)

print(f"Total productos parseados: {len(all_products)}")
out = ROOT / "pdf_extracted" / "products_raw.json"
out.write_text(json.dumps(all_products, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Guardado en {out}")

# Imprimir muestra
for p in all_products[:10]:
    print(f"  - {p['cleaned'][:60]:60s} ${p['price']:>8} img={p['image']}")
