from sqlalchemy.orm import Session
from app.models.entities import Project
from app.services.events import record_event
def create_project(db: Session, data):
    row=Project(**data.model_dump()); db.add(row); db.flush()
    record_event(db,"project",row.id,"project.created",{"key":row.key,"name":row.name})
    db.commit(); db.refresh(row)
    return row
