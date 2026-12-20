import uuid
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.models.entities import AgentStatus
class AgentCreate(BaseModel):
    name: str=Field(min_length=2,max_length=120); role: str=Field(min_length=2,max_length=120)
    description: str|None=None; config: dict=Field(default_factory=dict)
class AgentUpdate(BaseModel):
    role: str|None=None; description: str|None=None; status: AgentStatus|None=None; config: dict|None=None
class AgentRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: uuid.UUID; name: str; role: str; description: str|None; status: AgentStatus; config: dict
    created_at: datetime; updated_at: datetime
