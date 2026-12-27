from sqlalchemy import String, Integer,Numeric
from sqlalchemy.orm import Mapped, mapped_column
from src.infrastructure.database import Base
from decimal import Decimal


class Product(Base):
    __tablename__="products"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(150),nullable=False)
    type_product: Mapped[str] = mapped_column(String(50),nullable=False)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(10,2), nullable=False)
    amount: Mapped[int] = mapped_column(Integer, nullable=False)
