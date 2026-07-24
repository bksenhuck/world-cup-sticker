from pathlib import Path
import cv2
import cv2
from utils.logger import get_logger

logger = get_logger(__name__)


class ImageCapture:
    def __init__(self, save_directory: str, frame=None):
        self.save_directory = Path(save_directory)
        self.save_directory.mkdir(parents=True, exist_ok=True)
        self.total_captures = 0

    logger.info("Saving captured images")
    def save_image(self, frame, filename: str):

        success = cv2.imwrite(str(self.save_directory / filename), frame)
        if not success:
            raise Exception(f"Failed to save image to {self.save_directory / filename}")    
        else:
            logger.info(f"Image saved to {self.save_directory / filename}")
            self.total_captures += 1
            logger.info(f"Total captures: {self.total_captures}")