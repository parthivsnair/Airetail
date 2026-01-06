"""
Pydantic schemas for Order and OrderItem entities.
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from decimal import Decimal
from datetime import datetime


class OrderItemBase(BaseModel):
    """Base order item schema."""
    product_id: int
    quantity: int = Field(..., gt=0)
    price: Decimal = Field(..., gt=0)


class OrderItemCreate(BaseModel):
    """Schema for creating an order item."""
    product_id: int
    quantity: int = Field(..., gt=0)


class OrderItemResponse(OrderItemBase):
    """Schema for order item response."""
    id: int
    order_id: int
    
    class Config:
        from_attributes = True


class OrderItemWithProduct(OrderItemResponse):
    """Order item with product details."""
    product_name: Optional[str] = None
    product_category: Optional[str] = None
    
    class Config:
        from_attributes = True


class OrderBase(BaseModel):
    """Base order schema."""
    customer_id: int
    shipping_address: Optional[str] = Field(None, max_length=200)


class OrderCreate(OrderBase):
    """Schema for creating an order."""
    items: List[OrderItemCreate] = Field(..., min_length=1)


class OrderUpdate(BaseModel):
    """Schema for updating an order."""
    status: Optional[str] = None
    shipping_address: Optional[str] = Field(None, max_length=200)


class OrderResponse(BaseModel):
    """Schema for order response."""
    id: int
    customer_id: int
    order_date: datetime
    total: Decimal
    status: str
    shipping_address: Optional[str] = None
    
    class Config:
        from_attributes = True


class OrderWithItems(OrderResponse):
    """Order response with items."""
    items: List[OrderItemResponse] = []
    
    class Config:
        from_attributes = True


class OrderWithDetails(OrderResponse):
    """Order response with full details."""
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    items: List[OrderItemWithProduct] = []
    
    class Config:
        from_attributes = True


class SalesSummary(BaseModel):
    """Sales summary schema."""
    total_orders: int
    total_revenue: Decimal
    average_order_value: Decimal
    top_products: List[dict]
    orders_by_status: dict
    revenue_by_category: dict
