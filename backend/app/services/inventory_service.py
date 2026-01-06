"""
Service layer for Inventory business logic.
"""
from typing import List
from sqlalchemy.orm import Session
from app.repositories.inventory_repository import InventoryRepository
from app.schemas.inventory import InventoryCreate, InventoryUpdate, InventoryResponse
from fastapi import HTTPException, status


class InventoryService:
    """Service for Inventory business logic."""
    
    def __init__(self, db: Session):
        self.repository = InventoryRepository(db)
    
    def get_all_inventory(self, skip: int = 0, limit: int = 100) -> List[InventoryResponse]:
        """Get all inventory records."""
        inventory_items = self.repository.get_all(skip, limit)
        return [InventoryResponse.model_validate(i) for i in inventory_items]
    
    def get_inventory_by_id(self, inventory_id: int) -> InventoryResponse:
        """Get inventory by ID."""
        inventory = self.repository.get_by_id(inventory_id)
        if not inventory:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Inventory with ID {inventory_id} not found"
            )
        return InventoryResponse.model_validate(inventory)
    
    def get_inventory_by_product(self, product_id: int) -> InventoryResponse:
        """Get inventory for a specific product."""
        inventory = self.repository.get_by_product_id(product_id)
        if not inventory:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Inventory for product {product_id} not found"
            )
        return InventoryResponse.model_validate(inventory)
    
    def get_low_stock_items(self) -> List[InventoryResponse]:
        """Get inventory items with low stock."""
        inventory_items = self.repository.get_low_stock()
        return [InventoryResponse.model_validate(i) for i in inventory_items]
    
    def create_inventory(self, inventory_data: InventoryCreate) -> InventoryResponse:
        """Create a new inventory record."""
        inventory = self.repository.create(inventory_data)
        return InventoryResponse.model_validate(inventory)
    
    def update_inventory(self, inventory_id: int, inventory_data: InventoryUpdate) -> InventoryResponse:
        """Update an existing inventory record."""
        inventory = self.repository.update(inventory_id, inventory_data)
        if not inventory:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Inventory with ID {inventory_id} not found"
            )
        return InventoryResponse.model_validate(inventory)
    
    def adjust_inventory(self, product_id: int, quantity_change: int) -> InventoryResponse:
        """Adjust inventory quantity."""
        inventory = self.repository.update_quantity(product_id, quantity_change)
        if not inventory:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Inventory for product {product_id} not found"
            )
        return InventoryResponse.model_validate(inventory)
    
    def delete_inventory(self, inventory_id: int) -> dict:
        """Delete an inventory record."""
        success = self.repository.delete(inventory_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Inventory with ID {inventory_id} not found"
            )
        return {"message": "Inventory deleted successfully"}
