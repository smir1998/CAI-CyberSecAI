import numpy as np
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.svm import OneClassSVM
from typing import Dict, List
import pickle
import os

class MLIntrusionDetector:
    def __init__(self, model_path: str = None):
        self.model_path = model_path
        self.model = None
        self.anomaly_model = IsolationForest(contamination=0.1)
        
    def train(self, X: np.ndarray, y: np.ndarray):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model.fit(X, y)
        self.anomaly_model.fit(X)
        if self.model_path:
            os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
            with open(self.model_path, 'wb') as f:
                pickle.dump({'classifier': self.model, 'anomaly': self.anomaly_model}, f)

    def load(self):
        if self.model_path and os.path.exists(self.model_path):
            with open(self.model_path, 'rb') as f:
                data = pickle.load(f)  #nosec - trusted model file from training
                self.model = data['classifier']
                self.anomaly_model = data['anomaly']
        else:
            self.model = RandomForestClassifier()
            # Train with dummy data if no model file exists
            X_dummy = np.array([[0]*22] + [[1]*22] + [[0.5]*22])
            y_dummy = np.array([0, 1, 0])
            self.model.fit(X_dummy, y_dummy)
            self.anomaly_model.fit(X_dummy)
            
    def predict(self, features: np.ndarray) -> Dict:
        if self.model is None:
            self.load()
        
        prediction = self.model.predict(features)[0]
        proba = self.model.predict_proba(features)[0]
        anomaly_score = self.anomaly_model.score_samples(features)[0]
        
        return {
            "label": "Attack" if prediction == 1 else "Normal",
            "confidence": float(max(proba)),
            "anomaly_score": float(anomaly_score),
            "is_anomalous": anomaly_score < -0.5
        }
