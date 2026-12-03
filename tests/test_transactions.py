
import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app({
        "TESTING": True,
        "DATABASE": str(
            tmp_path / "test_transactions.sqlite3"
        )
    })

    with app.test_client() as client:
        yield client


def test_service_information(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["service"] == (
        "Northstar Digital Banking"
    )


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_list_transactions(client):
    response = client.get("/api/transactions")

    assert response.status_code == 200

    data = response.get_json()

    assert data["count"] == 6
    assert len(data["transactions"]) == 6


def test_filter_transactions_by_category(client):
    response = client.get(
        "/api/transactions",
        query_string={"category": "Groceries"}
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["count"] == 2

    assert all(
        transaction["category"] == "Groceries"
        for transaction in data["transactions"]
    )


def test_unknown_category_returns_empty_list(client):
    response = client.get(
        "/api/transactions",
        query_string={"category": "Unknown"}
    )

    assert response.status_code == 200
    assert response.get_json()["count"] == 0


def test_category_with_special_characters(client):
    response = client.get(
        "/api/transactions",
        query_string={"category": "Customer's category"}
    )

    assert response.status_code == 200
    assert response.get_json()["count"] == 0


def test_search_transactions_by_merchant(client):
    response = client.get(
        "/api/transactions/search",
        query_string={"merchant": "Coffee"}
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["count"] == 1
    assert data["transactions"][0]["merchant"] == (
        "Harbour Coffee"
    )


def test_search_transactions_partial_match(client):
    response = client.get(
        "/api/transactions/search",
        query_string={"merchant": "Northstar"}
    )

    assert response.status_code == 200
    assert response.get_json()["count"] == 1


def test_search_transactions_no_results(client):
    response = client.get(
        "/api/transactions/search",
        query_string={"merchant": "Unknown Merchant"}
    )

    assert response.status_code == 200
    assert response.get_json()["count"] == 0


def test_search_transactions_missing_parameter(client):
    response = client.get("/api/transactions/search")

    assert response.status_code == 400

def test_search_transactions_with_apostrophe(client):
    response = client.get(
        "/api/transactions/search",
        query_string={"merchant": "O'Connor"}
    )

    assert response.status_code == 200
    assert response.get_json()["count"] == 0


def test_search_transactions_preserves_partial_matching(client):
    response = client.get(
        "/api/transactions/search",
        query_string={"merchant": "Harbour"}
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["count"] == 1
    assert data["transactions"][0]["merchant"] == (
        "Harbour Coffee"
    )