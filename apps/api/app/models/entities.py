import enum, uuid
from datetime import datetime, timezone
from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String, Text, UniqueConstraint, JSON, Uuid
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
JSON_TYPE = JSON().with_variant(JSONB, "postgresql")
def utcnow(): return datetime.now(timezone.utc)
class AgentStatus(str, enum.Enum):
    ACTIVE="active"; INACTIVE="inactive"; ARCHIVED="archived"
class WorkStatus(str, enum.Enum):
    DRAFT="draft"; PENDING="pending"; READY="ready"; RUNNING="running"; BLOCKED="blocked"; COMPLETED="completed"; FAILED="failed"; CANCELLED="cancelled"
class Agent(Base):
    __tablename__="agents"
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    name: Mapped[str]=mapped_column(String(120),unique=True,index=True)
    role: Mapped[str]=mapped_column(String(120))
    description: Mapped[str|None]=mapped_column(Text,nullable=True)
    status: Mapped[AgentStatus]=mapped_column(Enum(AgentStatus),default=AgentStatus.ACTIVE)
    config: Mapped[dict]=mapped_column(JSON_TYPE,default=dict)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow)
    updated_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow,onupdate=utcnow)
    tasks: Mapped[list["Task"]]=relationship(back_populates="assigned_agent")
class Mission(Base):
    __tablename__="missions"
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    title: Mapped[str]=mapped_column(String(200))
    objective: Mapped[str]=mapped_column(Text)
    status: Mapped[WorkStatus]=mapped_column(Enum(WorkStatus),default=WorkStatus.DRAFT)
    priority: Mapped[int]=mapped_column(Integer,default=3)
    budget_limit_usd: Mapped[float|None]=mapped_column(nullable=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow)
    tasks: Mapped[list["Task"]]=relationship(back_populates="mission",cascade="all, delete-orphan")
class Task(Base):
    __tablename__="tasks"
    __table_args__=(UniqueConstraint("mission_id","title",name="uq_task_title_per_mission"),)
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    mission_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("missions.id",ondelete="CASCADE"),index=True)
    parent_task_id: Mapped[uuid.UUID|None]=mapped_column(ForeignKey("tasks.id"),nullable=True)
    assigned_agent_id: Mapped[uuid.UUID|None]=mapped_column(ForeignKey("agents.id"),nullable=True)
    title: Mapped[str]=mapped_column(String(200))
    description: Mapped[str]=mapped_column(Text,default="")
    status: Mapped[WorkStatus]=mapped_column(Enum(WorkStatus),default=WorkStatus.PENDING)
    priority: Mapped[int]=mapped_column(Integer,default=3)
    input_data: Mapped[dict]=mapped_column(JSON_TYPE,default=dict)
    result_data: Mapped[dict|None]=mapped_column(JSON_TYPE,nullable=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow)
    updated_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow,onupdate=utcnow)
    mission: Mapped[Mission]=relationship(back_populates="tasks")
    assigned_agent: Mapped[Agent|None]=relationship(back_populates="tasks")
    dependencies: Mapped[list["TaskDependency"]]=relationship(foreign_keys="TaskDependency.task_id",cascade="all, delete-orphan")
class TaskDependency(Base):
    __tablename__="task_dependencies"
    __table_args__=(UniqueConstraint("task_id","depends_on_task_id",name="uq_task_dependency"),)
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    task_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("tasks.id",ondelete="CASCADE"),index=True)
    depends_on_task_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("tasks.id",ondelete="CASCADE"),index=True)
class Project(Base):
    __tablename__="projects"
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    key: Mapped[str]=mapped_column(String(80),unique=True,index=True)
    name: Mapped[str]=mapped_column(String(180))
    description: Mapped[str]=mapped_column(Text,default="")
    objective: Mapped[str]=mapped_column(Text,default="")
    status: Mapped[str]=mapped_column(String(30),default="active")
    definition: Mapped[dict]=mapped_column(JSON_TYPE,default=dict)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow)
    updated_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow,onupdate=utcnow)
class AgentDefinition(Base):
    __tablename__="agent_definitions"
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    key: Mapped[str]=mapped_column(String(100),unique=True,index=True)
    version: Mapped[int]=mapped_column(Integer,default=1)
    manifest: Mapped[dict]=mapped_column(JSON_TYPE,default=dict)
    active: Mapped[bool]=mapped_column(default=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow)
class MemoryRecord(Base):
    __tablename__="memories"
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    project_id: Mapped[uuid.UUID|None]=mapped_column(ForeignKey("projects.id",ondelete="CASCADE"),nullable=True,index=True)
    agent_id: Mapped[uuid.UUID|None]=mapped_column(ForeignKey("agents.id",ondelete="SET NULL"),nullable=True,index=True)
    scope: Mapped[str]=mapped_column(String(30),default="project")
    kind: Mapped[str]=mapped_column(String(40),default="note")
    content: Mapped[str]=mapped_column(Text)
    metadata_json: Mapped[dict]=mapped_column("metadata",JSON_TYPE,default=dict)
    qdrant_point_id: Mapped[str|None]=mapped_column(String(80),nullable=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow)
class DomainEvent(Base):
    __tablename__="domain_events"
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    aggregate_type: Mapped[str]=mapped_column(String(60),index=True)
    aggregate_id: Mapped[str]=mapped_column(String(80),index=True)
    event_type: Mapped[str]=mapped_column(String(100),index=True)
    payload: Mapped[dict]=mapped_column(JSON_TYPE,default=dict)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow,index=True)
