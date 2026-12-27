
from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from src.infrastructure.database import get_db

from src.modules.customers.dto.requests.create_customer_request import CreateCustomerRequest
from src.modules.customers.dto.requests.update_customer_request import UpdateCustomerRequest
from src.modules.customers.dto.response.customer_response import CustomerResponse
from src.modules.customers.repositories.customer_repository import CustomerRepository
from src.modules.customers.services.customer_service_impl import CustomerServiceImpl
from src.modules.customers.exceptions.duplicate_customer_exception import DuplicateCustomerException


router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("/test-db")
def test_database(db: Session = Depends(get_db)):
    return {"message": "Sesión de base de datos recibida correctamente"}


@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(customer_request: CreateCustomerRequest, db: Session = Depends(get_db)):
    customer_repository = CustomerRepository(db)
    customer_service = CustomerServiceImpl(customer_repository)

    try:
        return customer_service.create(customer_request)
    except DuplicateCustomerException as error:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(error))


@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer_by_id(customer_id: int, db: Session = Depends(get_db)):
    customer_repository = CustomerRepository(db)
    customer_service = CustomerServiceImpl(customer_repository)
    try:
        return customer_service.get_by_id(customer_id)
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(error))


@router.get("/", response_model=list[CustomerResponse])
def get_all_customers(db: Session = Depends(get_db)):
    customer_repository = CustomerRepository(db)
    customer_service = CustomerServiceImpl(customer_repository)
    return customer_service.get_all()


@router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(customer_id: int,customer_request: UpdateCustomerRequest,db: Session = Depends(get_db)):
    customer_repository = CustomerRepository(db)
    customer_service = CustomerServiceImpl(customer_repository)
    try:
        return customer_service.update(customer_id, customer_request)
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(error))
    except DuplicateCustomerException as error:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(error))


@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    customer_repository = CustomerRepository(db)
    customer_service = CustomerServiceImpl(customer_repository)
    try:
        customer_service.delete(customer_id)
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(error))
