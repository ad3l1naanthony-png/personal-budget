from pydantic import BaseModel, Field
from typing import Optional

# Базова schema - общите полета
class CategoryBase(BaseModel):
    name:  str         = Field(min_length=1, max_length=100)
    type:  str         = Field(pattern="^(income|expense)$")
    color: Optional[str] = Field(default="#3B82F6", pattern="^#[0-9A-Fa-f]{6}$")

# Schema за СЪЗДАВАНЕ - клиентът изпраща това
class CategoryCreate(CategoryBase):
    pass

# Schema за ОБНОВЯВАНЕ - всичко е по избор
class CategoryUpdate(BaseModel):
    name:  Optional[str] = Field(None, min_length=1, max_length=100)
    color: Optional[str] = Field(None, pattern="^#[0-9A-Fa-f]{6}$")

# Schema за ЧЕТЕНЕ - това връщаме към клиента
class CategoryRead(CategoryBase):
    id: int

    model_config = {"from_attributes": True}