from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services.order_service import get_all_orders, get_order_by_id, create_order, update_order, delete_order
from DTOs.order_dtos import OrderRead
from typing import List

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.get("/", response_model=List[OrderRead])
def read_orders(db: Session = Depends(get_db)):
    return get_all_orders(db)

@router.get("/{id}", response_model=OrderRead)
def read_order(id: int, db: Session = Depends(get_db)):
    return get_order_by_id(db, id)

@router.post("/", response_model=OrderRead)
def add_order(table_id: int, db: Session = Depends(get_db)):
    return create_order(db, table_id)

@router.put("/{id}", response_model=OrderRead)
def put_order(id: int, table_id: int, db: Session = Depends(get_db)):
    return update_order(db, id, table_id)

@router.delete("/{id}", response_model=bool)
def remove_order(id: int, db: Session = Depends(get_db)):
    return delete_order(db, id)
