from typing import Optional
from sqlmodel import Field, SQLModel


class Product(SQLModel, table=True):
    __tablename__ = "products"
    id: Optional[int] = Field(default=None, primary_key=True)
    ref: str = Field(unique=True, index=True)
    nombre: str
    descripcion: Optional[str] = None
    imagen: Optional[str] = None
    precio: float = Field(default=0.0)
    estado: bool = Field(default=True)
    categoria_id: Optional[int] = Field(default=None, foreign_key="categories.id")
