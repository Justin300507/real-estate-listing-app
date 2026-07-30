from typing import Any
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.property import Property
from app.schemas.property import PropertyCreate, PropertyUpdate
from app.utils.auth import oauth2_scheme, get_current_user

property_router = APIRouter()

@property_router.get('/properties')
def get_properties(search: str = '', filter: str = '', limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    query = db.query(Property)
    if search:
        query = query.filter(Property.location.ilike(f'%{search}%'))
    if filter:
        query = query.filter(Property.description.ilike(f'%{filter}%'))
    total = query.count()
    items = query.offset(offset).limit(limit).all()
    return {'items': items, 'total': total}


@property_router.get('/properties/search')
def search_properties(search: str = '', filter: str = '', db: Session = Depends(get_db)):
    query = db.query(Property)
    if search:
        query = query.filter(Property.location.ilike(f'%{search}%'))
    if filter:
        query = query.filter(Property.description.ilike(f'%{filter}%'))
    items = query.all()
    return {'items': items}


@property_router.get('/properties/{id}')
def get_property(id: int, db: Session = Depends(get_db)):
    property = db.query(Property).filter(Property.id == id).first()
    if not property:
        raise HTTPException(status_code=404, detail='Not found')
    return property


@property_router.post('/properties', status_code=201)
def create_property(property_in: PropertyCreate, db: Session = Depends(get_db), current_user: Any = Depends(get_current_user)):
    property = Property(**{k: v for k, v in property_in.dict().items() if k in Property.__table__.columns.keys() and k not in {'agent_id'}}, agent_id=current_user.id)
    db.add(property)
    db.commit()
    db.refresh(property)
    return property


@property_router.put('/properties/{id}')
def update_property(id: int, property_in: PropertyUpdate, db: Session = Depends(get_db), current_user: Any = Depends(get_current_user)):
    property = db.query(Property).filter(Property.id == id).first()
    if not property:
        raise HTTPException(status_code=404, detail='Not found')
    for key, value in property_in.dict(exclude_unset=True).items():
        setattr(property, key, value)
    db.commit()
    db.refresh(property)
    return property


@property_router.delete('/properties/{id}', status_code=204)
def delete_property(id: int, db: Session = Depends(get_db), current_user: Any = Depends(get_current_user)):
    property = db.query(Property).filter(Property.id == id).first()
    if not property:
        raise HTTPException(status_code=404, detail='Not found')
    db.delete(property)
    db.commit()
