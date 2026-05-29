"""Seed de la base de datos — carga categorias, productos del catalogo PDF, y admin inicial."""
from pathlib import Path
from sqlmodel import Session, select
import bcrypt as _bcrypt

from backend.config import ADMIN_EMAIL, ADMIN_NOMBRE, ADMIN_PASSWORD
from backend.database.db import engine
from backend.database.catalogo_pdf import CATEGORIES, PRODUCTS
from backend.models.user import User
from backend.models.category import Category
from backend.models.product import Product


def _hash(password: str) -> str:
    return _bcrypt.hashpw(password.encode(), _bcrypt.gensalt()).decode()


def _image_path(ref: str) -> str | None:
    """Devuelve la ruta servida para la imagen del producto, si existe."""
    catalogo_dir = Path(__file__).resolve().parent.parent.parent / "Catalogo"
    safe_ref = ref.replace("/", "_").replace(" ", "_")
    for ext in (".jpeg", ".jpg", ".png", ".webp"):
        if (catalogo_dir / f"{safe_ref}{ext}").exists():
            return f"/catalogo/{safe_ref}{ext}"
    return None


def seed_data() -> None:
    with Session(engine) as session:
        # ── ADMIN ──
        admin = session.exec(select(User).where(User.email == ADMIN_EMAIL)).first()
        if not admin:
            session.add(User(
                nombre=ADMIN_NOMBRE,
                email=ADMIN_EMAIL,
                hashed_password=_hash(ADMIN_PASSWORD),
                rol="admin",
                activo=True,
            ))

        # ── CATEGORIAS ──
        cat_map: dict[str, int] = {}
        for cat_def in CATEGORIES:
            cat = session.exec(select(Category).where(Category.slug == cat_def["slug"])).first()
            if not cat:
                cat = Category(
                    nombre=cat_def["nombre"],
                    slug=cat_def["slug"],
                    icono=cat_def["icono"],
                    descripcion=cat_def.get("descripcion"),
                    activo=True,
                )
                session.add(cat)
                session.flush()
            else:
                cat.nombre = cat_def["nombre"]
                cat.icono = cat_def["icono"]
                cat.descripcion = cat_def.get("descripcion")
            cat_map[cat_def["slug"]] = cat.id

        # ── PRODUCTOS ──
        existing_refs = {p.ref for p in session.exec(select(Product)).all()}
        catalogo_refs = {p["ref"] for p in PRODUCTS}

        # Productos en BD que ya no estan en el PDF: desactivarlos (no borrar para no perder historial)
        for prod in session.exec(select(Product)).all():
            if prod.ref not in catalogo_refs:
                prod.estado = False

        for prod_def in PRODUCTS:
            ref = prod_def["ref"]
            categoria_id = cat_map.get(prod_def["cat"])
            imagen = _image_path(ref)
            descripcion = prod_def.get("descripcion", "")
            color = prod_def.get("color", "")
            if color and color.lower() != "multicolor":
                descripcion = f"{descripcion}\n\nColor / Variantes: {color}".strip()

            prod = session.exec(select(Product).where(Product.ref == ref)).first()
            if prod is None:
                session.add(Product(
                    ref=ref,
                    nombre=prod_def["nombre"],
                    descripcion=descripcion,
                    imagen=imagen,
                    precio=float(prod_def["precio"]),
                    estado=True,
                    categoria_id=categoria_id,
                ))
            else:
                prod.nombre = prod_def["nombre"]
                prod.descripcion = descripcion
                # Solo sobreescribir imagen si no la editaron a otra ruta
                if not prod.imagen or prod.imagen.startswith("/catalogo/") or prod.imagen.startswith("/imagenes-productos/"):
                    prod.imagen = imagen
                prod.precio = float(prod_def["precio"])
                prod.estado = True
                prod.categoria_id = categoria_id

        session.commit()
    print(f"Seed completo: {len(PRODUCTS)} productos del catalogo, {len(CATEGORIES)} categorias.")
