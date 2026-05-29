"""Extrae texto e imagenes del catalogo PDF para identificar productos."""
import pdfplumber
import json
from pathlib import Path

PDF = Path(__file__).parent / "catalogo_Tritannova (1).pdf"
OUT_DIR = Path(__file__).parent / "pdf_extracted"
OUT_DIR.mkdir(exist_ok=True)

pages_data = []
with pdfplumber.open(PDF) as pdf:
    print(f"Total paginas: {len(pdf.pages)}")
    for i, page in enumerate(pdf.pages):
        text = page.extract_text() or ""
        pages_data.append({"page": i + 1, "text": text})
        print(f"\n===== PAGINA {i+1} =====")
        print(text[:2000])

with open(OUT_DIR / "pages.json", "w", encoding="utf-8") as f:
    json.dump(pages_data, f, ensure_ascii=False, indent=2)

print(f"\nGuardado en {OUT_DIR / 'pages.json'}")
