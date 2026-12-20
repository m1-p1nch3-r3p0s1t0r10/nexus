import uuid
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.entities import Mission,Task
from app.schemas.work import MissionCreate,MissionRead,TaskCreate,TaskRead
from app.services.kernel import DomainError,create_mission,create_task
router=APIRouter(prefix="/missions",tags=["Missions"])
@router.post("",response_model=MissionRead,status_code=201)
def post_mission(payload:MissionCreate,db:Session=Depends(get_db)): return create_mission(db,payload)
@router.get("",response_model=list[MissionRead])
def list_missions(db:Session=Depends(get_db)): return db.scalars(select(Mission).order_by(Mission.created_at.desc())).all()
@router.get("/{mission_id}",response_model=MissionRead)
def get_mission(mission_id:uuid.UUID,db:Session=Depends(get_db)):
    row=db.get(Mission,mission_id)
    if not row: raise HTTPException(404,"Misión no encontrada.")
    return row
@router.post("/{mission_id}/tasks",response_model=TaskRead,status_code=201)
def post_task(mission_id:uuid.UUID,payload:TaskCreate,db:Session=Depends(get_db)):
    try: return create_task(db,mission_id,payload)
    except DomainError as exc: raise HTTPException(exc.status_code,exc.message) from exc
@router.get("/{mission_id}/tasks",response_model=list[TaskRead])
def list_tasks(mission_id:uuid.UUID,db:Session=Depends(get_db)):
    if not db.get(Mission,mission_id): raise HTTPException(404,"Misión no encontrada.")
    return db.scalars(select(Task).where(Task.mission_id==mission_id).order_by(Task.priority.asc())).all()
