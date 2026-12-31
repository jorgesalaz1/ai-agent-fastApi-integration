from fastapi import APIRouter,Depends,status, HTTPException,Query
from sqlalchemy.orm import Session
from src.infrastructure.database import get_db
from src.modules.products.dto.request.create_product_request import CreateProductRequest
from src.modules.products.dto.request.update_product_request import UpdateProductRequest
from src.modules.products.dto.response.product_response import ProductResponse
from src.modules.products.repositories.product_repository import ProductRepository
from src.modules.products.services.product_service_impl import ProductServiceImpl
from src.modules.products.exceptions.duplicate_product_exception import DuplicateProductException
from src.modules.products.dto.request.validate_stock_request import ValidateStockRequest
from src.modules.products.exceptions.insufficient_stock_exception import InsufficientStockException

router = APIRouter( prefix="/products", tags=["Products"])

@router.get("/test-db")
def test_database(db: Session = Depends(get_db)):
    return{"message": "Sesión de base de datos recibida correctamente"}

@router.post("/",response_model=ProductResponse,status_code=status.HTTP_201_CREATED)
def create_product(product_request: CreateProductRequest, db: Session= Depends(get_db)):
    product_repository = ProductRepository(db)
    product_service = ProductServiceImpl(product_repository)
    try:
        return product_service.create(product_request)
    except DuplicateProductException as error:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=str(error))

@router.get("/{product_id}", response_model=ProductResponse)
def get_product_by_id(product_id:int, db:Session= Depends(get_db)):
    product_fetched_repository = ProductRepository(db)
    product_fetched_service = ProductServiceImpl(product_fetched_repository)
    try:
        return product_fetched_service.get_by_id(product_id)
    except ValueError as error:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= str(error))

@router.get("/", response_model=list[ProductResponse])
def get_all_products( search: str | None = Query(default=None), db: Session= Depends(get_db)):
    products_repository = ProductRepository(db)
    products_service = ProductServiceImpl(products_repository)
    return products_service.get_all(search)

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id:int, product_request:UpdateProductRequest, db: Session= Depends(get_db)):
    product_update_repository = ProductRepository(db)
    product_update_service = ProductServiceImpl(product_update_repository)
    try:
        return product_update_service.update(product_id, product_request)
    except ValueError as error:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= str(error))
    except DuplicateProductException as error:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=str(error))


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_delete_repository = ProductRepository(db)
    product_delete_service = ProductServiceImpl(product_delete_repository)
    try:
        product_delete_service.delete(product_id)
    except ValueError as error:
        raise HTTPException( status_code=status.HTTP_404_NOT_FOUND,detail=str(error)) 
    



@router.post("/{product_id}/validate-stock")
def validate_product_stock(product_id: int,request: ValidateStockRequest,db: Session = Depends(get_db)):
    product_repository = ProductRepository(db)
    product_service = ProductServiceImpl(product_repository)

    try:
        product = product_service.validate_stock( product_id,request.requested_amount)
        return {
            "available": True,
            "requested_amount": request.requested_amount,
            "available_amount": product.amount,
            "mensaje": f"Si existe stock disponible ya que hay una cantidad de {product.amount} de productos"
        }
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(error))

    except InsufficientStockException:
         product = product_service.get_by_id(product_id)
         return {
            "available": False,
            "requested_amount": request.requested_amount,
            "available_amount": product.amount,
            "mensaje": f"Stock insuficiente. Solo hay {product.amount} unidades disponibles."
        }