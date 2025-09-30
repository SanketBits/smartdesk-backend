from fastapi import FastAPI, Depends, Body
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas, crud, classifier, utils
from .database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"status": "ok"}

@app.post("/tickets/", response_model=schemas.TicketOut)
def create_ticket(ticket: schemas.TicketCreate = Body(...), db: Session = Depends(get_db)):
    category = classifier.classify(ticket.description)
    db_ticket = crud.create_ticket(db, subject=ticket.subject, description=ticket.description,
                                   email=ticket.email, category=category)
    return schemas.TicketOut(
        id=db_ticket.id,
        subject=db_ticket.subject,
        description=db_ticket.description,
        category=db_ticket.category.name,
        status=db_ticket.status,
        assigned_to=db_ticket.assigned_to,
        created_on=db_ticket.created_on
    )

@app.get("/tickets/", response_model=List[schemas.TicketOut])
def list_tickets(db: Session = Depends(get_db)):
    tickets = crud.get_tickets(db)
    return [
        schemas.TicketOut(
            id=t.id,
            subject=t.subject,
            description=t.description,
            category=t.category.name if t.category else None,
            status=t.status,
            assigned_to=t.assigned_to,
            created_on=t.created_on
        ) for t in tickets
    ]

@app.get("/tickets/export/")
def export_tickets(db: Session = Depends(get_db)):
    filename = utils.export_to_excel(db)
    return {"message": f"Tickets exported to {filename}"}
