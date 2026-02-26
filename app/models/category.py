from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.database import Base

class Category(Base):
    __tablename__ = "categories"

    id    = Column(Integer, primary_key=True, index=True)
    name  = Column(String(100), nullable=False, unique=True)
    type  = Column(String(10), nullable=False)  # "income" или "expense"
    color = Column(String(7), default="#3B82F6") # hex цвят пр. #FF5733

    # Една категория има много транзакции
    transactions = relationship("Transaction", back_populates="category")