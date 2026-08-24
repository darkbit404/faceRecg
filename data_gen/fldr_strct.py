import os

from config import ANCHOR_PATH, NEGATIVE_PATH, POSITIVE_PATH, get_logger

logger = get_logger(__name__)


def create_folder_structure():
    for path in (POSITIVE_PATH, NEGATIVE_PATH, ANCHOR_PATH):
        if path.exists():
            logger.info("%s already exists. Skipping.", path)
            continue
        os.makedirs(path)
        logger.info("Created %s", path)


if __name__ == "__main__":
    create_folder_structure()
