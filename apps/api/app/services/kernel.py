import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import (
    Agent,
    AgentStatus,
    Mission,
    Task,
    TaskDependency,
    WorkStatus,
)
from app.services.events import record_event


class DomainError(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


ALLOWED_TRANSITIONS = {
    WorkStatus.DRAFT: {WorkStatus.PENDING, WorkStatus.CANCELLED},
    WorkStatus.PENDING: {WorkStatus.READY, WorkStatus.BLOCKED, WorkStatus.CANCELLED},
    WorkStatus.READY: {WorkStatus.RUNNING, WorkStatus.BLOCKED, WorkStatus.CANCELLED},
    WorkStatus.RUNNING: {WorkStatus.COMPLETED, WorkStatus.FAILED, WorkStatus.CANCELLED},
    WorkStatus.BLOCKED: {WorkStatus.READY, WorkStatus.CANCELLED},
    WorkStatus.FAILED: {WorkStatus.READY, WorkStatus.CANCELLED},
    WorkStatus.COMPLETED: set(),
    WorkStatus.CANCELLED: set(),
}


def create_agent(db: Session, payload) -> Agent:
    if db.scalar(select(Agent).where(Agent.name == payload.name)):
        raise DomainError("Ya existe un agente con ese nombre.", 409)

    row = Agent(**payload.model_dump())
    db.add(row)
    db.flush()
    record_event(
        db,
        "agent",
        row.id,
        "agent.created",
        {"name": row.name, "role": row.role},
    )
    db.commit()
    db.refresh(row)
    return row


def create_mission(db: Session, payload) -> Mission:
    row = Mission(**payload.model_dump(), status=WorkStatus.PENDING)
    db.add(row)
    db.flush()
    record_event(
        db,
        "mission",
        row.id,
        "mission.created",
        {"title": row.title, "priority": row.priority},
    )
    db.commit()
    db.refresh(row)
    return row


def create_task(db: Session, mission_id: uuid.UUID, payload) -> Task:
    if not db.get(Mission, mission_id):
        raise DomainError("Misión no encontrada.", 404)

    if len(set(payload.depends_on)) != len(payload.depends_on):
        raise DomainError("La lista de dependencias no puede contener duplicados.", 422)

    data = payload.model_dump(exclude={"depends_on"})
    if data.get("assigned_agent_id"):
        agent = db.get(Agent, data["assigned_agent_id"])
        if not agent or agent.status != AgentStatus.ACTIVE:
            raise DomainError("El agente asignado no existe o no está activo.", 422)

    task = Task(mission_id=mission_id, **data)
    db.add(task)
    db.flush()

    for dep_id in payload.depends_on:
        dependency = db.get(Task, dep_id)
        if (
            not dependency
            or dependency.mission_id != mission_id
            or dep_id == task.id
        ):
            db.rollback()
            raise DomainError(
                "Cada dependencia debe ser otra tarea existente de la misma misión.",
                422,
            )
        db.add(
            TaskDependency(
                task_id=task.id,
                depends_on_task_id=dep_id,
            )
        )

    record_event(
        db,
        "task",
        task.id,
        "task.created",
        {
            "mission_id": str(mission_id),
            "title": task.title,
            "assigned_agent_id": (
                str(task.assigned_agent_id) if task.assigned_agent_id else None
            ),
            "depends_on": [str(dep_id) for dep_id in payload.depends_on],
        },
    )
    db.commit()
    db.refresh(task)
    return task


def transition_task(
    db: Session,
    task_id: uuid.UUID,
    target: WorkStatus,
    result_data: dict | None = None,
) -> Task:
    # Lock the row where supported (e.g. PostgreSQL) so concurrent commands
    # cannot both validate against the same previous state.
    task = db.scalar(
        select(Task).where(Task.id == task_id).with_for_update()
    )
    if not task:
        raise DomainError("Tarea no encontrada.", 404)

    previous_status = task.status
    if target not in ALLOWED_TRANSITIONS[previous_status]:
        raise DomainError(
            f"Transición no permitida: {previous_status.value} -> {target.value}.",
            409,
        )

    if target == WorkStatus.READY:
        dependencies = db.scalars(
            select(TaskDependency).where(TaskDependency.task_id == task_id)
        ).all()
        if any(
            not (prerequisite := db.get(Task, dependency.depends_on_task_id))
            or prerequisite.status != WorkStatus.COMPLETED
            for dependency in dependencies
        ):
            raise DomainError(
                "La tarea no puede estar lista: tiene dependencias sin completar.",
                409,
            )

    task.status = target
    if result_data is not None:
        task.result_data = result_data

    record_event(
        db,
        "task",
        task.id,
        "task.transitioned",
        {
            "from_status": previous_status.value,
            "to_status": target.value,
        },
    )
    db.commit()
    db.refresh(task)
    return task
