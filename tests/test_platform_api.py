def test_project_create_and_list(client):
    r=client.post("/api/v1/projects",json={"key":"demo-project","name":"Demo Project","objective":"Ship a working API"})
    assert r.status_code==201,r.text
    assert r.json()["key"]=="demo-project"
    assert client.get("/api/v1/projects").status_code==200
def test_agent_definition_requires_contract(client):
    assert client.post("/api/v1/agent-definitions",json={"key":"bad","manifest":{"name":"Bad"}}).status_code==422
    good={"key":"planner-v1","manifest":{"name":"Planner","role":"planner","system_prompt":"Plan tasks"}}
    assert client.post("/api/v1/agent-definitions",json=good).status_code==201
def test_memory_store_and_search(client):
    r=client.post("/api/v1/memories",json={"content":"The project uses FastAPI and PostgreSQL","scope":"project","kind":"decision"})
    assert r.status_code==201,r.text
    assert len(client.get("/api/v1/memories/search?q=FastAPI").json())==1
