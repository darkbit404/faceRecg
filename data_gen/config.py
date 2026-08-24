import logging
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
POSITIVE_PATH = DATA_DIR / "positive"
NEGATIVE_PATH = DATA_DIR / "negative"
ANCHOR_PATH = DATA_DIR / "anchor"

LFW_ZIP_PATH = PROJECT_ROOT / "lfw.zip"
LFW_DIR = PROJECT_ROOT / "lfw"
LFW_IMAGES_PATH = LFW_DIR / "images"


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s", "%H:%M:%S"))
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        logger.propagate = False
    return logger
