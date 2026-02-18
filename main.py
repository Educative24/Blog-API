from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import engine, get_db
from models import Base
from schemas import CategoryOut, PostOut, CategoryCreate, PostCreate
from crud import *
from typing import List, Optional

Base.metadata.create_all(bind=engine)

app = FastAPI(title='Blog API')

# Category роуты
@app.get('/categories', response_model=List[CategoryOut], tags=['categories'])
def read_categories(skip: int = 0, limit: int = Query(default=100, le=100), db: Session = Depends(get_db)):
    return crud_get_categories(db, skip=skip, limit=limit)

@app.post('/categories', response_model=CategoryOut, tags=['categories'])
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    return crud_create_category(db=db, category=category)

@app.get('/categories/{category_id}', response_model=CategoryOut, tags=['categories'])
def read_category(category_id: int, db: Session = Depends(get_db)):
    db_category = crud_get_category(db, category_id=category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail='Category not found')
    return db_category

@app.put('/categories/{category_id}', response_model=CategoryOut, tags=['categories'])
def update_category(category_id: int, category: CategoryCreate, db: Session = Depends(get_db)):
    category_updated = crud_update_category(db, category_id, category)
    if category_updated is None:
        raise HTTPException(status_code=404, detail='Category not found')
    return category_updated

@app.delete('/categories/{category_id}', tags=['categories'])
def delete_category(category_id: int, db: Session = Depends(get_db)):
    deleted_category = crud_delete_category(db, category_id)
    if deleted_category is None:
        raise HTTPException(status_code=404, detail='Category not found')
    return {'message': 'Category deleted'}


# Post роуты
@app.get('/posts', response_model=List[PostOut], tags=['posts'])
def read_posts(skip: int = 0, limit: int = Query(default=100, le=100), category_id: Optional[int] = None, db:Session = Depends(get_db)):
    return crud_get_posts(db, skip=skip, limit=limit, category_id=category_id)

@app.get('/posts/{post_id}', response_model=PostOut, tags=['posts'])
def read_post(post_id: int, db: Session = Depends(get_db)):
    db_post = crud_get_post(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail='Post not found')
    return db_post

@app.post('/posts', response_model=PostOut, tags=['posts'])
def create_post(post: PostCreate, db: Session = Depends(get_db)):
    return crud_create_post(db=db, post=post)

@app.put('/posts/{post_id}', response_model=PostOut, tags=['posts'])
def update_post(post_id: int, post: PostCreate, db: Session = Depends(get_db)):
    post_updated = crud_update_post(db, post_id, post)
    if post_updated is None:
        raise HTTPException(status_code=404, detail='Post not found')
    return post_updated

@app.delete('/posts/{post_id}', tags=['posts'])
def delete_post(post_id: int, db: Session = Depends(get_db)):
    deleted_post = crud_delete_post(db, post_id)
    if deleted_post is None:
        raise HTTPException(status_code=404, detail='Post not found')
    return {'message': 'Post deleted'}
