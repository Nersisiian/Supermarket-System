from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    price: float
    quantity: int

class ProductResponse(ProductCreate):
    id: int
    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    class Config:
        orm_mode = True

class SaleCreate(BaseModel):
    product_id: int
    user_id: int
    quantity: int

class SaleResponse(BaseModel):
    id: int
    product_id: int
    user_id: int
    quantity: int
    total_price: float

    class Config:
        orm_mode = True