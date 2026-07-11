from src.utils import get_logger
import json

logger = get_logger("ThreatIntel")

class ThreatIntelModule:
    def __init__(self, config):
        self.config = config
        self.feeds = [] if not config else config.get('modules.threat_intel.feeds', [])

    def query_ioc(self, ioc: str, ioc_type: str) -> dict:
        found = False
        source = ""
        if "malware" in ioc.lower():
            found = True
            source = "AlienVault OTX"
            
        return {
            "module": "Threat Intelligence",
            "ioc": ioc,
            "type": ioc_type,
            "found": found,
            "source": source,
            "details": {"confidence": "High"} if found else {}
        }
