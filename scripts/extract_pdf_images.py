"""Extrae imagenes grandes (productos) del PDF, en orden vertical por pagina."""
import fitz
from pathlib import Path

PDF = Path(__file__).parent / "catalogo_Tritannova (1).pdf"
OUT_DIR = Path(__file__).parent / "pdf_extracted" / "images"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# limpiar
for f in OUT_DIR.glob("*"):
    f.unlink()

doc = fitz.open(PDF)
total = 0
for pno in range(len(doc)):
    page = doc[pno]
    images = page.get_images(full=True)
    blocks = []
    seen = set()
    for img in images:
        xref = img[0]
        if xref in seen:
            continue
        seen.add(xref)
        try:
            rects = page.get_image_rects(xref)
            if not rects:
                continue
            rect = rects[0]
            w, h = rect.width, rect.height
            # Filtrar tamanos muy pequenos (logos, iconos)
            if w < 50 or h < 50:
                continue
            blocks.append((rect.y0, rect.x0, xref, w, h))
        except Exception as e:
            print(f"err pagina {pno+1} xref {xref}: {e}")
    blocks.sort(key=lambda b: (b[0], b[1]))
    for idx, (y, x, xref, w, h) in enumerate(blocks):
        base = doc.extract_image(xref)
        ext = base["ext"]
        fname = OUT_DIR / f"p{pno+1:02d}_{idx+1:02d}.{ext}"
        with open(fname, "wb") as f:
            f.write(base["image"])
        total += 1
    print(f"pagina {pno+1}: {len(blocks)} imagenes")

print(f"\nTotal imagenes grandes: {total}")
