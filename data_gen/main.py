from config import get_logger
from fldr_strct import create_folder_structure
from negative import generate_negative_images
from positive_anchor import capture_positive_anchor_images

logger = get_logger(__name__)


def run_pipeline():
    logger.info("Starting data generation pipeline.")

    logger.info("Step 1/3: Creating folder structure.")
    create_folder_structure()

    logger.info("Step 2/3: Generating negative images.")
    generate_negative_images()

    logger.info("Step 3/3: Capturing positive and anchor images.")
    capture_positive_anchor_images()

    logger.info("Data generation pipeline complete.")


if __name__ == "__main__":
    run_pipeline()
