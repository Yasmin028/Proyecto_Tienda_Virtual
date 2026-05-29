from typing import Optional
from pydantic import BaseModel, model_validator


class UserCreate(BaseModel):
    nombre: str
    email: str
    email_confirm: str
    password: str

    @model_validator(mode="after")
    def emails_match(self):
        if self.email != self.email_confirm:
            raise ValueError("Los correos no coinciden")
        return self


class UserLogin(BaseModel):
    email: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    rol: str
    nombre: str
    id: int
    must_change_password: bool = False


class PasswordChange(BaseModel):
    actual: str
    nueva: str


class UserRead(BaseModel):
    id: int
    nombre: str
    email: str
    rol: str
    activo: bool

    model_config = {"from_attributes": True}
