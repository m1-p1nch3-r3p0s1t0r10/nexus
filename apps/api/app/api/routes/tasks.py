import uuid
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.entities import Task
from app.schemas.work import TaskRead,TaskTransition
from app.services.kernel import DomainError,transition_task
router=APIRouter(prefix="/tasks",tags=["Tasks"])
@router.get("/{task_id}",response_model=TaskRead)
def get_task(task_id:uuid.UUID,db:Session=Depends(get_db)):
    row=db.get(Task,task_id)
    if not row: raise HTTPException(404,"Tarea no encontrada.")
    return row
@router.post("/{task_id}/transition",response_model=TaskRead)
def post_transition(task_id:uuid.UUID,payload:TaskTransition,db:Session=Depends(get_db)):
    try: return transition_task(db,task_id,payload.status,payload.result_data)
    except DomainError as exc: raise HTTPException(exc.status_code,exc.message) from exc
