from fastapi.testclient import TestClient

from src.api import app


client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"


def test_rank_jobs_for_student():
    response = client.get("/rank/jobs/1")

    assert response.status_code == 200

    data = response.json()

    assert data["student_id"] == 1
    assert data["student_name"] == "Aarav Sharma"
    assert "results" in data
    assert len(data["results"]) > 0


def test_rank_candidates_for_job():
    response = client.get("/rank/candidates/101")

    assert response.status_code == 200

    data = response.json()

    assert data["job_id"] == 101
    assert data["job_title"] == "Junior Data Scientist"
    assert "results" in data
    assert len(data["results"]) > 0


def test_invalid_student():
    response = client.get("/rank/jobs/9999")

    assert response.status_code == 404


def test_invalid_job():
    response = client.get("/rank/candidates/9999")

    assert response.status_code == 404