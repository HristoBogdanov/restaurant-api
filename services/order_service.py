from sqlalchemy.orm import Session
from models_declarative import Order
from fastapi import HTTPException
from fastapi import status
from datetime import datetime

def get_all_orders(db: Session):
    return db.query(Order).all()

def get_order_by_id(db: Session, id: int):
    order = db.query(Order).filter(Order.id == id).first()
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return order

def create_order(db: Session, table_id: int):
    new_order = Order(table_id=table_id, timestamp=datetime.utcnow())
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order

def update_order(db: Session, id: int, table_id: int):
    order = db.query(Order).filter(Order.id == id).first()
    if order:
        order.table_id = table_id
        db.commit()
        db.refresh(order)
        return order
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Order with that id does not exist")

def delete_order(db: Session, id: int):
    order = db.query(Order).filter(Order.id == id).first()
    if order:
        db.delete(order)
        db.commit()
        return True
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Order does not exist")
