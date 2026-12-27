from pydantic import BaseModel, Field


class ValidateStockRequest(BaseModel):
    requested_amount: int = Field(gt=0)
