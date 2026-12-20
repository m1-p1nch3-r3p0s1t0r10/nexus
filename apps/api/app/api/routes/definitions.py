from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.entities import AgentDefinition
from app.schemas.platform import AgentDefinitionCreate,AgentDefinitionOut
from app.services.events import record_event
router=APIRouter(prefix="/agent-definitions",tags=["Agent Definitions"])
@router.post("",response_model=AgentDefinitionOut,status_code=201)
def create(payload:AgentDefinitionCreate,db:Session=Depends(get_db)):
    if db.query(AgentDefinition).filter_by(key=payload.key).first(): raise HTTPException(409,"Definition key already exists")
    required={"name","role","system_prompt"}
    if not required.issubset(payload.manifest): raise HTTPException(422,f"Manifest requires: {', '.join(sorted(required))}")
    row=AgentDefinition(key=payload.key,manifest=payload.manifest); db.add(row); db.flush()
    record_event(db,"agent_definition",row.id,"agent_definition.created",{"key":row.key})
    db.commit(); db.refresh(row); return row
@router.get("",response_model=list[AgentDefinitionOut])
def list_definitions(db:Session=Depends(get_db)): return db.query(AgentDefinition).order_by(AgentDefinition.key).all()
