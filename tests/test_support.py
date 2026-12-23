from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_get_orders():
    response = client.get("/orders/")
    assert response.status_code == 200


def test_get_escalations():
    response = client.get("/escalations/")
    assert response.status_code == 200
    
def test_risky_question_escalation():
    response = client.post(
        "/support/chat",
        json={
            "question": "I want to report fraud",
            "order_id": 1
        }
    )

    assert response.status_code == 200
    assert response.json()["escalated"] is True


def test_order_question():
    response = client.post(
        "/support/chat",
        json={
            "question": "Where is my laptop?",
            "order_id": 1
        }
    )

    assert response.status_code == 200
    assert response.json()["escalated"] is False
    assert response.json()["answer"]    