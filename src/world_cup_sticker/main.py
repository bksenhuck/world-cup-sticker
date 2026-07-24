import cv2
from world_cup_sticker.capture import ImageCapture
from world_cup_sticker.camera import WebCamera
from utils.date_functions import get_current_date
from conf.settings import RAW_PATH
from utils.logger import get_logger
from world_cup_sticker.page_detector import PageDetector

logger = get_logger(__name__)


def main():
    """
    Main function to start the camera.
    """
    logger.info("Starting camera...")
    camera = WebCamera()
    logger.info("Opening camera...")
    camera.open_camera()

    logger.info("Initializing PageDetector...")
    page_detector = PageDetector()

    logger.info(f"Saving captured images to: {RAW_PATH}")
    capture = ImageCapture(save_directory=RAW_PATH)

    while True:

        frame = camera.stream_frame()

        #logger.info("Original frame captured from camera: {}".format(frame.shape))

        detected_frame = page_detector.detect_page(frame)

        #logger.info("Detected frame: {}".format(detected_frame.shape))        

        camera.show_camera_feed(detected_frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord(' '):
            # Capture the image when space is pressed
            filename = f"captured_image_{get_current_date()}.jpg"
            capture.save_image(detected_frame, filename)
        elif key == ord('q'):
            break

if __name__ == "__main__":
    main()  