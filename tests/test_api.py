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


def test_kernel_writes_domain_events_for_successful_commands(client):
    agent = client.post(
        "/api/v1/agents",
        json={"name": "Audited Planner", "role": "planner"},
    )
    assert agent.status_code == 201, agent.text

    mission = client.post(
        "/api/v1/missions",
        json={"title": "Audited mission", "objective": "Verify atomic domain events"},
    )
    assert mission.status_code == 201, mission.text

    task = client.post(
        f"/api/v1/missions/{mission.json()['id']}/tasks",
        json={"title": "Audited task"},
    )
    assert task.status_code == 201, task.text

    transition = client.post(
        f"/api/v1/tasks/{task.json()['id']}/transition",
        json={"status": "ready"},
    )
    assert transition.status_code == 200, transition.text

    events = client.get("/api/v1/events").json()
    event_types = {event["event_type"] for event in events}
    assert {
        "agent.created",
        "mission.created",
        "task.created",
        "task.transitioned",
    }.issubset(event_types)

    transition_event = next(
        event for event in events if event["event_type"] == "task.transitioned"
    )
    assert transition_event["payload"] == {
        "from_status": "pending",
        "to_status": "ready",
    }


def test_rejected_transition_does_not_write_domain_event(client):
    mission = client.post(
        "/api/v1/missions",
        json={"title": "Rejected transition", "objective": "Preserve event consistency"},
    ).json()
    task = client.post(
        f"/api/v1/missions/{mission['id']}/tasks",
        json={"title": "Pending task"},
    ).json()

    before = client.get("/api/v1/events").json()
    response = client.post(
        f"/api/v1/tasks/{task['id']}/transition",
        json={"status": "completed"},
    )
    after = client.get("/api/v1/events").json()

    assert response.status_code == 409
    assert len(after) == len(before)


def test_duplicate_task_dependencies_are_rejected(client):
    mission = client.post(
        "/api/v1/missions",
        json={"title": "Dependency validation", "objective": "Reject duplicate edges"},
    ).json()
    prerequisite = client.post(
        f"/api/v1/missions/{mission['id']}/tasks",
        json={"title": "Prerequisite task"},
    ).json()

    response = client.post(
        f"/api/v1/missions/{mission['id']}/tasks",
        json={
            "title": "Dependent task",
            "depends_on": [prerequisite["id"], prerequisite["id"]],
        },
    )

    assert response.status_code == 422
