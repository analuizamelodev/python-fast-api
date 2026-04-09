from models import Item
from sqlalchemy.orm import Session
from schemas import ItemCreate

def create_item(db: Session, item: ItemCreate):
    item_instance = Item(**item.model_dump())
    db.add(item_instance)
    db.commit()
    db.refresh(item_instance)
    return item_instance

def get_items(db: Session):
    return db.query(Item).all()

def get_item(db: Session, item_id: int):
    return db.query(Item).filter(Item.id == item_id).first()

def delete_item(db: Session, item_id: int):
    item = db.query(Item).filter(Item.id == item_id).first()
    if item:
        db.delete(item)
        db.commit()
        return True
    return False

def update_item(db: Session, item_id: int, item_data: ItemCreate):
    item = db.query(Item).filter(Item.id == item_id).first()
    if item:
        for key, value in item_data.model_dump().items():
            setattr(item, key, value)
        db.commit()
        db.refresh(item)
        return item
    return None