"""
Repository for Customer database operations.
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate


class CustomerRepository:
    """Repository for Customer entity database operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Customer]:
        """Get all customers with pagination."""
        return self.db.query(Customer).offset(skip).limit(limit).all()
    
    def get_by_id(self, customer_id: int) -> Optional[Customer]:
        """Get customer by ID."""
        return self.db.query(Customer).filter(Customer.id == customer_id).first()
    
    def get_by_email(self, email: str) -> Optional[Customer]:
        """Get customer by email."""
        return self.db.query(Customer).filter(Customer.email == email).first()
    
    def create(self, customer_data: CustomerCreate) -> Customer:
        """Create a new customer."""
        customer = Customer(**customer_data.model_dump())
        self.db.add(customer)
        self.db.commit()
        self.db.refresh(customer)
        return customer
    
    def update(self, customer_id: int, customer_data: CustomerUpdate) -> Optional[Customer]:
        """Update an existing customer."""
        customer = self.get_by_id(customer_id)
        if not customer:
            return None
        
        update_data = customer_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(customer, field, value)
        
        self.db.commit()
        self.db.refresh(customer)
        return customer
    
    def delete(self, customer_id: int) -> bool:
        """Delete a customer."""
        customer = self.get_by_id(customer_id)
        if not customer:
            return False
        
        self.db.delete(customer)
        self.db.commit()
        return True
    
    def search(self, query: str) -> List[Customer]:
        """Search customers by name or email."""
        search_pattern = f"%{query}%"
        return self.db.query(Customer).filter(
            (Customer.name.ilike(search_pattern)) | 
            (Customer.email.ilike(search_pattern))
        ).all()
