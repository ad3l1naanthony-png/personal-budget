from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Пътят до SQLite файла — ще се създаде автоматично
SQLALCHEMY_DATABASE_URL = "sqlite:///./budget.db"

# Създаваме връзка с базата
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Фабрика за сесии
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базов клас за всички модели
class Base(DeclarativeBase):
    pass

# Тази функция дава сесия на всеки endpoint
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()