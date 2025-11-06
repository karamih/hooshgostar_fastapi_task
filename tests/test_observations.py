import pytest
from tests.conftest import BASE_URL


def test_create_observation(client):
    payload = {
        "code": "111",
        "metric_value": 1,
        "description": "test",
        "metadata": {"a": "b"},
        "is_valid": False,
    }

    response = client.post(f"{BASE_URL}/observations/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["code"] == "111"
    assert data["is_valid"] is False


def test_get_all_observations(client):
    response = client.get(f"{BASE_URL}/observations")
    assert response.status_code == 200
    assert type(response.json()) == list


def test_get_observation(client):
    response = client.get(f"{BASE_URL}/observations/1")

    if response.status_code == 200:
        data = response.json()
        expected_keys = {
            "id",
            "code",
            "metric_value",
            "description",
            "metadata",
            "is_valid",
            "created_at",
        }
        assert expected_keys.issubset(
            data.keys()
        ), f"Missing expected keys: {expected_keys - data.keys()}"
    elif response.status_code == 404:
        body = response.json()
        assert "detail" in body and body["detail"] == "Observation not found"
    else:
        pytest.fail(f"Unexpected status code: {response.status_code}")


def test_update_observation(client):
    update_payload = {
        "description": "ttt",
        "metric_value": 5,
        "metadata": {"q": "ww"},
    }

    response = client.put(f"{BASE_URL}/observations/{1}", json=update_payload)
    if response.status_code == 200:
        assert response.status_code == 200

        data = response.json()
        assert data["description"] == "ttt"
        assert data["metric_value"] == 5
        assert "q" in data["metadata"]

        expected_keys = {
            "id",
            "code",
            "metric_value",
            "description",
            "metadata",
            "is_valid",
            "created_at",
        }
        assert expected_keys.issubset(
            data.keys()
        ), f"Missing expected keys: {expected_keys - data.keys()}"

    elif response.status_code == 404:
        body = response.json()
        assert "detail" in body and body["detail"] == "Observation not found"
    else:
        pytest.fail(f"Unexpected status code: {response.status_code}")


def test_delete_observation(client):
    payload = {
        "code": "a",
        "metric_value": 1,
        "description": "a",
        "metadata": {"a": "a"},
        "is_valid": True,
    }
    create_response = client.post(f"{BASE_URL}/observations/", json=payload)
    assert create_response.status_code == 201
    obs_id = create_response.json()["id"]

    delete_response = client.delete(f"{BASE_URL}/observations/{obs_id}")
    assert delete_response.status_code == 204

    get_response = client.get(f"{BASE_URL}/observations/{obs_id}")
    assert get_response.status_code == 404
    assert get_response.json()["detail"] == "Observation not found"
