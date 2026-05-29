from typing import Optional
from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    __tablename__ = "users"
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    email: str = Field(unique=True, index=True)
    hashed_password: str
    rol: str = Field(default="cliente")
    activo: bool = Field(default=True)
    must_change_password: bool = Field(default=False)
    telefono: Optional[str] = None
    direccion: Optional[str] = None
