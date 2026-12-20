def test_create_agent_and_list(client):
    r=client.post("/api/v1/agents",json={"name":"Planner","role":"planner","config":{"max_steps":5}})
    assert r.status_code==201 and r.json()["name"]=="Planner"
    assert client.get("/api/v1/agents").json()[0]["role"]=="planner"
def test_duplicate_agent_name_is_conflict(client):
    body={"name":"Researcher","role":"research"}
    assert client.post("/api/v1/agents",json=body).status_code==201
    assert client.post("/api/v1/agents",json=body).status_code==409
def test_task_dependency_blocks_ready_until_prerequisite_completed(client):
    m=client.post("/api/v1/missions",json={"title":"Build MVP","objective":"Create a working MVP"}).json()
    a=client.post(f"/api/v1/missions/{m['id']}/tasks",json={"title":"Design schema"}).json()
    b=client.post(f"/api/v1/missions/{m['id']}/tasks",json={"title":"Create API","depends_on":[a["id"]]}).json()
    assert client.post(f"/api/v1/tasks/{b['id']}/transition",json={"status":"ready"}).status_code==409
    for status in ("ready","running","completed"):
        assert client.post(f"/api/v1/tasks/{a['id']}/transition",json={"status":status,"result_data":{"ok":True}}).status_code==200
    assert client.post(f"/api/v1/tasks/{b['id']}/transition",json={"status":"ready"}).status_code==200
def test_invalid_task_transition_returns_conflict(client):
    m=client.post("/api/v1/missions",json={"title":"Test flow","objective":"Test status transitions"}).json()
    t=client.post(f"/api/v1/missions/{m['id']}/tasks",json={"title":"Implement kernel"}).json()
    assert client.post(f"/api/v1/tasks/{t['id']}/transition",json={"status":"completed"}).status_code==409
