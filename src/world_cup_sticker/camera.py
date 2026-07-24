import cv2


def start_camera():
    """
    Starts the camera and returns the video capture object.
    """
    camera = cv2.VideoCapture(0)  # 0 is the default camera index
    if not camera.isOpened():
        raise Exception("Could not open camera.")

    while True:
        ret, frame = camera.read()
        if not ret:
            raise Exception("Could not read frame from camera.")

        cv2.imshow("Camera", frame)

        # Press 'q' to exit the camera window
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()