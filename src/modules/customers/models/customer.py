from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column
from src.infrastructure.database import Base

class Customer(Base):
    __tablename__="customers"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    identification: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(150),nullable=False)
    type_identification: Mapped[str] = mapped_column(String(20),nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    phone_number: Mapped[str] = mapped_column(String(20), nullable=False)
