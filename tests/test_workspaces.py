def test_create_and_read_workspace(client, auth_headers):
    payload = {"name": "تیم مهندسی", "description": "پروژه‌های اصلی"}
    res = client.post("/api/v1/workspaces/", json=payload, headers=auth_headers)
    assert res.status_code == 201
    data = res.json()
    assert data["name"] == "تیم مهندسی"
    workspace_id = data["id"]

    list_res = client.get("/api/v1/workspaces/", headers=auth_headers)
    assert list_res.status_code == 200
    assert len(list_res.json()) == 1

    get_res = client.get(f"/api/v1/workspaces/{workspace_id}", headers=auth_headers)
    assert get_res.status_code == 200
    assert get_res.json()["id"] == workspace_id
