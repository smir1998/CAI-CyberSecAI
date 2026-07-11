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
        full_domain_with_subdomain = f"{extracted.subdomain}.{extracted.domain}.{extracted.suffix}".lstrip('.')
        
        is_typosquat = self._check_typosquatting(full_domain_with_subdomain)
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
        import difflib
        for legit in self.known_legit:
            legit_domain = legit.split('.')[0]  # Extract just the domain name
            # Check exact match or similar match
            if legit_domain in domain and legit != domain:
                return True
            # Check fuzzy matching (similarity > 80%)
            if legit_domain in domain.replace('0', 'o').replace('1', 'i').replace('5', 's').replace('3', 'e'):
                return True
            # Check if domain name is similar to legit domain (edit distance)
            parts = domain.split('.')
            for part in parts:
                if part and len(part) > 2:
                    similarity = difflib.SequenceMatcher(None, legit_domain, part).ratio()
                    if similarity > 0.8:
                        return True
        return False
