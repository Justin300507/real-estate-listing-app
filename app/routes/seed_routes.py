from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.property import Property

seed_router = APIRouter()

@seed_router.post('/seed')
def seed_data(db: Session = Depends(get_db)):
    # Seed Users
    users = [
        User(role='agent', username='alexchen', password_hash='hashed_password', email='alex.chen@example.com'),
        User(role='agent', username='mariagarcia', password_hash='hashed_password', email='maria.garcia@example.com'),
        User(role='agent', username='jameskim', password_hash='hashed_password', email='james.kim@example.com'),
        User(role='admin', username='adminuser', password_hash='hashed_password', email='admin@example.com'),
        User(role='agent', username='sarahlee', password_hash='hashed_password', email='sarah.lee@example.com')
    ]
    for user in users:
        try:
            db.add(user)
            db.commit()
            db.refresh(user)
        except IntegrityError:
            db.rollback()  # Skip if user already exists

    # Seed Properties
    properties = [
        Property(agent_id=1, price=250000.00, location='123 Main St', size=1500, description='3 bed, 2 bath home'),
        Property(agent_id=2, price=300000.00, location='456 Elm St', size=1800, description='4 bed, 3 bath home'),
        Property(agent_id=3, price=150000.00, location='789 Oak St', size=1200, description='2 bed, 1 bath condo'),
        Property(agent_id=4, price=400000.00, location='321 Pine St', size=2200, description='5 bed, 4 bath estate'),
        Property(agent_id=5, price=500000.00, location='654 Maple St', size=2500, description='Luxury 6 bed home')
    ]
    for property in properties:
        try:
            db.add(property)
            db.commit()
            db.refresh(property)
        except IntegrityError:
            db.rollback()  # Skip if property already exists

    return {'message': 'Database seeded successfully'}