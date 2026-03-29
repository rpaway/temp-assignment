import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_signup_success():
    # Test creating a new user
    response = client.post(
        "/api/auth/signup",
        json={"email": "testuser@example.com", "password": "securepassword123"}
    )
    assert response.status_code == 200
    assert response.json()["message"] == "User created successfully"

def test_signin_and_profile_access():
    login_response = client.post(
        "/api/auth/signin",
        json={"email": "testuser@example.com", "password": "securepassword123"}
    )
    token = login_response.json()["access_token"]

    profile_response = client.get(
        "/api/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert profile_response.status_code == 200
    assert profile_response.json()["email"] == "testuser@example.com"

def test_invalid_login():
    response = client.post(
        "/api/auth/signin",
        json={"email": "wrong@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401
