from sqlalchemy.orm import Session
from models_declarative import Product
from fastapi import HTTPException
from fastapi import status

def get_all_products(db: Session):
    return db.query(Product).all()

def get_product_by_id(db: Session, id: int):
    product = db.query(Product).filter(Product.id == id).first()
    if product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product

def create_product(db: Session, name: str, price: float):
    new_product = Product(name=name, price=price)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def update_product(db: Session, id: int, name: str, price: float):
    product = db.query(Product).filter(Product.id == id).first()
    if product:
        product.name = name
        product.price = price
        db.commit()
        db.refresh(product)
        return product
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product with that id does not exist")

def delete_product(db: Session, id: int):
    product = db.query(Product).filter(Product.id == id).first()
    if product:
        db.delete(product)
        db.commit()
        return True
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product does not exist")
