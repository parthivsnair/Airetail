"""
API routes for Order operations.
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.services.order_service import OrderService
from app.schemas.order import OrderCreate, OrderResponse, OrderWithDetails, SalesSummary

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("/", response_model=List[OrderWithDetails])
async def get_orders(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    """Get all orders with pagination."""
    service = OrderService(db)
    return service.get_all_orders(skip, limit)


@router.get("/sales-summary", response_model=SalesSummary)
async def get_sales_summary(db: Session = Depends(get_db)):
    """Get comprehensive sales summary for admin dashboard."""
    service = OrderService(db)
    return service.get_sales_summary()


@router.get("/customer/{customer_id}", response_model=List[OrderWithDetails])
async def get_customer_orders(
    customer_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    """Get orders for a specific customer."""
    service = OrderService(db)
    return service.get_orders_by_customer(customer_id, skip, limit)


@router.get("/{order_id}", response_model=OrderWithDetails)
async def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific order by ID with full details."""
    service = OrderService(db)
    return service.get_order_by_id(order_id)


@router.post("/", response_model=OrderWithDetails, status_code=201)
async def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
):
    """Create a new order."""
    service = OrderService(db)
    return service.create_order(order)


@router.patch("/{order_id}/status", response_model=OrderResponse)
async def update_order_status(
    order_id: int,
    status: str = Query(..., description="Order status"),
    db: Session = Depends(get_db)
):
    """Update order status."""
    service = OrderService(db)
    return service.update_order_status(order_id, status)


@router.delete("/{order_id}")
async def delete_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    """Delete an order."""
    service = OrderService(db)
    return service.delete_order(order_id)
