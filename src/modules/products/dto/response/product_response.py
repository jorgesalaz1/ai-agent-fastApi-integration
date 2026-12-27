from pydantic import BaseModel, ConfigDict
from decimal import Decimal



class ProductResponse(BaseModel):

    id: int
    code: str
    name: str
    type_product: str
    unit_price: Decimal
    amount:int
    model_config = ConfigDict(from_attributes=True)