from pydantic import BaseModel, EmailStr, ConfigDict

class CustomerBase(BaseModel):
    name: str
    email: EmailStr

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None

class CustomerResponse(CustomerBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
