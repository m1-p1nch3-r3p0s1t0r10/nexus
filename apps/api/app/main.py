from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import agents,health,missions,tasks,projects,definitions,memories,events
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine
from app.models import entities  # noqa: F401
@asynccontextmanager
async def lifespan(app:FastAPI):
    # Development bootstrap only; replace with reviewed Alembic migrations before production.
    Base.metadata.create_all(bind=engine)
    yield
app=FastAPI(title=settings.app_name,version="0.2.0",lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=settings.cors_origin_list,allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
for router in (health.router,agents.router,missions.router,tasks.router,projects.router,definitions.router,memories.router,events.router):
    app.include_router(router,prefix=settings.api_v1_prefix)
@app.get("/")
def root(): return {"name":settings.app_name,"version":"0.2.0","docs":"/docs"}
