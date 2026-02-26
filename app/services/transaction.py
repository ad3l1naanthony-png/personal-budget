from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import Optional
from datetime import date
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionUpdate

def get_all(db: Session, skip: int = 0, limit: int = 100) -> list[Transaction]:
    return db.query(Transaction).offset(skip).limit(limit).all()

def get_filtered(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    category_id: Optional[int] = None,
    type: Optional[str] = None,
    date_from: Optional[date] = None,
    date_to: Optional[date] = None
) -> list[Transaction]:
    query = db.query(Transaction)

    if category_id:
        query = query.filter(Transaction.category_id == category_id)
    if type:
        query = query.filter(Transaction.type == type)
    if date_from:
        query = query.filter(Transaction.date >= date_from)
    if date_to:
        query = query.filter(Transaction.date <= date_to)

    return query.order_by(Transaction.date.desc()).offset(skip).limit(limit).all()

def get_by_id(db: Session, transaction_id: int) -> Transaction | None:
    return db.query(Transaction).filter(Transaction.id == transaction_id).first()

def create(db: Session, data: TransactionCreate) -> Transaction:
    obj = Transaction(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, transaction_id: int, data: TransactionUpdate) -> Transaction | None:
    obj = get_by_id(db, transaction_id)
    if not obj:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, transaction_id: int) -> bool:
    obj = get_by_id(db, transaction_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True