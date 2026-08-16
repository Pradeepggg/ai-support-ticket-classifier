from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_account_login_ticket():
    response = client.post(
        "/classify",
        json={
            "subject": "Unable to login",
            "body": "I cannot access my account after resetting my password."
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["category"] == "Account & Login"
    assert data["urgency"] == "High"
    assert data["assigned_team"] == "Account Support"
    assert data["human_review"] is False


def test_security_ticket():
    response = client.post(
        "/classify",
        json={
            "subject": "Someone hacked my account",
            "body": "I noticed unauthorized activity on my account."
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["category"] == "Security"
    assert data["urgency"] == "Critical"
    assert data["assigned_team"] == "Security Team"
    assert data["human_review"] is False


def test_billing_ticket():
    response = client.post(
        "/classify",
        json={
            "subject": "Charged twice",
            "body": "My card was charged twice for the same subscription."
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["category"] == "Billing & Payments"
    assert data["urgency"] == "High"
    assert data["assigned_team"] == "Billing Team"


def test_technical_ticket():
    response = client.post(
        "/classify",
        json={
            "subject": "Server is down",
            "body": "Our team cannot access the application because the server is down."
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["category"] == "Technical Issue"
    assert data["urgency"] == "High"
    assert data["assigned_team"] == "Technical Support"


def test_feature_request():
    response = client.post(
        "/classify",
        json={
            "subject": "Add dark mode",
            "body": "Could you add a dark mode feature?"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["category"] == "Product/Feature Request"
    assert data["urgency"] == "Low"
    assert data["assigned_team"] == "Product Team"


def test_ambiguous_ticket_goes_to_human_review():
    response = client.post(
        "/classify",
        json={
            "subject": "Something is wrong",
            "body": "It is not working properly. Please fix it."
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["category"] == "General Support"
    assert data["confidence"] == 0.50
    assert data["assigned_team"] == "Human Review"
    assert data["human_review"] is True


def test_batch_classification():
    tickets = [
        {
            "subject": "Unable to login",
            "body": "I cannot access my account."
        },
        {
            "subject": "Charged twice",
            "body": "My card was charged twice."
        },
        {
            "subject": "Server is down",
            "body": "The server is currently down."
        }
    ]

    response = client.post(
        "/classify/batch",
        json=tickets
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_tickets"] == 3
    assert len(data["results"]) == 3