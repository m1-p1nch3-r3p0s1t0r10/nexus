import uuid
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.entities import Agent
from app.schemas.agent import AgentCreate,AgentRead,AgentUpdate
from app.services.kernel import DomainError,create_agent
router=APIRouter(prefix="/agents",tags=["Agents"])
@router.post("",response_model=AgentRead,status_code=201)
def post_agent(payload:AgentCreate,db:Session=Depends(get_db)):
    try: return create_agent(db,payload)
    except DomainError as exc: raise HTTPException(exc.status_code,exc.message) from exc
@router.get("",response_model=list[AgentRead])
def list_agents(db:Session=Depends(get_db)): return db.scalars(select(Agent).order_by(Agent.created_at.desc())).all()
@router.get("/{agent_id}",response_model=AgentRead)
def get_agent(agent_id:uuid.UUID,db:Session=Depends(get_db)):
    row=db.get(Agent,agent_id)
    if not row: raise HTTPException(404,"Agente no encontrado.")
    return row
@router.patch("/{agent_id}",response_model=AgentRead)
def patch_agent(agent_id:uuid.UUID,payload:AgentUpdate,db:Session=Depends(get_db)):
    row=db.get(Agent,agent_id)
    if not row: raise HTTPException(404,"Agente no encontrado.")
    for key,value in payload.model_dump(exclude_unset=True).items(): setattr(row,key,value)
    db.commit(); db.refresh(row); return row
