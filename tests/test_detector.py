from reporter import save_alert
import json 
from detector import failed_login_attempts
from alert import create_alert
from src import threat_intel

def test_failed_login_attempts():
    events = [

        { "event": "LOGIN_FAILED", "ip": "203.0.113.15" },

        { "event": "LOGIN_FAILED", "ip": "203.0.113.15" },

        { "event": "LOGIN_FAILED", "ip": "203.0.113.15" }

    ]

    result = failed_login_attempts(events)
    assert result == { "203.0.113.15": 3 }


def test_successful_login_attempts():
    events = [

        { "event": "LOGIN_SUCCESS", "ip": "203.0.113.15" }
    ]
    result = failed_login_attempts(events)
    assert result == {}


def test_multiple_ips_failed_login_attempts():
    events = [

        { "event": "LOGIN_FAILED", "ip": "203.0.113.15" },

        { "event": "LOGIN_FAILED", "ip": "192.0.122.16" },

        { "event": "LOGIN_FAILED", "ip": "203.0.113.15" }

    ]

    result = failed_login_attempts(events)
    assert result == { "203.0.113.15": 2, "192.0.122.16": 1 }


def test_create_alert():

    threat_intel = {"ip": "203.0.113.15", "found": False, "message": "IP address not found in GreyNoise database."}
    alert = create_alert("203.0.113.15", 3, threat_intel)

    assert alert["alert_type"] == "Brute Force Attack"
    assert alert["severity"] == "HIGH"
    assert alert["source_ip"] == "203.0.113.15"
    assert alert["failed_attempts"] == 3
    assert alert["description"] == "Multiple failed login attempts detected from IP address 203.0.113.15."
    assert alert["threat_intelligence"] == threat_intel

def test_save_alert(tmp_path, monkeypatch ):
    reports_folder = tmp_path / "reports"
    reports_folder.mkdir()

    monkeypatch.chdir(tmp_path)

    alert = {

        "alert_type": "Brute Force Attack",
        "severity": "HIGH",
        "source_ip": "203.0.113.15",
        "failed_attempts": 3,
        "description": "Multiple failed login attempts detected from IP address "
    }

    save_alert(alert)
    

    with open(reports_folder / "alerts.json", "r") as file:
        saved_alert = json.load(file)

        assert saved_alert == [alert]


def test_save_alert_multiple(tmp_path, monkeypatch):
    reports_folder = tmp_path / "reports"
    reports_folder.mkdir()

    monkeypatch.chdir(tmp_path)

    alert_1 = {

        "alert_type": "Brute Force Attack",
        "severity": "HIGH",
        "source_ip": "203.0.113.15",
        "failed_attempts": 3,
        "description": "Multiple failed login attempts detected from IP address 203.0.113.15 "
    }

    alert_2 = {

        "alert_type": "Brute Force Attack",
        "severity": "HIGH",
        "source_ip": "192.0.122.16",
        "failed_attempts": 2,
        "description": "Multiple failed login attempts detected from IP address 192.0.122.16 "
    }

    save_alert(alert_1)
    save_alert(alert_2)

    with open(reports_folder / "alerts.json", "r") as file:
        saved_alerts = json.load(file)

        assert saved_alerts == [alert_1, alert_2]
