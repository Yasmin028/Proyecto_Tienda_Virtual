from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
import os

from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from backend.database.db import create_db_and_tables
from backend.database.seed import seed_data
from backend.rate_limit import limiter
from backend.routers import auth, categories, products, cart

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    seed_data()
    yield


app = FastAPI(title="TRI TITAN NOVA API", version="1.0.0", lifespan=lifespan)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)

# Static image directories
app.mount(
    "/imagenes-productos",
    StaticFiles(directory=os.path.join(BASE_DIR, "Imagenes de productos")),
    name="product-images",
)
app.mount(
    "/imagenes-envios",
    StaticFiles(directory=os.path.join(BASE_DIR, "Imagenes de Entidades de envioss")),
    name="shipping",
)
app.mount(
    "/logo",
    StaticFiles(directory=os.path.join(BASE_DIR, "Logo tri titan nova")),
    name="logo",
)
app.mount(
    "/catalogo",
    StaticFiles(directory=os.path.join(BASE_DIR, "Catalogo")),
    name="catalogo",
)

# API routers
app.include_router(auth.router,       prefix="/api/auth",      tags=["auth"])
app.include_router(categories.router, prefix="/api/categorias", tags=["categorias"])
app.include_router(products.router,   prefix="/api/productos",  tags=["productos"])
app.include_router(cart.router,       prefix="/api/carrito",    tags=["carrito"])


FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

app.mount(
    "/components",
    StaticFiles(directory=os.path.join(FRONTEND_DIR, "components")),
    name="components",
)
app.mount(
    "/styles",
    StaticFiles(directory=os.path.join(FRONTEND_DIR, "styles")),
    name="styles",
)
app.mount(
    "/js",
    StaticFiles(directory=os.path.join(FRONTEND_DIR, "js")),
    name="js",
)


@app.get("/admin")
def serve_admin():
    return FileResponse(os.path.join(FRONTEND_DIR, "admin.html"))


@app.get("/")
def serve_index():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))
