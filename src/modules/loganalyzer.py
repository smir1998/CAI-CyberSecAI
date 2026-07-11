from src.ml import FeatureExtractor
from src.utils import get_logger
import re

logger = get_logger("LogAnalysis")

class LogAnalysisModule:
    def __init__(self, config):
        self.config = config
        self.extractor = FeatureExtractor()

    def analyze_log(self, log_line: str) -> dict:
        anomalies = []
        if re.search(r'failed|error|denied', log_line, re.IGNORECASE):
            anomalies.append("Suspicious keyword detected")
        if re.search(r'root|admin', log_line, re.IGNORECASE):
            anomalies.append("Privileged user activity")
            
        return {
            "module": "Log Analysis",
            "input": log_line,
            "anomalies": anomalies,
            "risk_level": "High" if len(anomalies) > 1 else "Low" if anomalies else "None"
        }
