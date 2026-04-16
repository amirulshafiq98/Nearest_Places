import sys
from pathlib import Path

# Add the project root folder to Python's import path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from logic import geocoding


class FakeResponse:
    """
    Fake version of requests.Response
    It only needs a .json() method for this test.
    """
    def __init__(self, payload):
        self.payload = payload

    def json(self):
        return self.payload


def test_populate_coordinates_success(monkeypatch):
    """
    Test that a valid API result fills Latitude and Longitude correctly.
    """

    def fake_get(url, timeout=10):
        return FakeResponse({
            "found": 1,
            "results": [
                {
                    "LATITUDE": "1.3000",
                    "LONGITUDE": "103.8000"
                }
            ]
        })

    # Replace requests.get in geocoding.py with our fake version
    monkeypatch.setattr(geocoding.requests, "get", fake_get)

    # Skip sleeping during tests
    monkeypatch.setattr(geocoding.time, "sleep", lambda x: None)

    rows = [
        {"Postal Code": "123456"}
    ]

    result = geocoding.populate_coordinates(rows)

    assert result[0]["Latitude"] == 1.3
    assert result[0]["Longitude"] == 103.8


def test_populate_coordinates_not_found(monkeypatch):
    """
    Test that when API returns found = 0,
    the function sets Latitude and Longitude to None.
    """

    def fake_get(url, timeout=10):
        return FakeResponse({
            "found": 0,
            "results": []
        })

    monkeypatch.setattr(geocoding.requests, "get", fake_get)
    monkeypatch.setattr(geocoding.time, "sleep", lambda x: None)

    rows = [
        {"Postal Code": "999999"}
    ]

    result = geocoding.populate_coordinates(rows)

    assert result[0]["Latitude"] is None
    assert result[0]["Longitude"] is None


def test_populate_coordinates_api_error(monkeypatch):
    """
    Test that if requests.get raises an error,
    the function does not crash and returns None coordinates.
    """

    def fake_get(url, timeout=10):
        raise Exception("API is down")

    monkeypatch.setattr(geocoding.requests, "get", fake_get)
    monkeypatch.setattr(geocoding.time, "sleep", lambda x: None)

    rows = [
        {"Postal Code": "123456"}
    ]

    result = geocoding.populate_coordinates(rows)

    assert result[0]["Latitude"] is None
    assert result[0]["Longitude"] is None


def test_populate_coordinates_uses_cache(monkeypatch):
    """
    Test that repeated postal codes only trigger one API call.
    """

    call_count = {"count": 0}

    def fake_get(url, timeout=10):
        call_count["count"] += 1
        return FakeResponse({
            "found": 1,
            "results": [
                {
                    "LATITUDE": "1.4000",
                    "LONGITUDE": "103.9000"
                }
            ]
        })

    monkeypatch.setattr(geocoding.requests, "get", fake_get)
    monkeypatch.setattr(geocoding.time, "sleep", lambda x: None)

    rows = [
        {"Postal Code": "123456"},
        {"Postal Code": "123456"},
        {"Postal Code": "123456"}
    ]

    result = geocoding.populate_coordinates(rows)

    assert result[0]["Latitude"] == 1.4
    assert result[1]["Latitude"] == 1.4
    assert result[2]["Latitude"] == 1.4

    assert result[0]["Longitude"] == 103.9
    assert result[1]["Longitude"] == 103.9
    assert result[2]["Longitude"] == 103.9

    # This is the important caching check
    assert call_count["count"] == 1