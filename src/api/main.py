from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from typing import Optional, Dict, Any
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.config_manager import ConfigManager
from src.modules import (
    IntrusionDetectionModule, MalwareAnalysisModule,
    PhishingDetectionModule, VulnerabilityAssessmentModule,
    LogAnalysisModule, ThreatIntelModule
)

app = FastAPI(title="CAI CyberSecAI API", version="1.0.0")

config = None
try:
    config = ConfigManager()
except Exception as e:
    print(f"Warning: Config not loaded: {e}")

modules = {}

def get_auth(token: Optional[str] = Header(None)):
    if config:
        expected = config.get('api.auth_token')
        if token != expected:
            raise HTTPException(status_code=401, detail="Invalid Token")
    return True

class PacketInput(BaseModel):
    duration: float = 0.0
    protocol: str = "tcp"
    src_bytes: int = 0
    dst_bytes: int = 0
    logged_in: bool = False

class UrlInput(BaseModel):
    url: str

class LogInput(BaseModel):
    log_entry: str

class IocInput(BaseModel):
    ioc: str
    type: str = "ip"

@app.get("/")
def read_root():
    return {"status": "online", "service": "CAI CyberSecAI"}

@app.post("/api/intrusion/detect")
def detect_intrusion(data: PacketInput, auth: bool = Depends(get_auth)):
    if not modules.get('ids'):
        modules['ids'] = IntrusionDetectionModule(config)
    return modules['ids'].analyze_traffic(data.dict())

@app.post("/api/phishing/check")
def check_phishing(data: UrlInput, auth: bool = Depends(get_auth)):
    if not modules.get('phishing'):
        modules['phishing'] = PhishingDetectionModule(config)
    return modules['phishing'].analyze_url(data.url)

@app.post("/api/logs/analyze")
def analyze_log(data: LogInput, auth: bool = Depends(get_auth)):
    if not modules.get('logs'):
        modules['logs'] = LogAnalysisModule(config)
    return modules['logs'].analyze_log(data.log_entry)

@app.post("/api/threat/query")
def query_threat(data: IocInput, auth: bool = Depends(get_auth)):
    if not modules.get('intel'):
        modules['intel'] = ThreatIntelModule(config)
    return modules['intel'].query_ioc(data.ioc, data.type)

@app.get("/api/status")
def get_status():
    return {"modules_loaded": list(modules.keys()), "config_loaded": config is not None}
