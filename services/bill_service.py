from sqlalchemy.orm import Session
from models_declarative import Bill
from fastapi import HTTPException
from fastapi import status

def get_all_bills(db: Session):
    return db.query(Bill).all()

def get_bill_by_id(db: Session, id: int):
    bill = db.query(Bill).filter(Bill.id == id).first()
    if bill is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Bill not found")
    return bill

def create_bill(db: Session, order_id: int, total: float, split_count: int = 1):
    new_bill = Bill(order_id=order_id, total=total, split_count=split_count)
    db.add(new_bill)
    db.commit()
    db.refresh(new_bill)
    return new_bill

def update_bill(db: Session, id: int, total: float, split_count: int):
    bill = db.query(Bill).filter(Bill.id == id).first()
    if bill:
        bill.total = total
        bill.split_count = split_count
        db.commit()
        db.refresh(bill)
        return bill
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Bill with that id does not exist")

def delete_bill(db: Session, id: int):
    bill = db.query(Bill).filter(Bill.id == id).first()
    if bill:
        db.delete(bill)
        db.commit()
        return True
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Bill does not exist")
