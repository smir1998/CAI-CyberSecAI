#!/usr/bin/env python3
import argparse
import sys
from src.utils import get_logger

logger = get_logger("CAI-Main")

def main():
    parser = argparse.ArgumentParser(description="CAI CyberSecAI Framework")
    parser.add_argument('--module', choices=['ids', 'phishing', 'malware', 'scan', 'logs', 'intel'], help="Select module")
    parser.add_argument('--input', type=str, help="Input data (file, url, or text)")
    parser.add_argument('--api', action='store_true', help="Start API server")
    
    args = parser.parse_args()
    
    if args.api:
        logger.info("Starting API server...")
        import uvicorn
        from src.api.main import app
        uvicorn.run(app, host="0.0.0.0", port=8000)
    elif args.module:
        logger.info(f"Running module: {args.module}")
        print(f"Module {args.module} executed with input: {args.input}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
