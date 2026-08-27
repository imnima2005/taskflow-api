def test_workspace_isolation_between_users(client, auth_headers, second_auth_headers):
    create_res = client.post(
        "/api/v1/workspaces/",
        json={"name": "پروژه محرمانه کاربر ۱"},
        headers=auth_headers,
    )
    assert create_res.status_code == 201
    workspace_id = create_res.json()["id"]

    res_list = client.get("/api/v1/workspaces/", headers=second_auth_headers)
    assert res_list.status_code == 200
    assert len(res_list.json()) == 0

    res_get = client.get(f"/api/v1/workspaces/{workspace_id}", headers=second_auth_headers)
    assert res_get.status_code == 404
