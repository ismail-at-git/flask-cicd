# test_app.py - Automated tests using pytest
# These tests run in the CI pipeline to verify the app works before building Docker

import pytest
from app import app


@pytest.fixture
def client():
    # Set up a test client so we can make requests without running a real server
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home_route(client):
    # Check that the home route returns 200 OK
    response = client.get("/")
    assert response.status_code == 200


def test_health_route_status(client):
    # Check that /health returns 200 OK
    response = client.get("/health")
    assert response.status_code == 200


def test_health_route_json(client):
    # Check that /health returns the correct JSON body
    response = client.get("/health")
    data = response.get_json()
    assert data["status"] == "ok"
