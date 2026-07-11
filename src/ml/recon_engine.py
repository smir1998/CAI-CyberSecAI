import socket
import struct
from typing import List, Dict

class ReconnaissanceEngine:
    def __init__(self):
        pass

    def resolve_host(self, hostname: str) -> Dict:
        try:
            ip = socket.gethostbyname(hostname)
            return {"hostname": hostname, "ip": ip, "status": "success"}
        except socket.gaierror:
            return {"hostname": hostname, "ip": None, "status": "failed"}

    def scan_port(self, host: str, port: int, timeout: float = 1.0) -> Dict:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return {
            "host": host,
            "port": port,
            "open": result == 0,
            "service": self._guess_service(port) if result == 0 else "unknown"
        }

    def _guess_service(self, port: int) -> str:
        services = {
            22: "SSH", 80: "HTTP", 443: "HTTPS",
            21: "FTP", 25: "SMTP", 53: "DNS",
            3306: "MySQL", 5432: "PostgreSQL"
        }
        return services.get(port, "Unknown")
