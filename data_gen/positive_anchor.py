import uuid

import cv2

from config import ANCHOR_PATH, POSITIVE_PATH, get_logger

logger = get_logger(__name__)


def capture_positive_anchor_images():
    POSITIVE_PATH.mkdir(parents=True, exist_ok=True)
    ANCHOR_PATH.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        logger.error("Could not open webcam.")
        return

    logger.info("Webcam capture started. Press 'p' for positive, 'a' for anchor, 'q' to quit.")

    try:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                logger.warning("No frame captured. Exiting...")
                break

            # Crop the frame to a fixed 250x250 region of interest
            frame = frame[120:120 + 250, 200:200 + 250, :]

            key = cv2.waitKey(1) & 0xFF
            if key == ord("p"):
                imgname = POSITIVE_PATH / f"{uuid.uuid1()}.jpg"
                cv2.imwrite(str(imgname), frame)
                logger.info("Saved positive image: %s", imgname)
            elif key == ord("a"):
                imgname = ANCHOR_PATH / f"{uuid.uuid1()}.jpg"
                cv2.imwrite(str(imgname), frame)
                logger.info("Saved anchor image: %s", imgname)
            elif key == ord("q"):
                logger.info("Exiting...")
                break

            cv2.imshow("Image Collection", frame)
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    capture_positive_anchor_images()
