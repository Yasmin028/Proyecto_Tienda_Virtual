"""Re-mapea imágenes del PDF a productos por proximidad Y entre la imagen y el texto que contiene la ref.

Estrategia:
1. Identifica la altura del banner Tri Titan Nova en cada página (imagen grande pegada al tope).
2. Para cada producto, encuentra la Y del block de texto con la ref.
3. Reúne TODAS las imágenes cuyo Y_center está cerca de esa Y (rango ±55px).
4. Calcula la bbox combinada y la renderiza con clip — pero corta arriba si entra al banner.
"""
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import fitz
from backend.database.catalogo_pdf import PRODUCTS

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "docs" / "catalogo_Tritannova (1).pdf"
DST = ROOT / "Catalogo"
DST.mkdir(exist_ok=True)

for f in DST.glob("*"):
    f.unlink()

doc = fitz.open(str(PDF))

# Detectar xrefs reutilizados en muchas páginas → son template (banner Tri Titan Nova)
xref_count = defaultdict(int)
for i in range(doc.page_count):
    for im in doc[i].get_image_info(xrefs=True):
        if "xref" in im and im["xref"] > 0:
            xref_count[im["xref"]] += 1
TEMPLATE_XREFS = {xref for xref, n in xref_count.items() if n > 3}

by_page = defaultdict(list)
for p in PRODUCTS:
    by_page[p["page"]].append(p)

matched, unmatched = 0, []

for page_num, prods in by_page.items():
    page = doc[page_num - 1]

    # Banner = xrefs reutilizados a través de páginas (template Tri Titan)
    all_imgs = [im for im in page.get_image_info(xrefs=True) if "bbox" in im]
    # Excluir banner + imágenes degeneradas (slivers/divisores: alto<25 o ancho<25)
    def is_real_image(im):
        bb = im["bbox"]
        w, h = bb[2] - bb[0], bb[3] - bb[1]
        if im.get("xref") in TEMPLATE_XREFS:
            return False
        if w < 25 or h < 25:
            return False
        return True
    images = [im for im in all_imgs if is_real_image(im)]

    # ── Y del texto que contiene la ref ──
    blocks = page.get_text("blocks")
    ref_y = {}
    for prod in prods:
        ref = prod["ref"].upper()
        variants = [ref, ref.split("-")[0], ref.replace("-", "").replace(" ", "")]
        variants = [v for v in variants if len(v) >= 3]
        best = None
        for v in variants:
            for b in blocks:
                if v in b[4].upper():
                    best = (b[1] + b[3]) / 2
                    break
            if best is not None:
                break
        if best is not None:
            ref_y[prod["ref"]] = best

    # ── Para cada producto, agrupar imágenes vecinas ──
    sorted_prods = sorted(prods, key=lambda p: p["pos"])
    used = set()
    for i, prod in enumerate(sorted_prods):
        ref = prod["ref"]
        safe_ref = ref.replace("/", "_").replace(" ", "_")

        if ref in ref_y:
            text_y = ref_y[ref]
        else:
            # fallback: y aproximada por pos ordinal
            text_y = 96 + (prod["pos"] - 1) * 107

        # candidatos: imágenes no usadas, ventana ±55 px de la Y del texto
        in_window = []
        for im in images:
            if im["xref"] in used:
                continue
            ycenter = (im["bbox"][1] + im["bbox"][3]) / 2
            if abs(ycenter - text_y) <= 55:
                in_window.append(im)

        if not in_window:
            candidates = [im for im in images if im["xref"] not in used]
            if not candidates:
                unmatched.append((page_num, ref, "sin imagen disponible"))
                continue
            best = min(candidates, key=lambda im: abs((im["bbox"][1] + im["bbox"][3]) / 2 - text_y))
        else:
            # tomar la imagen de mayor área (la principal del producto)
            best = max(in_window, key=lambda im: (im["bbox"][2] - im["bbox"][0]) * (im["bbox"][3] - im["bbox"][1]))

        used.add(best["xref"])

        # Extraer bytes raw (sin background del PDF)
        try:
            info = doc.extract_image(best["xref"])
            out = DST / f"{safe_ref}.{info['ext']}"
            out.write_bytes(info["image"])
        except Exception as e:
            unmatched.append((page_num, ref, f"extract_image fallo: {e}"))
            continue
        matched += 1

doc.close()

print(f"Imágenes mapeadas: {matched}")
print(f"Productos sin imagen: {len(unmatched)}")
for pn, ref, why in unmatched[:20]:
    print(f"  pág {pn} · {ref} · {why}")
