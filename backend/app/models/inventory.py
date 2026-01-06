"""
SQLAlchemy ORM model for Inventory entity.
"""
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base


class Inventory(Base):
    """Inventory model for tracking product stock."""
    
    __tablename__ = "inventory"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False, unique=True)
    quantity = Column(Integer, nullable=False, default=0)
    warehouse_location = Column(String(100))
    reorder_level = Column(Integer, default=10)
    
    # Relationships
    product = relationship("Product", back_populates="inventory")
    
    def __repr__(self):
        return f"<Inventory(product_id={self.product_id}, quantity={self.quantity})>"
