from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
class ProjectCreate(BaseModel):
    key: str=Field(min_length=2,max_length=80,pattern=r"^[a-z0-9][a-z0-9_-]+$")
    name: str=Field(min_length=2,max_length=180); description: str=""; objective: str=""
    definition: dict=Field(default_factory=dict)
class ProjectOut(ProjectCreate):
    model_config=ConfigDict(from_attributes=True)
    id: UUID; status: str; created_at: datetime
class AgentDefinitionCreate(BaseModel):
    key: str; manifest: dict
class AgentDefinitionOut(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: UUID; key: str; version: int; manifest: dict; active: bool
class MemoryCreate(BaseModel):
    content: str=Field(min_length=1,max_length=20000); scope: str="project"; kind: str="note"
    project_id: UUID|None=None; agent_id: UUID|None=None; metadata: dict=Field(default_factory=dict)
class MemoryOut(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: UUID; project_id: UUID|None; agent_id: UUID|None; scope: str; kind: str; content: str; created_at: datetime
class EventOut(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: UUID; aggregate_type: str; aggregate_id: str; event_type: str; payload: dict; created_at: datetime
