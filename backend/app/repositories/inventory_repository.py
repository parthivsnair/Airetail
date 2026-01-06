"""
Repository for Inventory database operations.
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.inventory import Inventory
from app.schemas.inventory import InventoryCreate, InventoryUpdate


class InventoryRepository:
    """Repository for Inventory entity database operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Inventory]:
        """Get all inventory records with pagination."""
        return self.db.query(Inventory).offset(skip).limit(limit).all()
    
    def get_by_id(self, inventory_id: int) -> Optional[Inventory]:
        """Get inventory by ID."""
        return self.db.query(Inventory).filter(Inventory.id == inventory_id).first()
    
    def get_by_product_id(self, product_id: int) -> Optional[Inventory]:
        """Get inventory for a specific product."""
        return self.db.query(Inventory).filter(Inventory.product_id == product_id).first()
    
    def get_low_stock(self) -> List[Inventory]:
        """Get inventory items with low stock (below reorder level)."""
        return self.db.query(Inventory).filter(
            Inventory.quantity <= Inventory.reorder_level
        ).all()
    
    def create(self, inventory_data: InventoryCreate) -> Inventory:
        """Create a new inventory record."""
        inventory = Inventory(**inventory_data.model_dump())
        self.db.add(inventory)
        self.db.commit()
        self.db.refresh(inventory)
        return inventory
    
    def update(self, inventory_id: int, inventory_data: InventoryUpdate) -> Optional[Inventory]:
        """Update an existing inventory record."""
        inventory = self.get_by_id(inventory_id)
        if not inventory:
            return None
        
        update_data = inventory_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(inventory, field, value)
        
        self.db.commit()
        self.db.refresh(inventory)
        return inventory
    
    def update_quantity(self, product_id: int, quantity_change: int) -> Optional[Inventory]:
        """Update inventory quantity (add or subtract)."""
        inventory = self.get_by_product_id(product_id)
        if not inventory:
            return None
        
        inventory.quantity += quantity_change
        if inventory.quantity < 0:
            inventory.quantity = 0
        
        self.db.commit()
        self.db.refresh(inventory)
        return inventory
    
    def delete(self, inventory_id: int) -> bool:
        """Delete an inventory record."""
        inventory = self.get_by_id(inventory_id)
        if not inventory:
            return False
        
        self.db.delete(inventory)
        self.db.commit()
        return True
