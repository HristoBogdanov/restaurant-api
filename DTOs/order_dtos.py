# DTOs/order_dtos.py
from pydantic import BaseModel
from datetime import datetime
from typing import List

class OrderItemRead(BaseModel):
    order_id: int
    product_id: int
    quantity: int

    class Config:
        orm_mode = True

class OrderRead(BaseModel):
    id: int
    table_id: int
    timestamp: datetime
    order_items: List[OrderItemRead]  # We want to include order items as well

    class Config:
        orm_mode = True
