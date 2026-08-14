import requests

from src.threat_intel import check_ip

def test_check_ip():

    result= check_ip("213.120.100.1")
    

    assert result["ip"] == "213.120.100.1"

    assert result["found"] is False

  


def test_check_ip_api_failure(monkeypatch):

    def fake_get(url,timeout):
        raise requests.RequestException("API request failed")

    monkeypatch.setattr("src.threat_intel.requests.get", fake_get)

    result = check_ip("213.120.100.1")

    assert result is None
