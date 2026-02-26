from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.category import CategoryCreate, CategoryRead, CategoryUpdate
from app.services import category as category_service

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.get("/", response_model=list[CategoryRead])
def list_categories(db: Session = Depends(get_db)):
    return category_service.get_all(db)

@router.post("/", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(data: CategoryCreate, db: Session = Depends(get_db)):
    existing = category_service.get_by_name(db, data.name)
    if existing:
        raise HTTPException(status_code=409, detail="Категория с това име вече съществува")
    return category_service.create(db, data)

@router.get("/{category_id}", response_model=CategoryRead)
def get_category(category_id: int, db: Session = Depends(get_db)):
    cat = category_service.get_by_id(db, category_id)
    if not cat:
        raise HTTPException(status_code=404, detail="Категорията не е намерена")
    return cat

@router.patch("/{category_id}", response_model=CategoryRead)
def update_category(category_id: int, data: CategoryUpdate, db: Session = Depends(get_db)):
    cat = category_service.update(db, category_id, data)
    if not cat:
        raise HTTPException(status_code=404, detail="Категорията не е намерена")
    return cat

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: int, db: Session = Depends(get_db)):
    success = category_service.delete(db, category_id)
    if not success:
        raise HTTPException(status_code=404, detail="Категорията не е намерена")