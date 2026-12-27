from sqlalchemy.orm import Session
from sqlalchemy import select
from src.modules.products.models.product import Product
from sqlalchemy.exc import IntegrityError

class ProductRepository:
    def __init__(self, db: Session):
        self.db=db  

    def create(self, product: Product) -> Product:
        try:
            self.db.add(product)
            self.db.commit()
            self.db.refresh(product)
            return product
        except IntegrityError:
            self.db.rollback()
            raise

    def get_by_id(self, product_id: int) -> Product | None:
        return self.db.get(Product, product_id)

    def get_all(self) -> list[Product]:
        return  list(self.db.scalars(select(Product)).all())

    def update(self, product: Product) -> Product :
        try:
            self.db.commit()
            self.db.refresh(product)
            return product
        except IntegrityError:
            self.db.rollback()
            raise

    def delete(self, product: Product) ->None:
        self.db.delete(product)
        self.db.commit()
