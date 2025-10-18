from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services.table_service import get_all_tables, get_table_by_id, create_table, update_table, delete_table
from DTOs.table_dtos import TableRead
from typing import List

router = APIRouter(
    prefix="/tables",
    tags=["Tables"]
)

@router.get("/", response_model=List[TableRead])
def read_tables(db: Session = Depends(get_db)):
    return get_all_tables(db)

@router.get("/{id}", response_model=TableRead)
def read_table(id: int, db: Session = Depends(get_db)):
    return get_table_by_id(db, id)

@router.post("/", response_model=TableRead)
def add_table(number: int, db: Session = Depends(get_db)):
    return create_table(db, number)

@router.put("/{id}", response_model=TableRead)
def put_table(number: int, id: int, db: Session = Depends(get_db)):
    return update_table(db, id, number)

@router.delete("/{id}", response_model=bool)
def remove_table(id: int, db: Session = Depends(get_db)):
    return delete_table(db, id)