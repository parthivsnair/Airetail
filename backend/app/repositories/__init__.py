"""Repositories module - Database access layer."""
from .product_repository import ProductRepository
from .inventory_repository import InventoryRepository
from .customer_repository import CustomerRepository
from .order_repository import OrderRepository

__all__ = [
    "ProductRepository",
    "InventoryRepository",
    "CustomerRepository",
    "OrderRepository"
]
