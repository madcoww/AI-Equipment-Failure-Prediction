# test_domain.py
import pytest

class Incident:
    def __init__(self, asset_id, incident_type, severity):
        self.asset_id = asset_id
        self.incident_type = incident_type
        self.severity = severity
        self.status = "open"

    def resolve(self):
        self.status = "resolved"

def test_incident_creation():
    inc = Incident(1, "vibration", "high")
    assert inc.severity == "high"
    assert inc.status == "open"

def test_incident_resolve():
    inc = Incident(1, "crack", "medium")
    inc.resolve()
    assert inc.status == "resolved"

# 실행: pytest test_domain.py -v
