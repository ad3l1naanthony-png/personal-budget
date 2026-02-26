from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
from app.db.database import get_db
from app.schemas.transaction import TransactionCreate, TransactionRead, TransactionUpdate
from app.services import transaction as transaction_service

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.get("/", response_model=list[TransactionRead])
def list_transactions(
    skip: int = 0,
    limit: int = 100,
    category_id: Optional[int] = Query(None, description="Филтър по категория"),
    type: Optional[str] = Query(None, description="income или expense"),
    date_from: Optional[date] = Query(None, description="От дата пр. 2026-02-01"),
    date_to: Optional[date] = Query(None, description="До дата пр. 2026-02-28"),
    db: Session = Depends(get_db)
):
    return transaction_service.get_filtered(
        db, skip=skip, limit=limit,
        category_id=category_id,
        type=type,
        date_from=date_from,
        date_to=date_to
    )

@router.post("/", response_model=TransactionRead, status_code=status.HTTP_201_CREATED)
def create_transaction(data: TransactionCreate, db: Session = Depends(get_db)):
    return transaction_service.create(db, data)

@router.get("/{transaction_id}", response_model=TransactionRead)
def get_transaction(transaction_id: int, db: Session = Depends(get_db)):
    t = transaction_service.get_by_id(db, transaction_id)
    if not t:
        raise HTTPException(status_code=404, detail="Транзакцията не е намерена")
    return t

@router.patch("/{transaction_id}", response_model=TransactionRead)
def update_transaction(transaction_id: int, data: TransactionUpdate, db: Session = Depends(get_db)):
    t = transaction_service.update(db, transaction_id, data)
    if not t:
        raise HTTPException(status_code=404, detail="Транзакцията не е намерена")
    return t

@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    success = transaction_service.delete(db, transaction_id)
    if not success:
        raise HTTPException(status_code=404, detail="Транзакцията не е намерена")