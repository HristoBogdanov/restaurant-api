# DTOs/product_dtos.py
from pydantic import BaseModel

class ProductRead(BaseModel):
    id: int
    name: str
    price: float

    class Config:
        orm_mode = True
