import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.modules.intrusion import IntrusionDetectionModule
from src.modules.phishing import PhishingDetectionModule
from src.modules.loganalyzer import LogAnalysisModule
from src.utils.config_manager import ConfigManager

class DummyConfig:
    def get(self, key, default=None):
        return default

def test_intrusion_detection():
    mod = IntrusionDetectionModule(DummyConfig())
    res = mod.analyze_traffic({"protocol": "tcp", "src_bytes": 100, "dst_bytes": 200})
    assert "result" in res
    assert "action" in res

def test_phishing_safe():
    mod = PhishingDetectionModule(DummyConfig())
    res = mod.analyze_url("https://google.com")
    assert res["verdict"] == "Safe"

def test_phishing_suspicious():
    mod = PhishingDetectionModule(DummyConfig())
    res = mod.analyze_url("https://go0gle.com.malware.net")
    assert res["risk_score"] > 0

def test_log_analysis():
    mod = LogAnalysisModule(DummyConfig())
    res = mod.analyze_log("Failed login attempt for root")
    assert "anomalies" in res
    assert len(res["anomalies"]) > 0

def test_config_manager():
    import tempfile
    with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        f.write("app:\n  name: test\n")
        fname = f.name
    try:
        cm = ConfigManager(fname)
        assert cm.get('app.name') == "test"
    finally:
        os.unlink(fname)
