import urllib.parse
from typing import List, Literal
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

WA = "573013896861"

ENVIO_BOGOTA_CONTRAENTREGA = 10000
MODALIDAD_LABELS = {
    "anticipado": "Pago anticipado · Envío gratis en Bogotá",
    "contraentrega": "Contraentrega Bogotá · Envío $10.000",
}


class CartItem(BaseModel):
    nombre: str
    ref: str
    cantidad: int
    precio: float


class CheckoutData(BaseModel):
    nombre: str
    contacto: str
    direccion: str
    modalidad: Literal["anticipado", "contraentrega"]
    observaciones: str = ""
    items: List[CartItem]


@router.post("/checkout-link")
def generate_checkout_link(data: CheckoutData):
    subtotal = sum(item.precio * item.cantidad for item in data.items)
    envio = ENVIO_BOGOTA_CONTRAENTREGA if data.modalidad == "contraentrega" else 0
    total = subtotal + envio

    lines = [
        "🛒 *NUEVO PEDIDO — TRI TITAN NOVA*",
        "",
        f"👤 *Cliente:* {data.nombre}",
        f"📱 *Contacto:* {data.contacto}",
        f"📍 *Dirección:* {data.direccion}",
        f"💳 *Modalidad:* {MODALIDAD_LABELS[data.modalidad]}",
    ]
    if data.observaciones:
        lines.append(f"📝 *Observaciones:* {data.observaciones}")
    lines += ["", "*Productos pedidos:*"]
    for item in data.items:
        sub = item.precio * item.cantidad
        lines.append(f"• {item.nombre} — x{item.cantidad} = ${sub:,.0f}")
    lines += [
        "",
        f"Subtotal productos: ${subtotal:,.0f}",
        f"Envío: ${envio:,.0f}" + (" (gratis)" if envio == 0 else ""),
        f"💰 *TOTAL: ${total:,.0f} COP*",
    ]
    msg = urllib.parse.quote("\n".join(lines))
    return {"url": f"https://wa.me/{WA}?text={msg}", "total": total, "envio": envio}
