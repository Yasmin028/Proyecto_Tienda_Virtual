from typing import Optional
from pydantic import BaseModel


class CategoryCreate(BaseModel):
    nombre: str
    slug: str
    icono: Optional[str] = None
    descripcion: Optional[str] = None


class CategoryUpdate(BaseModel):
    nombre: Optional[str] = None
    icono: Optional[str] = None
    descripcion: Optional[str] = None
    activo: Optional[bool] = None


class CategoryRead(BaseModel):
    id: int
    nombre: str
    slug: str
    icono: Optional[str] = None
    descripcion: Optional[str] = None
    activo: bool

    model_config = {"from_attributes": True}
