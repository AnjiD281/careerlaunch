
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/healthy")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_application(auth_headers):
    application_data = {
        "company_name": "Amazon",
        "job_title": "Python Developer",
        "status": "Applied",
        "job_type": "Remote",
        "location": "Hyderabad",
        "job_url": "https://www.amazon.jobs/"
    }

    response = client.post(
        "/applications",
        json=application_data,
        headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["company_name"] == "Amazon"
    assert response.json()["job_title"] == "Python Developer"
    assert response.json()["status"] == "Applied"
    assert response.json()["id"] is not None


def test_get_application(auth_headers):
    client.post(
        "/applications",
        json={
            "company_name": "Amazon",
            "job_title": "Python Developer",
            "status": "Applied",
            "job_type": "Remote",
            "location": "Hyderabad",
            "job_url": "https://www.amazon.jobs/"
        },
        headers=auth_headers
    )

    response = client.get(
        "/applications",
        headers=auth_headers
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    applications = response.json()

    assert any(
        application["company_name"] == "Amazon"
        for application in applications
    )


def test_get_application_by_id(auth_headers):
    response = client.post(
        "/applications",
        json={
            "company_name": "Microsoft",
            "job_title": "Backend Developer",
            "status": "Applied",
            "job_type": "Remote",
            "location": "Hyderabad",
            "job_url": "https://careers.microsoft.com/"
        },
        headers=auth_headers
    )

    application_id = response.json()["id"]

    response = client.get(
        f"/applications/{application_id}",
        headers=auth_headers
    )

    assert response.status_code == 200
    assert response.json()["id"] == application_id
    assert response.json()["company_name"] == "Microsoft"


def test_get_application_not_found(auth_headers):
    response = client.get(
        "/applications/999999",
        headers=auth_headers
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Application not found or invalid id"


def test_update_application(auth_headers):
    response = client.post(
        "/applications",
        json={
            "company_name": "Google",
            "job_title": "Python Developer",
            "status": "Applied",
            "job_type": "Remote",
            "location": "Hyderabad",
            "job_url": "https://careers.google.com/"
        },
        headers=auth_headers
    )

    application_id = response.json()["id"]

    response = client.patch(
        f"/applications/{application_id}",
        json={"status": "Interview"},
        headers=auth_headers
    )

    assert response.status_code == 200
    assert response.json()["status"] == "Interview"
    assert response.json()["id"] == application_id


def test_update_application_invalid_status(auth_headers):
    response = client.post(
        "/applications",
        json={
            "company_name": "Amazon",
            "job_title": "Backend Developer",
            "status": "Applied",
            "job_type": "Remote",
            "location": "Hyderabad",
            "job_url": "https://www.amazon.jobs/"
        },
        headers=auth_headers
    )

    application_id = response.json()["id"]

    response = client.patch(
        f"/applications/{application_id}",
        json={"status": "Banana"},
        headers=auth_headers
    )

    assert response.status_code == 422


def test_delete_application(auth_headers):
    response = client.post(
        "/applications",
        json={
            "company_name": "Adobe",
            "job_title": "Python Developer",
            "status": "Applied",
            "job_type": "Remote",
            "location": "Hyderabad",
            "job_url": "https://www.adobe.com/"
        },
        headers=auth_headers
    )

    application_id = response.json()["id"]

    response = client.delete(
        f"/applications/{application_id}",
        headers=auth_headers
    )

    assert response.status_code == 204

    response = client.get(
        f"/applications/{application_id}",
        headers=auth_headers
    )

    assert response.status_code == 404
