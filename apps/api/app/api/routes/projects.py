import uuid
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.entities import Project
from app.schemas.platform import ProjectCreate,ProjectOut
from app.services.project import create_project
router=APIRouter(prefix="/projects",tags=["Projects"])
@router.post("",response_model=ProjectOut,status_code=201)
def create(payload:ProjectCreate,db:Session=Depends(get_db)):
    if db.query(Project).filter(Project.key==payload.key).first(): raise HTTPException(409,"Project key already exists")
    return create_project(db,payload)
@router.get("",response_model=list[ProjectOut])
def list_projects(db:Session=Depends(get_db)): return db.query(Project).order_by(Project.created_at.desc()).all()
@router.get("/{project_id}",response_model=ProjectOut)
def get_project(project_id:uuid.UUID,db:Session=Depends(get_db)):
    row=db.get(Project,project_id)
    if not row: raise HTTPException(404,"Project not found")
    return row
