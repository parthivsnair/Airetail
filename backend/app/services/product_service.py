"""
Service layer for Product business logic.
Services orchestrate business operations and call repositories.
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse, ProductWithInventory
from fastapi import HTTPException, status


class ProductService:
    """Service for Product business logic."""
    
    def __init__(self, db: Session):
        self.repository = ProductRepository(db)
    
    def get_all_products(self, skip: int = 0, limit: int = 100) -> List[ProductResponse]:
        """Get all products."""
        products = self.repository.get_all(skip, limit)
        return [ProductResponse.model_validate(p) for p in products]
    
    def get_products_with_inventory(self, skip: int = 0, limit: int = 100) -> List[ProductWithInventory]:
        """Get products with inventory information."""
        products = self.repository.get_with_inventory(skip, limit)
        result = []
        for p in products:
            product_dict = {
                'id': p.id,
                'name': p.name,
                'category': p.category,
                'price': p.price,
                'description': p.description,
                'sku': p.sku,
                'quantity': p.inventory.quantity if p.inventory else 0,
                'warehouse_location': p.inventory.warehouse_location if p.inventory else None
            }
            result.append(ProductWithInventory(**product_dict))
        return result
    
    def get_product_by_id(self, product_id: int) -> ProductResponse:
        """Get product by ID."""
        product = self.repository.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with ID {product_id} not found"
            )
        return ProductResponse.model_validate(product)
    
    def get_products_by_category(self, category: str) -> List[ProductResponse]:
        """Get products by category."""
        products = self.repository.get_by_category(category)
        return [ProductResponse.model_validate(p) for p in products]
    
    def create_product(self, product_data: ProductCreate) -> ProductResponse:
        """Create a new product."""
        product = self.repository.create(product_data)
        return ProductResponse.model_validate(product)
    
    def update_product(self, product_id: int, product_data: ProductUpdate) -> ProductResponse:
        """Update an existing product."""
        product = self.repository.update(product_id, product_data)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with ID {product_id} not found"
            )
        return ProductResponse.model_validate(product)
    
    def delete_product(self, product_id: int) -> dict:
        """Delete a product."""
        success = self.repository.delete(product_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with ID {product_id} not found"
            )
        return {"message": "Product deleted successfully"}
    
    def search_products(self, query: str) -> List[ProductResponse]:
        """Search products by name or category."""
        products = self.repository.search(query)
        return [ProductResponse.model_validate(p) for p in products]
