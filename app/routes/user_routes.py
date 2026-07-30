from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.users import User
from app.schemas.user import UserCreate, UserUpdate

user_router = APIRouter()

@user_router.get('/users')
def get_users(search: str = '', filter: str = '', limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    query = db.query(User)
    if search:
        query = query.filter(User.username.ilike(f'%{search}%'))
    if filter:
        query = query.filter(User.role == filter)
    total = query.count()
    users = query.offset(offset).limit(limit).all()
    return {'items': users, 'total': total}

@user_router.get('/users/{id}')
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail='Not found')
    return user

@user_router.post('/users', status_code=201)
def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
    user = User(
        role=user_in.role,
        username=user_in.username,
        password_hash=user_in.password_hash,
        email=user_in.email
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@user_router.put('/users/{id}')
def update_user(id: int, user_in: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail='Not found')
    for var, value in vars(user_in).items():
        setattr(user, var, value) if value is not None else None
    db.commit()
    db.refresh(user)
    return user

@user_router.delete('/users/{id}', status_code=204)
def delete_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail='Not found')
    db.delete(user)
    db.commit()