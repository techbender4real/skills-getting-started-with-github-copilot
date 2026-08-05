def test_signup_missing_email_returns_422(client):
    response = client.post("/activities/Basketball Team/signup")

    assert response.status_code == 422


def test_unregister_missing_email_returns_422(client):
    response = client.delete("/activities/Basketball Team/signup")

    assert response.status_code == 422
