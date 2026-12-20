from app.models.entities import MemoryRecord
class MemoryService:
    """Canonical relational memory; vector indexing awaits an explicitly configured embedder."""
    def store(self, db, payload):
        row=MemoryRecord(project_id=payload.project_id,agent_id=payload.agent_id,scope=payload.scope,
            kind=payload.kind,content=payload.content,metadata_json=payload.metadata)
        db.add(row); db.flush()
        return row
    def search_text(self, db, query: str, project_id=None, limit=10):
        q=db.query(MemoryRecord).filter(MemoryRecord.content.ilike(f"%{query}%"))
        if project_id: q=q.filter(MemoryRecord.project_id==project_id)
        return q.order_by(MemoryRecord.created_at.desc()).limit(limit).all()
