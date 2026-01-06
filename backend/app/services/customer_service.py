"""
Service layer for Customer business logic.
"""
from typing import List
from sqlalchemy.orm import Session
from app.repositories.customer_repository import CustomerRepository
from app.schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse
from fastapi import HTTPException, status


class CustomerService:
    """Service for Customer business logic."""
    
    def __init__(self, db: Session):
        self.repository = CustomerRepository(db)
    
    def get_all_customers(self, skip: int = 0, limit: int = 100) -> List[CustomerResponse]:
        """Get all customers."""
        customers = self.repository.get_all(skip, limit)
        return [CustomerResponse.model_validate(c) for c in customers]
    
    def get_customer_by_id(self, customer_id: int) -> CustomerResponse:
        """Get customer by ID."""
        customer = self.repository.get_by_id(customer_id)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Customer with ID {customer_id} not found"
            )
        return CustomerResponse.model_validate(customer)
    
    def get_customer_by_email(self, email: str) -> CustomerResponse:
        """Get customer by email."""
        customer = self.repository.get_by_email(email)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Customer with email {email} not found"
            )
        return CustomerResponse.model_validate(customer)
    
    def create_customer(self, customer_data: CustomerCreate) -> CustomerResponse:
        """Create a new customer."""
        # Check if email already exists
        existing = self.repository.get_by_email(customer_data.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Customer with email {customer_data.email} already exists"
            )
        
        customer = self.repository.create(customer_data)
        return CustomerResponse.model_validate(customer)
    
    def update_customer(self, customer_id: int, customer_data: CustomerUpdate) -> CustomerResponse:
        """Update an existing customer."""
        customer = self.repository.update(customer_id, customer_data)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Customer with ID {customer_id} not found"
            )
        return CustomerResponse.model_validate(customer)
    
    def delete_customer(self, customer_id: int) -> dict:
        """Delete a customer."""
        success = self.repository.delete(customer_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Customer with ID {customer_id} not found"
            )
        return {"message": "Customer deleted successfully"}
    
    def search_customers(self, query: str) -> List[CustomerResponse]:
        """Search customers by name or email."""
        customers = self.repository.search(query)
        return [CustomerResponse.model_validate(c) for c in customers]
