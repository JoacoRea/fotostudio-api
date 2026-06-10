from pydantic import BaseModel, EmailStr, Field
from enum import Enum
from datetime import date


class EstadoSesion(str, Enum):
    AGENDADA = "agendada"
    REALIZADA = "realizada"
    ENTREGADA = "entregada"
    CANCELADA = "cancelada"


class Cliente(BaseModel):
    id: int
    nombre: str = Field(min_length=2, max_length=100)
    email: EmailStr
    telefono: str | None = None


class Sesion(BaseModel):
    id: int
    cliente_id: int
    tipo: str = Field(description="Ej: book, producto, evento, retrato")
    fecha: date
    precio: float = Field(gt=0)
    estado: EstadoSesion = EstadoSesion.AGENDADA