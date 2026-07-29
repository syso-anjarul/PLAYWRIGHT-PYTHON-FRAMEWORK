import logging
from pathlib import Path
import sys

LOG_DIR=Path(__file__).resolve().parent.parent/"reports"/"logs"
LOG_DIR.mkdir(parents=True,exist_ok=True)
LOG_FILE=LOG_DIR/"test_executions.log"

def get_logger(name: str ="Playwrite Test")->logging.Logger:
    logger=logging.getLogger(name)

    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)

    File_handlers=logging.FileHandler(LOG_FILE, mode='a',encoding='utf-8')
    logger.addHandler(File_handlers)

    return logger