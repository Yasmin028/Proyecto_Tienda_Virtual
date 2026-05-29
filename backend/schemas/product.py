from typing import Optional
from pydantic import BaseModel


class ProductCreate(BaseModel):
    ref: str
    nombre: str
    descripcion: Optional[str] = None
    imagen: Optional[str] = None
    precio: float = 0.0
    estado: bool = True
    categoria_id: Optional[int] = None


class ProductUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    imagen: Optional[str] = None
    precio: Optional[float] = None
    estado: Optional[bool] = None
    categoria_id: Optional[int] = None


class ProductRead(BaseModel):
    id: int
    ref: str
    nombre: str
    descripcion: Optional[str] = None
    imagen: Optional[str] = None
    precio: float
    estado: bool
    categoria_id: Optional[int] = None
    categoria_nombre: Optional[str] = None
    categoria_icono: Optional[str] = None
    categoria_slug: Optional[str] = None

    model_config = {"from_attributes": True}
