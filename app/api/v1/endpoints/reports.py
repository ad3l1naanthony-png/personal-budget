from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import extract, func
from app.db.database import get_db
from app.models.transaction import Transaction
from app.models.category import Category
from pydantic import BaseModel
from decimal import Decimal

router = APIRouter(prefix="/reports", tags=["Reports"])

class CategorySummary(BaseModel):
    name: str
    type: str
    total: Decimal
    count: int

class MonthlyReport(BaseModel):
    year: int
    month: int
    total_income: Decimal
    total_expenses: Decimal
    net_balance: Decimal
    transaction_count: int
    by_category: list[CategorySummary]

@router.get("/monthly/{year}/{month}", response_model=MonthlyReport)
def monthly_report(year: int, month: int, db: Session = Depends(get_db)):
    # Агрегирани суми по тип
    totals = db.query(
        Transaction.type,
        func.sum(Transaction.amount).label("total")
    ).filter(
        extract("year",  Transaction.date) == year,
        extract("month", Transaction.date) == month,
    ).group_by(Transaction.type).all()

    income   = next((r.total for r in totals if r.type == "income"),  Decimal("0"))
    expenses = next((r.total for r in totals if r.type == "expense"), Decimal("0"))

    # Разбивка по категория
    by_cat = db.query(
        Category.name,
        Category.type,
        func.sum(Transaction.amount).label("total"),
        func.count(Transaction.id).label("count"),
    ).join(Transaction, Category.id == Transaction.category_id).filter(
        extract("year",  Transaction.date) == year,
        extract("month", Transaction.date) == month,
    ).group_by(Category.id).all()

    # Общ брой транзакции
    count = db.query(Transaction).filter(
        extract("year",  Transaction.date) == year,
        extract("month", Transaction.date) == month,
    ).count()

    return MonthlyReport(
        year=year,
        month=month,
        total_income=income,
        total_expenses=expenses,
        net_balance=income - expenses,
        transaction_count=count,
        by_category=[
            CategorySummary(name=r.name, type=r.type, total=r.total, count=r.count)
            for r in by_cat
        ]
    )