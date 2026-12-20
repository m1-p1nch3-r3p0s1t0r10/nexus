from fastapi import APIRouter
from sqlalchemy import text
from app.core.config import settings
from app.db.session import engine
from app.schemas.common import HealthResponse
router=APIRouter(tags=["System"])
@router.get("/health",response_model=HealthResponse)
def health():
    services={}
    try:
        with engine.connect() as conn: conn.execute(text("SELECT 1"))
        services["postgres"]="ok"
    except Exception: services["postgres"]="error"
    try:
        from redis import Redis
        Redis.from_url(settings.redis_url,socket_connect_timeout=1).ping(); services["redis"]="ok"
    except Exception: services["redis"]="error"
    try:
        from qdrant_client import QdrantClient
        QdrantClient(url=settings.qdrant_url,timeout=1).get_collections(); services["qdrant"]="ok"
    except Exception: services["qdrant"]="error"
    return HealthResponse(status="ok" if all(v=="ok" for v in services.values()) else "degraded",services=services)
