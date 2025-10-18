from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services.bill_service import get_all_bills, get_bill_by_id, create_bill, update_bill, delete_bill
from DTOs.bill_dtos import BillRead
from typing import List

router = APIRouter(
    prefix="/bills",
    tags=["Bills"]
)

@router.get("/", response_model=List[BillRead])
def read_bills(db: Session = Depends(get_db)):
    return get_all_bills(db)

@router.get("/{id}", response_model=BillRead)
def read_bill(id: int, db: Session = Depends(get_db)):
    return get_bill_by_id(db, id)

@router.post("/", response_model=BillRead)
def add_bill(order_id: int, total: float, split_count: int = 1, db: Session = Depends(get_db)):
    return create_bill(db, order_id, total, split_count)

@router.put("/{id}", response_model=BillRead)
def put_bill(id: int, total: float, split_count: int, db: Session = Depends(get_db)):
    return update_bill(db, id, total, split_count)

@router.delete("/{id}", response_model=bool)
def remove_bill(id: int, db: Session = Depends(get_db)):
    return delete_bill(db, id)
