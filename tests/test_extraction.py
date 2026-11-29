
from unittest.mock import patch, Mock

import requests

from extraction.cricket_api import api_get


def test_api_key_missing(monkeypatch):
    monkeypatch.setattr("extraction.cricket_api.API_KEY", "")

    result = api_get("players/ms-dhoni/stats")

    assert result["status"] == "skipped"


def test_api_http_error(monkeypatch):
    monkeypatch.setattr("extraction.cricket_api.API_KEY", "test")

    response = Mock()
    response.raise_for_status.side_effect = requests.HTTPError("http error")

    with patch("extraction.cricket_api.requests.get", return_value=response):
        result = api_get("search", {"q": "MS Dhoni"})

    assert result["status"] == "failed"
    assert "http error" in result["reason"]
