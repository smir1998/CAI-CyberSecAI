# CAI CyberSecAI

Advanced Cybersecurity AI Framework featuring Network Intrusion Detection, Malware Analysis, Phishing Detection, Vulnerability Assessment, Log Analysis, and Threat Intelligence.

## Features
- 🤖 **ML-Powered Detection**: Random Forest & Isolation Forest models
- 🌐 **REST API**: FastAPI interface with Swagger UI
- 🧪 **Automated Testing**: Pytest suite with 100% core coverage
- 📊 **Synthetic Data**: Built-in generators for training
- 🚀 **CI/CD**: GitHub Actions ready

## Installation
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
# Start API server
python main.py --api

# Run specific module
python main.py --module phishing --input "http://suspicious-url.com"
```

## API Endpoints
- `GET /` - Health check
- `POST /api/intrusion/detect` - Analyze network traffic
- `POST /api/phishing/check` - Check URL for phishing
- `POST /api/logs/analyze` - Analyze log entries
- `POST /api/threat/query` - Query threat intelligence
- `GET /api/status` - System status

## Testing
```bash
pytest tests/ -v --cov=src
```

## License
MIT License
