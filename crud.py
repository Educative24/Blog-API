from sqlalchemy.orm import Session
from sqlalchemy import select
from models import Category, Post
from schemas import CategoryCreate, PostCreate
from typing import Optional
from fastapi import HTTPException

# CRUD  функции для Category
def crud_create_category(db: Session, category: CategoryCreate):
    db_category = Category(**category.dict())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def crud_get_categories(db: Session, skip: int = 0, limit: int = 100):
    query = select(Category)
    return db.execute(query.offset(skip).limit(limit)).scalars().all()

def crud_get_category(db: Session, category_id: int):
    return db.get(Category, category_id)

def crud_update_category(db: Session, category_id: int, category: CategoryCreate):
    db_category = db.get(Category, category_id)
    if not db_category:
        return None
    update_data = category.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_category, field, value)
    db.commit()
    db.refresh(db_category)
    return db_category
    
def crud_delete_category(db: Session, category_id: int):
    db_category = db.get(Category, category_id)
    if not db_category:
        return None
    db.delete(db_category)
    db.commit()
    return True


# CRUD  функции для Post
def crud_create_post(db: Session, post: PostCreate):
    category = db.query(Category).filter(Category.id == post.category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    db_post = Post(**post.dict())
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def crud_get_posts(db: Session, skip: int = 0, limit: int = 100, category_id: int = None):
    query = select(Post)
    if category_id is not None:
        query = query.where(Post.category_id == category_id)
    return db.execute(query.offset(skip).limit(limit)).scalars().all()

def crud_get_post(db: Session, post_id: int):
    return db.get(Post, post_id)

def crud_update_post(db: Session, post_id: int, post: PostCreate):
    category = db.query(Category).filter(Category.id == post.category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    db_post = db.get(Post, post_id)
    if not db_post:
        return None
    update_data = post.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_post, field, value)
    db.commit()
    db.refresh(db_post)
    return db_post

def crud_delete_post(db: Session, post_id: int):
    db_post = db.get(Post, post_id)
    if not db_post:
        return None
    db.delete(db_post)
    db.commit()
    return True
