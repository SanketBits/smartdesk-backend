from pydantic import BaseModel
from datetime import datetime

class TicketCreate(BaseModel):
    subject: str
    description: str
    email: str

class TicketOut(BaseModel):
    id: int
    subject: str
    description: str
    category: str
    status: str
    assigned_to: str
    created_on: datetime

    class Config:
        from_attributes = True
