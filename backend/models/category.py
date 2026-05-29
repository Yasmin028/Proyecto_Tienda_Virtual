from typing import Optional
from sqlmodel import Field, SQLModel


class Category(SQLModel, table=True):
    __tablename__ = "categories"
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    slug: str = Field(unique=True, index=True)
    icono: Optional[str] = None
    descripcion: Optional[str] = None
    activo: bool = Field(default=True)
