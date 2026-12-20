import uuid
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.models.entities import WorkStatus
class MissionCreate(BaseModel):
    title: str=Field(min_length=3,max_length=200); objective: str=Field(min_length=5)
    priority: int=Field(default=3,ge=1,le=5); budget_limit_usd: float|None=Field(default=None,gt=0)
class MissionRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: uuid.UUID; title: str; objective: str; status: WorkStatus; priority: int
    budget_limit_usd: float|None; created_at: datetime
class TaskCreate(BaseModel):
    title: str=Field(min_length=3,max_length=200); description: str=""
    priority: int=Field(default=3,ge=1,le=5); assigned_agent_id: uuid.UUID|None=None
    depends_on: list[uuid.UUID]=Field(default_factory=list); input_data: dict=Field(default_factory=dict)
class TaskRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: uuid.UUID; mission_id: uuid.UUID; parent_task_id: uuid.UUID|None; assigned_agent_id: uuid.UUID|None
    title: str; description: str; status: WorkStatus; priority: int; input_data: dict
    result_data: dict|None; created_at: datetime; updated_at: datetime
class TaskTransition(BaseModel):
    status: WorkStatus; result_data: dict|None=None
