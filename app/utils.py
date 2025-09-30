import pandas as pd
from sqlalchemy.orm import Session
from . import models

def export_to_excel(db: Session, filename: str = "tickets.xlsx"):
    tickets = db.query(models.Ticket).all()
    data = []
    for t in tickets:
        data.append({
            "ID": t.id,
            "Subject": t.subject,
            "Description": t.description,
            "Category": t.category.name if t.category else None,
            "Status": t.status,
            "Assigned To": t.assigned_to,
            "Created On": t.created_on
        })
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    return filename
