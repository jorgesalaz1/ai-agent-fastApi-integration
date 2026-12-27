from abc import ABC, abstractmethod
from src.modules.products.models.product import Product
from src.modules.products.dto.request.create_product_request import CreateProductRequest
from src.modules.products.dto.request.update_product_request import UpdateProductRequest

class ProductServiceInterface(ABC):
    @abstractmethod
    def create(self, request: CreateProductRequest) -> Product:
        pass

    @abstractmethod
    def get_by_id(self, product_id: int) -> Product | None:
        pass

    @abstractmethod
    def get_all(self) -> list[Product]:
        pass

    @abstractmethod
    def update(self, product_id: int, request: UpdateProductRequest) -> Product:
        pass

    @abstractmethod
    def delete(self, product_id: int) -> None:
        pass

    @abstractmethod
    def validate_stock(self, product_id: int, requested_amount: int) -> Product:
        pass
    