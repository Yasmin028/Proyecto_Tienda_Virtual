"""Configuración centralizada — lee variables de entorno (.env)."""
import os
import secrets
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def _bool(name: str, default: bool = False) -> bool:
    return os.getenv(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


def _int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, str(default)))
    except ValueError:
        return default


def _list(name: str, default: str = "") -> list[str]:
    raw = os.getenv(name, default)
    return [item.strip() for item in raw.split(",") if item.strip()]


ENVIRONMENT = os.getenv("ENVIRONMENT", "development").lower()
IS_PROD = ENVIRONMENT == "production"

# JWT — en dev se genera uno efímero si falta; en prod es obligatorio
_jwt_env = os.getenv("JWT_SECRET", "").strip()
if not _jwt_env:
    if IS_PROD:
        raise RuntimeError(
            "JWT_SECRET es obligatorio en producción. "
            "Configúralo en .env (genera con: python -c \"import secrets; print(secrets.token_urlsafe(64))\")"
        )
    _jwt_env = secrets.token_urlsafe(64)
    print("⚠️  JWT_SECRET no configurado — usando valor efímero solo para desarrollo.")

JWT_SECRET = _jwt_env
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
JWT_EXPIRE_MINUTES = _int("JWT_EXPIRE_MINUTES", 60 * 24 * 7)

# Admin inicial
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@tritannova.com")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")
ADMIN_NOMBRE = os.getenv("ADMIN_NOMBRE", "Administrador")

# WhatsApp
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "573013896861")

# CORS
CORS_ORIGINS = _list("CORS_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000")

# Base de datos
DATABASE_URL = os.getenv("DATABASE_URL", "").strip()
if not DATABASE_URL:
    DATABASE_URL = f"sqlite:///{BASE_DIR / 'tritannova.db'}"

# URL pública
PUBLIC_URL = os.getenv("PUBLIC_URL", "http://localhost:8000").rstrip("/")

# Wompi
WOMPI_PUBLIC_KEY = os.getenv("WOMPI_PUBLIC_KEY", "")
WOMPI_PRIVATE_KEY = os.getenv("WOMPI_PRIVATE_KEY", "")
WOMPI_EVENTS_SECRET = os.getenv("WOMPI_EVENTS_SECRET", "")
WOMPI_INTEGRITY_SECRET = os.getenv("WOMPI_INTEGRITY_SECRET", "")
WOMPI_ENV = os.getenv("WOMPI_ENV", "sandbox").lower()
WOMPI_API_BASE = (
    "https://production.wompi.co/v1"
    if WOMPI_ENV == "production"
    else "https://sandbox.wompi.co/v1"
)
WOMPI_ENABLED = bool(WOMPI_PUBLIC_KEY and WOMPI_PRIVATE_KEY)

# Subidas
UPLOAD_MAX_MB = _int("UPLOAD_MAX_MB", 5)
UPLOAD_MAX_BYTES = UPLOAD_MAX_MB * 1024 * 1024
