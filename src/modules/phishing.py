import tldextract
from src.utils import get_logger

logger = get_logger("PhishingDetection")

class PhishingDetectionModule:
    def __init__(self, config):
        self.config = config
        self.known_legit = ["google.com", "microsoft.com", "apple.com", "amazon.com"]

    def analyze_url(self, url: str) -> dict:
        extracted = tldextract.extract(url)
        domain = f"{extracted.domain}.{extracted.suffix}"
        
        is_typosquat = self._check_typosquatting(domain)
        has_ip = extracted.domain.replace('.','').isdigit()
        length_score = len(url) > 50
        
        risk_score = sum([is_typosquat, has_ip, length_score])
        
        return {
            "module": "Phishing Detection",
            "url": url,
            "domain": domain,
            "risk_factors": {
                "typosquatting": is_typosquat,
                "ip_based": has_ip,
                "long_url": length_score
            },
            "risk_score": risk_score,
            "verdict": "Phishing" if risk_score >= 2 else "Safe"
        }

    def _check_typosquatting(self, domain: str) -> bool:
        for legit in self.known_legit:
            if legit in domain and legit != domain:
                return True
        return False
