"""
Repository for Order database operations.
"""
from typing import List, Optional
from datetime import datetime, timedelta
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func, desc
from app.models.order import Order, OrderItem
from app.models.product import Product
from app.schemas.order import OrderCreate


class OrderRepository:
    """Repository for Order entity database operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Order]:
        """Get all orders with pagination."""
        return self.db.query(Order).options(
            joinedload(Order.items).joinedload(OrderItem.product),
            joinedload(Order.customer)
        ).order_by(desc(Order.order_date)).offset(skip).limit(limit).all()
    
    def get_by_id(self, order_id: int) -> Optional[Order]:
        """Get order by ID with items and customer."""
        return self.db.query(Order).options(
            joinedload(Order.items).joinedload(OrderItem.product),
            joinedload(Order.customer)
        ).filter(Order.id == order_id).first()
    
    def get_by_customer(self, customer_id: int, skip: int = 0, limit: int = 100) -> List[Order]:
        """Get orders for a specific customer."""
        return self.db.query(Order).options(
            joinedload(Order.items).joinedload(OrderItem.product)
        ).filter(Order.customer_id == customer_id).order_by(
            desc(Order.order_date)
        ).offset(skip).limit(limit).all()
    
    def get_recent(self, days: int = 30) -> List[Order]:
        """Get recent orders within specified days."""
        cutoff_date = datetime.now() - timedelta(days=days)
        return self.db.query(Order).filter(
            Order.order_date >= cutoff_date
        ).order_by(desc(Order.order_date)).all()
    
    def create(self, order_data: OrderCreate) -> Order:
        """Create a new order with items."""
        # Calculate total
        total = sum(
            item.quantity * self._get_product_price(item.product_id)
            for item in order_data.items
        )
        
        # Create order
        order = Order(
            customer_id=order_data.customer_id,
            total=total,
            shipping_address=order_data.shipping_address
        )
        self.db.add(order)
        self.db.flush()  # Get order ID
        
        # Create order items
        for item_data in order_data.items:
            price = self._get_product_price(item_data.product_id)
            order_item = OrderItem(
                order_id=order.id,
                product_id=item_data.product_id,
                quantity=item_data.quantity,
                price=price
            )
            self.db.add(order_item)
        
        self.db.commit()
        self.db.refresh(order)
        return order
    
    def update_status(self, order_id: int, status: str) -> Optional[Order]:
        """Update order status."""
        order = self.get_by_id(order_id)
        if not order:
            return None
        
        order.status = status
        self.db.commit()
        self.db.refresh(order)
        return order
    
    def delete(self, order_id: int) -> bool:
        """Delete an order."""
        order = self.get_by_id(order_id)
        if not order:
            return False
        
        self.db.delete(order)
        self.db.commit()
        return True
    
    def get_sales_summary(self):
        """Get comprehensive sales summary."""
        # Total orders and revenue
        total_stats = self.db.query(
            func.count(Order.id).label('total_orders'),
            func.sum(Order.total).label('total_revenue')
        ).first()
        
        # Orders by status
        orders_by_status = dict(
            self.db.query(Order.status, func.count(Order.id))
            .group_by(Order.status).all()
        )
        
        # Revenue by category
        revenue_by_category = dict(
            self.db.query(
                Product.category,
                func.sum(OrderItem.quantity * OrderItem.price)
            ).join(OrderItem).group_by(Product.category).all()
        )
        
        # Top products
        top_products = self.db.query(
            Product.name,
            func.sum(OrderItem.quantity).label('total_quantity'),
            func.sum(OrderItem.quantity * OrderItem.price).label('total_revenue')
        ).join(OrderItem).group_by(Product.name).order_by(
            desc('total_revenue')
        ).limit(10).all()
        
        return {
            'total_orders': total_stats.total_orders or 0,
            'total_revenue': float(total_stats.total_revenue or 0),
            'average_order_value': float(total_stats.total_revenue / total_stats.total_orders) if total_stats.total_orders else 0,
            'orders_by_status': orders_by_status,
            'revenue_by_category': {k: float(v) for k, v in revenue_by_category.items()},
            'top_products': [
                {
                    'name': p.name,
                    'quantity': p.total_quantity,
                    'revenue': float(p.total_revenue)
                }
                for p in top_products
            ]
        }
    
    def _get_product_price(self, product_id: int) -> float:
        """Helper to get product price."""
        product = self.db.query(Product).filter(Product.id == product_id).first()
        return float(product.price) if product else 0.0
