from pydantic import BaseModel, EmailStr, ConfigDict


class CustomerResponse(BaseModel):

    id: int
    identification: str
    name: str
    type_identification: str
    email: EmailStr
    phone_number : str 
    model_config = ConfigDict(from_attributes=True)