from pydantic import BaseModel, EmailStr, ConfigDict

# customer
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

# favorite
class FavoriteBase(BaseModel):
    product_id: int

class FavoriteCreate(FavoriteBase):
    pass

class Favorite(FavoriteBase):
    id: int

    class Config:
        orm_mode = True