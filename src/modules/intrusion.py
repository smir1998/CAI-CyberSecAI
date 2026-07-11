from src.ml import FeatureExtractor, MLIntrusionDetector
from src.utils import get_logger
import numpy as np

logger = get_logger("IntrusionDetection")

class IntrusionDetectionModule:
    def __init__(self, config):
        self.config = config
        self.extractor = FeatureExtractor()
        self.detector = MLIntrusionDetector(config.get('ml.model_path') if config else None)
        self.detector.load()

    def analyze_traffic(self, packet_data: dict) -> dict:
        logger.info("Analyzing network traffic...")
        features = self.extractor.extract_network_features(packet_data)
        result = self.detector.predict(features)
        return {
            "module": "Intrusion Detection",
            "input": packet_data,
            "result": result,
            "action": "Block" if result['label'] == "Attack" else "Allow"
        }
