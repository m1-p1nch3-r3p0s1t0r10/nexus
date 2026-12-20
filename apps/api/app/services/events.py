from sqlalchemy.orm import Session
from app.models.entities import DomainEvent
def record_event(db: Session, aggregate_type: str, aggregate_id, event_type: str, payload: dict|None=None):
    event=DomainEvent(aggregate_type=aggregate_type,aggregate_id=str(aggregate_id),event_type=event_type,payload=payload or {})
    db.add(event)
    return event
