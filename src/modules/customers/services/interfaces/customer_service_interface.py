from abc import ABC, abstractmethod
from src.modules.customers.models.customer import Customer
from src.modules.customers.dto.requests.create_customer_request import CreateCustomerRequest
from src.modules.customers.dto.requests.update_customer_request import UpdateCustomerRequest

class CustomerServiceInterface(ABC):
    @abstractmethod
    def create(self, request: CreateCustomerRequest) -> Customer:
        pass

    @abstractmethod
    def get_by_id(self, customer_id: int) -> Customer | None:
        pass

    @abstractmethod
    def get_all(self) -> list[Customer]:
        pass

    @abstractmethod
    def update(self, customer_id: int, request: UpdateCustomerRequest) -> Customer:
        pass

    @abstractmethod
    def delete(self, customer_id: int) -> None:
        pass