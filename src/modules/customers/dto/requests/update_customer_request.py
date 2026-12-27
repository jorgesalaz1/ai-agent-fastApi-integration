from pydantic import BaseModel, EmailStr, Field


class UpdateCustomerRequest(BaseModel):

    identification: str = Field( min_length=5, max_length=20)
    name: str = Field(min_length=2,max_length=150)
    type_identification: str = Field(min_length=3, max_length=20)
    email: EmailStr
    phone_number: str = Field(min_length=7 ,max_length=20)