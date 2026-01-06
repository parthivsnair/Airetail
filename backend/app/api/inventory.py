"""
API routes for Inventory operations.
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.services.inventory_service import InventoryService
from app.schemas.inventory import InventoryCreate, InventoryUpdate, InventoryResponse

router = APIRouter(prefix="/inventory", tags=["Inventory"])


@router.get("/", response_model=List[InventoryResponse])
async def get_inventory(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    """Get all inventory records with pagination."""
    service = InventoryService(db)
    return service.get_all_inventory(skip, limit)


@router.get("/low-stock", response_model=List[InventoryResponse])
async def get_low_stock(db: Session = Depends(get_db)):
    """Get inventory items with low stock."""
    service = InventoryService(db)
    return service.get_low_stock_items()


@router.get("/product/{product_id}", response_model=InventoryResponse)
async def get_inventory_by_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    """Get inventory for a specific product."""
    service = InventoryService(db)
    return service.get_inventory_by_product(product_id)


@router.get("/{inventory_id}", response_model=InventoryResponse)
async def get_inventory_item(
    inventory_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific inventory record by ID."""
    service = InventoryService(db)
    return service.get_inventory_by_id(inventory_id)


@router.post("/", response_model=InventoryResponse, status_code=201)
async def create_inventory(
    inventory: InventoryCreate,
    db: Session = Depends(get_db)
):
    """Create a new inventory record."""
    service = InventoryService(db)
    return service.create_inventory(inventory)


@router.put("/{inventory_id}", response_model=InventoryResponse)
async def update_inventory(
    inventory_id: int,
    inventory: InventoryUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing inventory record."""
    service = InventoryService(db)
    return service.update_inventory(inventory_id, inventory)


@router.patch("/adjust/{product_id}", response_model=InventoryResponse)
async def adjust_inventory(
    product_id: int,
    quantity_change: int = Query(..., description="Positive to add, negative to subtract"),
    db: Session = Depends(get_db)
):
    """Adjust inventory quantity for a product."""
    service = InventoryService(db)
    return service.adjust_inventory(product_id, quantity_change)


@router.delete("/{inventory_id}")
async def delete_inventory(
    inventory_id: int,
    db: Session = Depends(get_db)
):
    """Delete an inventory record."""
    service = InventoryService(db)
    return service.delete_inventory(inventory_id)
