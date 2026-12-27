from src.modules.customers.services.interfaces.customer_service_interface import CustomerServiceInterface
from src.modules.customers.repositories.customer_repository import CustomerRepository
from src.modules.customers.models.customer import Customer
from src.modules.customers.dto.requests.create_customer_request import CreateCustomerRequest
from src.modules.customers.dto.requests.update_customer_request import UpdateCustomerRequest
from sqlalchemy.exc import IntegrityError
from src.modules.customers.exceptions.duplicate_customer_exception import DuplicateCustomerException


class CustomerServiceImpl(CustomerServiceInterface):
    def __init__(self, customer_repository:CustomerRepository):
        self.repository = customer_repository

    def create(self, customer_request: CreateCustomerRequest) ->Customer:
        customer = Customer(**customer_request.model_dump())
        try:
            return self.repository.create(customer)
        except IntegrityError:
            raise DuplicateCustomerException("El correo electoronico o la identificacion  ya estan registrados")

    def get_by_id(self, customer_id: int) -> Customer:
        customer_existing =  self.repository.get_by_id(customer_id)
        if customer_existing is None:
            raise ValueError("Cliente no encontrado")
        return customer_existing

    def get_all(self) -> list[Customer]:
        return self.repository.get_all()

    def update(self, customer_id: int, customer_request: UpdateCustomerRequest) -> Customer:
        customer_found = self.repository.get_by_id(customer_id)

        if(customer_found is None):
            raise ValueError("Cliente no encontrado")

        customer_found.identification = customer_request.identification
        customer_found.name = customer_request.name
        customer_found.type_identification = customer_request.type_identification
        customer_found.email =  customer_request.email
        customer_found.phone_number = customer_request.phone_number
        try:
            return self.repository.update(customer_found)
        except IntegrityError:
            raise DuplicateCustomerException("El correo electoronico o la identificacion  ya estan registrados")


    def delete(self, customer_id: int) -> None:
        customer_delete = self.repository.get_by_id(customer_id)

        if customer_delete is None:
            raise ValueError("Cliente no encontrado")

        self.repository.delete(customer_delete)