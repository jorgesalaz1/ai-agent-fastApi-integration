from sqlalchemy.orm import Session
from sqlalchemy import select
from src.modules.customers.models.customer import Customer
from sqlalchemy.exc import IntegrityError

class CustomerRepository:
    def __init__(self, db: Session):
        self.db=db  

    def create(self, customer: Customer) -> Customer:
        try:
            self.db.add(customer)
            self.db.commit()
            self.db.refresh(customer)
            return customer
        except IntegrityError:
            self.db.rollback()
            raise

    def get_by_id(self, customer_id: int) -> Customer | None:
        return self.db.get(Customer, customer_id)

    def get_all(self) -> list[Customer]:
        return  list(self.db.scalars(select(Customer)).all())

    def update(self, customer: Customer) -> Customer:
        try:
            self.db.commit()
            self.db.refresh(customer)
            return customer
        except IntegrityError:
            self.db.rollback()
            raise

    def delete(self, customer: Customer) ->None:
        self.db.delete(customer)
        self.db.commit()
