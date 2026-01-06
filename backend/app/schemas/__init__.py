"""Schemas module - Pydantic models for request/response."""
from .user import UserCreate, UserUpdate, UserResponse
from .product import ProductCreate, ProductUpdate, ProductResponse, ProductWithInventory
from .inventory import InventoryCreate, InventoryUpdate, InventoryResponse
from .customer import CustomerCreate, CustomerUpdate, CustomerResponse
from .order import (
    OrderCreate, OrderUpdate, OrderResponse, OrderWithItems, OrderWithDetails,
    OrderItemCreate, OrderItemResponse, OrderItemWithProduct, SalesSummary
)
from .auth import LoginRequest, LoginResponse

__all__ = [
    "UserCreate", "UserUpdate", "UserResponse",
    "ProductCreate", "ProductUpdate", "ProductResponse", "ProductWithInventory",
    "InventoryCreate", "InventoryUpdate", "InventoryResponse",
    "CustomerCreate", "CustomerUpdate", "CustomerResponse",
    "OrderCreate", "OrderUpdate", "OrderResponse", "OrderWithItems", "OrderWithDetails",
    "OrderItemCreate", "OrderItemResponse", "OrderItemWithProduct", "SalesSummary",
    "LoginRequest", "LoginResponse"
]
