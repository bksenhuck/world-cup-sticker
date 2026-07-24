import cv2
from utils.logger import get_logger

logger = get_logger(__name__)

class WebCamera:
    def __init__(self):
        self.camera =  None

    logger.info("WebCamera initialized.")
    def open_camera(self):
        """
        Opens the camera.
        """
        self.camera = cv2.VideoCapture(0)  # 0 is the default camera index

        if not self.camera.isOpened():
            raise Exception("Could not open camera.")
        logger.info("Camera opened successfully.")
    

    logger.info("Closing camera feed.")
    def close_camera_feed(self):
        """
        Closes the camera.
        """
        if self.camera:
            self.camera.release()
        cv2.destroyAllWindows()
        logger.info("Camera feed closed.")


    logger.info("Streaming frame from camera.")
    def stream_frame(self):
        """
        Captures an image from the camera and saves it to the specified directory.
        """
        if not self.camera:
            raise Exception("Camera is not opened.")

        ret, frame = self.camera.read()

        if not ret:
            raise Exception("Could not read frame from camera.")    
        return frame


    logger.info("Showing camera feed.")
    def show_camera_feed(self, frame=None, window_name="Camera Feed"):
        """
        Displays the camera feed in a window.
        """
        cv2.imshow(window_name, frame)