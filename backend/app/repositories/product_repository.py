"""
Repository for Product database operations.
Follows repository pattern for clean separation of data access.
"""
from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from app.models.product import Product
from app.models.inventory import Inventory
from app.schemas.product import ProductCreate, ProductUpdate


class ProductRepository:
    """Repository for Product entity database operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Product]:
        """Get all products with pagination."""
        return self.db.query(Product).offset(skip).limit(limit).all()
    
    def get_by_id(self, product_id: int) -> Optional[Product]:
        """Get product by ID."""
        return self.db.query(Product).filter(Product.id == product_id).first()
    
    def get_by_category(self, category: str) -> List[Product]:
        """Get products by category."""
        return self.db.query(Product).filter(Product.category == category).all()
    
    def get_with_inventory(self, skip: int = 0, limit: int = 100) -> List[Product]:
        """Get products with inventory information."""
        return self.db.query(Product).options(
            joinedload(Product.inventory)
        ).offset(skip).limit(limit).all()
    
    def create(self, product_data: ProductCreate) -> Product:
        """Create a new product."""
        product = Product(**product_data.model_dump())
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product
    
    def update(self, product_id: int, product_data: ProductUpdate) -> Optional[Product]:
        """Update an existing product."""
        product = self.get_by_id(product_id)
        if not product:
            return None
        
        update_data = product_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(product, field, value)
        
        self.db.commit()
        self.db.refresh(product)
        return product
    
    def delete(self, product_id: int) -> bool:
        """Delete a product."""
        product = self.get_by_id(product_id)
        if not product:
            return False
        
        self.db.delete(product)
        self.db.commit()
        return True
    
    def search(self, query: str) -> List[Product]:
        """Search products by name or category."""
        search_pattern = f"%{query}%"
        return self.db.query(Product).filter(
            (Product.name.ilike(search_pattern)) | 
            (Product.category.ilike(search_pattern))
        ).all()
