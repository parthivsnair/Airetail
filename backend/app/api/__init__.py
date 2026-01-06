"""API routes module."""
from .auth import router as auth_router
from .products import router as products_router
from .inventory import router as inventory_router
from .customers import router as customers_router
from .orders import router as orders_router

__all__ = [
    "auth_router",
    "products_router",
    "inventory_router",
    "customers_router",
    "orders_router"
]
