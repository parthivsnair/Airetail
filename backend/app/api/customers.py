"""
API routes for Customer operations.
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.services.customer_service import CustomerService
from app.schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("/", response_model=List[CustomerResponse])
async def get_customers(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    """Get all customers with pagination."""
    service = CustomerService(db)
    return service.get_all_customers(skip, limit)


@router.get("/search", response_model=List[CustomerResponse])
async def search_customers(
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):
    """Search customers by name or email."""
    service = CustomerService(db)
    return service.search_customers(q)


@router.get("/email/{email}", response_model=CustomerResponse)
async def get_customer_by_email(
    email: str,
    db: Session = Depends(get_db)
):
    """Get customer by email."""
    service = CustomerService(db)
    return service.get_customer_by_email(email)


@router.get("/{customer_id}", response_model=CustomerResponse)
async def get_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific customer by ID."""
    service = CustomerService(db)
    return service.get_customer_by_id(customer_id)


@router.post("/", response_model=CustomerResponse, status_code=201)
async def create_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db)
):
    """Create a new customer."""
    service = CustomerService(db)
    return service.create_customer(customer)


@router.put("/{customer_id}", response_model=CustomerResponse)
async def update_customer(
    customer_id: int,
    customer: CustomerUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing customer."""
    service = CustomerService(db)
    return service.update_customer(customer_id, customer)


@router.delete("/{customer_id}")
async def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    """Delete a customer."""
    service = CustomerService(db)
    return service.delete_customer(customer_id)
