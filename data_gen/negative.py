import os
import shutil

from config import LFW_DIR, LFW_IMAGES_PATH, LFW_ZIP_PATH, NEGATIVE_PATH, PROJECT_ROOT, get_logger

logger = get_logger(__name__)


def _extract_lfw():
    if LFW_DIR.exists():
        logger.info("lfw dataset already extracted. Skipping extraction.")
        return
    if not LFW_ZIP_PATH.exists():
        raise FileNotFoundError(f"{LFW_ZIP_PATH} not found. Place the lfw.zip archive at the project root.")
    shutil.unpack_archive(str(LFW_ZIP_PATH), extract_dir=str(PROJECT_ROOT))
    logger.info("lfw dataset extracted successfully.")


def _move_images_to_negative():
    moved_count = 0
    for directory in os.listdir(LFW_IMAGES_PATH):
        dir_path = os.path.join(LFW_IMAGES_PATH, directory)
        if os.path.isdir(dir_path):
            for file in os.listdir(dir_path):
                src_path = os.path.join(dir_path, file)
                dst_path = os.path.join(NEGATIVE_PATH, file)
                os.replace(src_path, dst_path)
                moved_count += 1
    logger.info("Moved %d images from lfw/images to data/negative.", moved_count)


def generate_negative_images():
    NEGATIVE_PATH.mkdir(parents=True, exist_ok=True)
    _extract_lfw()
    _move_images_to_negative()
    shutil.rmtree(LFW_DIR)
    logger.info("Removed the lfw directory.")


if __name__ == "__main__":
    generate_negative_images()
