from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services.product_service import get_all_products, get_product_by_id, create_product, update_product, delete_product
from DTOs.product_dtos import ProductRead
from typing import List

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.get("/", response_model=List[ProductRead])
def read_products(db: Session = Depends(get_db)):
    return get_all_products(db)

@router.get("/{id}", response_model=ProductRead)
def read_product(id: int, db: Session = Depends(get_db)):
    return get_product_by_id(db, id)

@router.post("/", response_model=ProductRead)
def add_product(name: str, price: float, db: Session = Depends(get_db)):
    return create_product(db, name, price)

@router.put("/{id}", response_model=ProductRead)
def put_product(id: int, name: str, price: float, db: Session = Depends(get_db)):
    return update_product(db, id, name, price)

@router.delete("/{id}", response_model=bool)
def remove_product(id: int, db: Session = Depends(get_db)):
    return delete_product(db, id)
