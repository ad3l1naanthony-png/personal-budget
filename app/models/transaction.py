from sqlalchemy import Column, Integer, String, Numeric, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id          = Column(Integer, primary_key=True, index=True)
    amount      = Column(Numeric(10, 2), nullable=False)
    type        = Column(String(10), nullable=False)  # "income" или "expense"
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    description = Column(String(255), nullable=True)
    date        = Column(Date, nullable=False)
    created_at  = Column(DateTime(timezone=True), server_default=func.now())

    # Всяка транзакция принадлежи на една категория
    category = relationship("Category", back_populates="transactions")