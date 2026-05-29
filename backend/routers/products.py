from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlmodel import Session, select
from urllib.parse import quote
import os, shutil, uuid

from backend.database.db import get_session
from backend.models.product import Product
from backend.models.category import Category
from backend.schemas.product import ProductCreate, ProductUpdate, ProductRead
from backend.routers.auth import require_admin

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMAGES_DIR = os.path.join(BASE_DIR, "Imagenes de productos")

router = APIRouter()


def enrich(p: Product, session: Session) -> dict:
    cat = session.get(Category, p.categoria_id) if p.categoria_id else None
    d = {
        "id": p.id, "ref": p.ref, "nombre": p.nombre,
        "descripcion": p.descripcion, "imagen": quote(p.imagen, safe='/') if p.imagen else None,
        "precio": p.precio, "estado": p.estado, "categoria_id": p.categoria_id,
        "categoria_nombre": cat.nombre if cat else None,
        "categoria_icono": cat.icono if cat else None,
        "categoria_slug": cat.slug if cat else None,
    }
    return d


@router.get("", response_model=List[ProductRead])
def get_products(
    cat: Optional[str] = None,
    q: Optional[str] = None,
    session: Session = Depends(get_session),
):
    query = select(Product).where(Product.estado == True)
    if cat and cat != "todos":
        cat_obj = session.exec(select(Category).where(Category.slug == cat)).first()
        if cat_obj:
            query = query.where(Product.categoria_id == cat_obj.id)
    products = session.exec(query).all()
    if q:
        q_lower = q.lower()
        products = [p for p in products if q_lower in p.nombre.lower() or q_lower in p.ref.lower()]
    return [enrich(p, session) for p in products]


@router.get("/admin-list", response_model=List[ProductRead])
def get_all_products(session: Session = Depends(get_session), _=Depends(require_admin)):
    products = session.exec(select(Product)).all()
    return [enrich(p, session) for p in products]


@router.post("", response_model=ProductRead)
def create_product(data: ProductCreate, session: Session = Depends(get_session), _=Depends(require_admin)):
    existing = session.exec(select(Product).where(Product.ref == data.ref)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Ya existe un producto con esa referencia")
    product = Product(**data.model_dump())
    session.add(product)
    session.commit()
    session.refresh(product)
    return enrich(product, session)


@router.put("/{product_id}", response_model=ProductRead)
def update_product(product_id: int, data: ProductUpdate, session: Session = Depends(get_session), _=Depends(require_admin)):
    product = session.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(product, field, value)
    session.commit()
    session.refresh(product)
    return enrich(product, session)


@router.delete("/{product_id}")
def delete_product(product_id: int, session: Session = Depends(get_session), _=Depends(require_admin)):
    product = session.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    session.delete(product)
    session.commit()
    return {"ok": True}


@router.post("/upload-imagen")
async def upload_imagen(file: UploadFile = File(...), _=Depends(require_admin)):
    ext = os.path.splitext(file.filename or "")[1].lower()
    if ext not in [".jpg", ".jpeg", ".png", ".webp", ".gif"]:
        raise HTTPException(status_code=400, detail="Formato no permitido. Use jpg, png, webp o gif.")
    filename = f"{uuid.uuid4()}{ext}"
    filepath = os.path.join(IMAGES_DIR, filename)
    with open(filepath, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return {"imagen": f"/imagenes-productos/{filename}"}
