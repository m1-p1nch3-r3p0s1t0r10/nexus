from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.entities import DomainEvent
from app.schemas.platform import EventOut
router=APIRouter(prefix="/events",tags=["Events"])
@router.get("",response_model=list[EventOut])
def list_events(aggregate_type:str|None=None,aggregate_id:str|None=None,limit:int=100,db:Session=Depends(get_db)):
    query=db.query(DomainEvent)
    if aggregate_type: query=query.filter(DomainEvent.aggregate_type==aggregate_type)
    if aggregate_id: query=query.filter(DomainEvent.aggregate_id==aggregate_id)
    return query.order_by(DomainEvent.created_at.desc()).limit(max(1,min(limit,500))).all()
