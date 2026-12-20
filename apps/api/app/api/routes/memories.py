from fastapi import APIRouter,Depends,HTTPException,Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.entities import Project,Agent
from app.schemas.platform import MemoryCreate,MemoryOut
from app.services.memory import MemoryService
from app.services.events import record_event
router=APIRouter(prefix="/memories",tags=["Memory"])
service=MemoryService()
@router.post("",response_model=MemoryOut,status_code=201)
def store(payload:MemoryCreate,db:Session=Depends(get_db)):
    if payload.project_id and not db.get(Project,payload.project_id): raise HTTPException(404,"Project not found")
    if payload.agent_id and not db.get(Agent,payload.agent_id): raise HTTPException(404,"Agent not found")
    row=service.store(db,payload); record_event(db,"memory",row.id,"memory.stored",{"scope":row.scope,"kind":row.kind})
    db.commit(); db.refresh(row); return row
@router.get("/search",response_model=list[MemoryOut])
def search(q:str=Query(min_length=2),project_id:str|None=None,limit:int=10,db:Session=Depends(get_db)):
    return service.search_text(db,q,project_id,max(1,min(limit,50)))
