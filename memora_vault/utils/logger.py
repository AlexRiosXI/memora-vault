import logging
import sys
from pathlib import Path

def create_logger(name: str, filepath: str):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    Path(filepath).parent.mkdir(parents=True, exist_ok=True) 
    file_handler = logging.FileHandler(filepath)
    file_handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger


# Ejemplos de loggers
run_logger = create_logger("run", "logs/works.log")
init_logger = create_logger("init", "logs/init.log")




