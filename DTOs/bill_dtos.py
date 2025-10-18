# DTOs/bill_dtos.py
from pydantic import BaseModel
from typing import Optional

class BillRead(BaseModel):
    id: int
    order_id: int
    total: float
    split_count: int = 1  # Default to 1 if not provided
    split_amount: Optional[float]  # Can be None

    class Config:
        orm_mode = True
