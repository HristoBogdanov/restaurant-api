from sqlalchemy.orm import Session
from models_declarative import Table
from fastapi import HTTPException
from fastapi import status

def get_all_tables(db: Session):
    return db.query(Table).all()

def get_table_by_id(db: Session, id):
    table = db.query(Table).where(Table.id == id).first()
    if table is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Table not found")
    else:
        return table
    
def create_table(db: Session, number: int):
    table = db.query(Table).where(Table.number == number).first()
    if table:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Table with that number already exists")
    else:
        new_table = Table(number = number)
        db.add(new_table)
        db.commit()
        db.refresh(new_table)
        return new_table
    
def update_table(db: Session, id: int, number: int):
    table = db.query(Table).where(Table.id == id).first()
    if table:
        table.number = number
        db.commit()
        db.refresh(table)
        return table
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Table with that id does not exist")
    
def delete_table(db: Session, id: int):
    table = db.query(Table).where(Table.id == id).first()
    if table:
        db.delete(table)
        db.commit()
        return True
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The table does not exist")