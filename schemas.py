from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Category schemas
class CategoryBase(BaseModel):
    name: str

class CategoryCreate(CategoryBase):
    pass

class CategoryOut(CategoryBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
    
# Post schemas
class PostBase(BaseModel):
    title: str
    content: str
    category_id: int

class PostCreate(PostBase):
    pass

class PostOut(PostBase):
    id: int
    created_at: datetime
    updated_at: datetime
    category: CategoryOut

    class Config:
        from_attributes = True