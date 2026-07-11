import sys
import os
from loguru import logger

def get_logger(name: str = "CAI"):
    logger.remove()
    logger.add(sys.stdout, format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name} | {message}", level="INFO")
    
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    logger.add(os.path.join(log_dir, "cai.log"), rotation="10 MB", retention="7 days")
    return logger.bind(name=name)
