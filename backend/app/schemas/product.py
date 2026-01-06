"""
Pydantic schemas for Product entity.
"""
from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal


class ProductBase(BaseModel):
    """Base product schema."""
    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field(..., min_length=1, max_length=100)
    price: Decimal = Field(..., gt=0)
    description: Optional[str] = None
    sku: str = Field(..., min_length=1, max_length=50)
    image_url: Optional[str] = Field(None, max_length=500)


class ProductCreate(ProductBase):
    """Schema for creating a product."""
    pass


class ProductUpdate(BaseModel):
    """Schema for updating a product."""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    category: Optional[str] = Field(None, min_length=1, max_length=100)
    price: Optional[Decimal] = Field(None, gt=0)
    description: Optional[str] = None
    sku: Optional[str] = Field(None, min_length=1, max_length=50)


class ProductResponse(ProductBase):
    """Schema for product response."""
    id: int
    
    class Config:
        from_attributes = True


class ProductWithInventory(ProductResponse):
    """Product response with inventory information."""
    quantity: Optional[int] = None
    warehouse_location: Optional[str] = None
    
    class Config:
        from_attributes = True
