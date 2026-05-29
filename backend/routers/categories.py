from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from backend.database.db import get_session
from backend.models.category import Category
from backend.schemas.category import CategoryCreate, CategoryUpdate, CategoryRead
from backend.routers.auth import require_admin

router = APIRouter()


@router.get("", response_model=List[CategoryRead])
def get_categories(session: Session = Depends(get_session)):
    return session.exec(select(Category).where(Category.activo == True)).all()


@router.get("/all", response_model=List[CategoryRead])
def get_all_categories(session: Session = Depends(get_session), _=Depends(require_admin)):
    return session.exec(select(Category)).all()


@router.post("", response_model=CategoryRead)
def create_category(data: CategoryCreate, session: Session = Depends(get_session), _=Depends(require_admin)):
    existing = session.exec(select(Category).where(Category.slug == data.slug)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Ya existe una categoría con ese slug")
    cat = Category(**data.model_dump())
    session.add(cat)
    session.commit()
    session.refresh(cat)
    return cat


@router.put("/{cat_id}", response_model=CategoryRead)
def update_category(cat_id: int, data: CategoryUpdate, session: Session = Depends(get_session), _=Depends(require_admin)):
    cat = session.get(Category, cat_id)
    if not cat:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(cat, field, value)
    session.commit()
    session.refresh(cat)
    return cat


@router.delete("/{cat_id}")
def delete_category(cat_id: int, session: Session = Depends(get_session), _=Depends(require_admin)):
    cat = session.get(Category, cat_id)
    if not cat:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    session.delete(cat)
    session.commit()
    return {"ok": True}
