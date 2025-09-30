from sqlalchemy.orm import Session
from . import models

def create_user_if_not_exists(db: Session, email: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        user = models.User(email=email)
        db.add(user)
        db.commit()
        db.refresh(user)
    return user

def create_ticket(db: Session, subject: str, description: str, email: str, category: str):
    user = create_user_if_not_exists(db, email=email)

    category_obj = db.query(models.Category).filter(models.Category.name == category).first()
    if not category_obj:
        category_obj = models.Category(name=category)
        db.add(category_obj)
        db.commit()
        db.refresh(category_obj)

    ticket = models.Ticket(
        subject=subject,
        description=description,
        owner=user,
        category=category_obj
    )
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket

def get_tickets(db: Session):
    return db.query(models.Ticket).all()
