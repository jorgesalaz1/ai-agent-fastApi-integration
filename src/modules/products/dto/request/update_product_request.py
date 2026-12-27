from decimal import Decimal

from pydantic import BaseModel, Field


class UpdateProductRequest(BaseModel):
    code: str = Field(min_length=5, max_length=30)
    name: str = Field(min_length=2, max_length=150)
    type_product: str = Field(min_length=3, max_length=50)
    unit_price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    amount: int = Field(ge=0)
