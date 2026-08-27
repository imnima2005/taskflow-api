def test_task_lifecycle_and_filtering(client, auth_headers):
    ws_res = client.post("/api/v1/workspaces/", json={"name": "WS1"}, headers=auth_headers)
    ws_id = ws_res.json()["id"]

    proj_res = client.post(
        "/api/v1/projects/",
        json={"name": "Proj1", "workspace_id": ws_id},
        headers=auth_headers,
    )
    proj_id = proj_res.json()["id"]

    client.post(
        "/api/v1/tasks/",
        json={
            "title": "نوشتن Unit Test",
            "project_id": proj_id,
            "status": "TODO",
            "priority": "HIGH",
        },
        headers=auth_headers,
    )
    client.post(
        "/api/v1/tasks/",
        json={
            "title": "دیپلوی سرور",
            "project_id": proj_id,
            "status": "DONE",
            "priority": "LOW",
        },
        headers=auth_headers,
    )

    filter_res = client.get(
        f"/api/v1/tasks/?project_id={proj_id}&status=DONE",
        headers=auth_headers,
    )
    assert filter_res.status_code == 200
    tasks = filter_res.json()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "دیپلوی سرور"

    search_res = client.get(
        f"/api/v1/tasks/?project_id={proj_id}&search=Unit",
        headers=auth_headers,
    )
    assert search_res.status_code == 200
    assert len(search_res.json()) == 1
    assert search_res.json()[0]["title"] == "نوشتن Unit Test"
