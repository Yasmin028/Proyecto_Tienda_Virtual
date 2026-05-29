"""Copia imagenes del PDF al folder Catalogo/ con el nombre ref del producto.

Mapping:
- pagina 1, 2: 2 imagenes header (logo + banner)
- pagina 3 en adelante: 1 imagen header (logo)
- Productos en orden: pagina N producto M → imagen index (header + M)
"""
import shutil
from pathlib import Path

from backend.database.catalogo_pdf import PRODUCTS

ROOT = Path(__file__).parent
SRC = ROOT / "pdf_extracted" / "images"
DST = ROOT / "Catalogo"
DST.mkdir(exist_ok=True)

# Limpiar destino
for f in DST.glob("*"):
    f.unlink()

# Mapa de cuantos headers tiene cada pagina
HEADERS = {1: 2, 2: 2}

def find_image(page: int, pos: int) -> Path | None:
    headers = HEADERS.get(page, 1)
    target_idx = headers + pos  # 1-indexed
    # Buscar archivo con cualquier extension
    candidates = sorted(SRC.glob(f"p{page:02d}_{target_idx:02d}.*"))
    return candidates[0] if candidates else None

found = 0
missing = []
for prod in PRODUCTS:
    src = find_image(prod["page"], prod["pos"])
    if src is None:
        missing.append(prod["ref"])
        continue
    ext = src.suffix
    safe_ref = prod["ref"].replace("/", "_").replace(" ", "_")
    dst = DST / f"{safe_ref}{ext}"
    shutil.copy(src, dst)
    found += 1

print(f"Imagenes copiadas: {found}")
print(f"Productos sin imagen: {len(missing)}")
if missing:
    print(f"Refs: {missing}")
