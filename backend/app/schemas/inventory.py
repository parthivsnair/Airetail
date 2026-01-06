"""
Pydantic schemas for Inventory entity.
"""
from pydantic import BaseModel, Field
from typing import Optional


class InventoryBase(BaseModel):
    """Base inventory schema."""
    product_id: int
    quantity: int = Field(..., ge=0)
    warehouse_location: Optional[str] = Field(None, max_length=100)
    reorder_level: int = Field(default=10, ge=0)


class InventoryCreate(InventoryBase):
    """Schema for creating inventory."""
    pass


class InventoryUpdate(BaseModel):
    """Schema for updating inventory."""
    quantity: Optional[int] = Field(None, ge=0)
    warehouse_location: Optional[str] = Field(None, max_length=100)
    reorder_level: Optional[int] = Field(None, ge=0)


class InventoryResponse(InventoryBase):
    """Schema for inventory response."""
    id: int
    
    class Config:
        from_attributes = True
