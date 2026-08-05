SIGNUP_EMAIL = "copilot-test-student@mergington.edu"


def test_01_get_activities_returns_seeded_data(client):
    response = client.get("/activities")

    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, dict)
    assert "Chess Club" in data
    assert "Basketball Team" in data
    assert "participants" in data["Chess Club"]
    assert isinstance(data["Chess Club"]["participants"], list)


def test_02_signup_success(client):
    response = client.post(
        "/activities/Basketball Team/signup",
        params={"email": SIGNUP_EMAIL},
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": f"Signed up {SIGNUP_EMAIL} for Basketball Team"
    }


def test_03_signup_duplicate_returns_400(client):
    response = client.post(
        "/activities/Basketball Team/signup",
        params={"email": SIGNUP_EMAIL},
    )

    assert response.status_code == 400
    assert response.json() == {
        "detail": "Student already signed up for this activity"
    }


def test_04_unregister_success(client):
    response = client.delete(
        "/activities/Basketball Team/signup",
        params={"email": SIGNUP_EMAIL},
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": f"Removed {SIGNUP_EMAIL} from Basketball Team"
    }


def test_05_unregister_without_signup_returns_400(client):
    response = client.delete(
        "/activities/Basketball Team/signup",
        params={"email": SIGNUP_EMAIL},
    )

    assert response.status_code == 400
    assert response.json() == {
        "detail": "Student is not signed up for this activity"
    }


def test_06_unknown_activity_returns_404_for_signup(client):
    response = client.post(
        "/activities/Nonexistent Club/signup",
        params={"email": SIGNUP_EMAIL},
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}


def test_07_unknown_activity_returns_404_for_unregister(client):
    response = client.delete(
        "/activities/Nonexistent Club/signup",
        params={"email": SIGNUP_EMAIL},
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
