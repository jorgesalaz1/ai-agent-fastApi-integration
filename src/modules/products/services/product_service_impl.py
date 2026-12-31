from src.modules.products.services.interfaces.product_service_interface import ProductServiceInterface
from src.modules.products.repositories.product_repository  import ProductRepository
from src.modules.products.models.product import Product
from src.modules.products.dto.request.create_product_request import CreateProductRequest
from src.modules.products.dto.request.update_product_request import UpdateProductRequest
from sqlalchemy.exc import IntegrityError
from src.modules.products.exceptions.duplicate_product_exception import DuplicateProductException
from src.modules.products.exceptions.insufficient_stock_exception import InsufficientStockException

class ProductServiceImpl(ProductServiceInterface):
    def __init__(self, product_repository: ProductRepository):
        self.repository = product_repository

    def create(self, product_request: CreateProductRequest) ->Product:
        product = Product(**product_request.model_dump())
        try:
            return self.repository.create(product)
        except IntegrityError:
            raise DuplicateProductException("El codigo  ya estan registrado")

    def get_by_id(self, product_id: int) -> Product :
        product_existing =  self.repository.get_by_id(product_id)
        if product_existing is None:
            raise ValueError("Producto no encontrado")
        return product_existing

    def get_all(self, search:str| None=None) -> list[Product]:
        return self.repository.get_all(search)

    def update(self, product_id: int, product_request: UpdateProductRequest) -> Product:
        product_found = self.repository.get_by_id(product_id)

        if(product_found is None):
            raise ValueError("Producto no encontrado")

        product_found.code = product_request.code
        product_found.name = product_request.name
        product_found.type_product = product_request.type_product
        product_found.unit_price =  product_request.unit_price
        product_found.amount = product_request.amount
        try:
            return self.repository.update(product_found)
        except IntegrityError:
            raise DuplicateProductException("El codigo ya estan registrado")


    def delete(self, product_id: int) -> None:
        product_delete = self.repository.get_by_id(product_id)

        if product_delete is None:
            raise ValueError("Producto no encontrado")

        self.repository.delete(product_delete)


    def validate_stock(self, product_id: int, requested_amount: int) -> Product:
        product = self.repository.get_by_id(product_id)
        if product is None:
            raise ValueError("Producto no encontrado")
        if requested_amount > product.amount:
             raise InsufficientStockException(f"Stock insuficiente. Solo hay {product.amount} unidades disponibles.")
        return product
    
             