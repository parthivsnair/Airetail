"""
Service layer for Order business logic.
"""
from typing import List
from sqlalchemy.orm import Session
from app.repositories.order_repository import OrderRepository
from app.schemas.order import (
    OrderCreate, OrderResponse, OrderWithItems, OrderWithDetails, SalesSummary
)
from fastapi import HTTPException, status


class OrderService:
    """Service for Order business logic."""
    
    def __init__(self, db: Session):
        self.repository = OrderRepository(db)
    
    def get_all_orders(self, skip: int = 0, limit: int = 100) -> List[OrderWithDetails]:
        """Get all orders with details."""
        orders = self.repository.get_all(skip, limit)
        return self._convert_to_order_details(orders)
    
    def get_order_by_id(self, order_id: int) -> OrderWithDetails:
        """Get order by ID with full details."""
        order = self.repository.get_by_id(order_id)
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Order with ID {order_id} not found"
            )
        return self._convert_to_order_details([order])[0]
    
    def get_orders_by_customer(self, customer_id: int, skip: int = 0, limit: int = 100) -> List[OrderWithDetails]:
        """Get orders for a specific customer."""
        orders = self.repository.get_by_customer(customer_id, skip, limit)
        return self._convert_to_order_details(orders)
    
    def create_order(self, order_data: OrderCreate) -> OrderWithDetails:
        """Create a new order."""
        order = self.repository.create(order_data)
        # Refresh to get relationships
        order = self.repository.get_by_id(order.id)
        return self._convert_to_order_details([order])[0]
    
    def update_order_status(self, order_id: int, status: str) -> OrderResponse:
        """Update order status."""
        order = self.repository.update_status(order_id, status)
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Order with ID {order_id} not found"
            )
        return OrderResponse.model_validate(order)
    
    def delete_order(self, order_id: int) -> dict:
        """Delete an order."""
        success = self.repository.delete(order_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Order with ID {order_id} not found"
            )
        return {"message": "Order deleted successfully"}
    
    def get_sales_summary(self) -> SalesSummary:
        """Get comprehensive sales summary for analytics."""
        summary_data = self.repository.get_sales_summary()
        return SalesSummary(**summary_data)
    
    def _convert_to_order_details(self, orders: List) -> List[OrderWithDetails]:
        """Convert Order models to OrderWithDetails schemas."""
        result = []
        for order in orders:
            order_dict = {
                'id': order.id,
                'customer_id': order.customer_id,
                'order_date': order.order_date,
                'total': order.total,
                'status': order.status,
                'shipping_address': order.shipping_address,
                'customer_name': order.customer.name if order.customer else None,
                'customer_email': order.customer.email if order.customer else None,
                'items': [
                    {
                        'id': item.id,
                        'order_id': item.order_id,
                        'product_id': item.product_id,
                        'quantity': item.quantity,
                        'price': item.price,
                        'product_name': item.product.name if item.product else None,
                        'product_category': item.product.category if item.product else None
                    }
                    for item in order.items
                ]
            }
            result.append(OrderWithDetails(**order_dict))
        return result
