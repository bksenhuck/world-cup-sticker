import cv2
import numpy as np
from utils.logger import get_logger
logger = get_logger(__name__)
from conf.settings import (
    UPPER_RATIO_LIMIT, 
    LOWER_RATIO_LIMIT,
    PAGE_WIDTH_CM,
    PAGE_HEIGHT_CM
    )

class PageDetector:
    def __init__(self):
        logger.info("PageDetector initialized.")
        pass

    def check_aspect_ratio(self, ratio):
        """
        Checks if the given aspect ratio is within the defined limits.
        """
        is_portrait = LOWER_RATIO_LIMIT <= ratio <= UPPER_RATIO_LIMIT
        is_landscape = (1 / UPPER_RATIO_LIMIT) <= ratio <= (1 / LOWER_RATIO_LIMIT)

        logger.info(f"Checking aspect ratio: {ratio:.2f} - Portrait: {is_portrait}, Landscape: {is_landscape}")
        return is_portrait or is_landscape  

    def order_points(self, points):
        """
        Orders the points in the order: top-left, top-right, bottom-right, bottom-left.
        """
        rect = np.zeros((4, 2), dtype="float32")

        local_points = points.reshape((4, 2))

        # The top-left point will have the smallest sum, whereas the bottom-right will have the largest sum
        s = local_points.sum(axis=1)
        rect[0] = local_points[np.argmin(s)] # top-left
        rect[2] = local_points[np.argmax(s)] # bottom-right

        # The top-right point will have the smallest difference, whereas the bottom-left will have the largest difference
        diff = np.diff(local_points, axis=1)
        rect[1] = local_points[np.argmin(diff)] # top-right
        rect[3] = local_points[np.argmax(diff)] # bottom-left

        return rect

    def warp_perspective(self, frame, corners):
        """
        Applies a perspective warp to the given frame using the source and destination points.
        """

        width = 800
        height = int(width * (PAGE_HEIGHT_CM / PAGE_WIDTH_CM))

        dest_points = np.array([[0, 0], [width - 1, 0], [width - 1, height - 1], [0, height - 1]], dtype="float32")

        # Compute the perspective transform matrix
        M = cv2.getPerspectiveTransform(corners, dest_points)

        # Apply the perspective warp
        warped_frame = cv2.warpPerspective(frame, M, (width, height))

        return warped_frame

    def return_original_frame(self, approx, frame):
        """
        Draws the detected page contour on the original frame and returns it.
        """
        copy_frame = frame.copy()  # Create a copy of the original frame to draw on
        # Draw the detected page contour on the original frame
        cv2.drawContours(copy_frame, [approx], -1, (0, 255, 0), 5)  # Draw in green with thickness 5
        #logger.info("Page detected.")
        return copy_frame           

    def detect_page(self, frame):
        """
        Detects the page in the given frame and returns the coordinates of the page corners.
        """

        # Convert the frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Apply Gaussian blur to reduce noise and improve edge detection
        blurred = cv2.GaussianBlur(
            gray, (7, 7), 0  )

        # Use Canny edge detection to find edges in the image
        edges = cv2.Canny(blurred, 50, 150) 

        # Debug: Show the edges for visual inspection
        cv2.imshow(
            "edges",
            edges
        )       

        # Find contours in the edged image
        contours, _ = cv2.findContours(
            edges, 
            cv2.RETR_EXTERNAL, 
            cv2.CHAIN_APPROX_SIMPLE
            )

        # If no contours are found, return the original frame
        if not contours:
            #logger.warning("No contours found.")
            return frame

        # Sort the contours by area and keep the largest one
        contours = sorted(contours, key=cv2.contourArea, reverse=True)  

        page_countour = None  # Initialize the page contour variable

        # Approximate the contour to a polygon and check if it has four points (indicating a page)
        for contour in contours:

            # Calculate the area of the detected contour
            area = cv2.contourArea(contour)

            # Remove small contours that are unlikely to be the page
            if area < 5:  # Adjust this threshold based on your needs
                logger.info(f"Contour area {area} is too small, skipping.")
                continue          
        
            # Approximate the contour to a polygon
            epsilon = 0.05 * cv2.arcLength(contour, True)
            approx = cv2.approxPolyDP(contour, epsilon, True)

            if len(approx) == 4:

                x,y,w,h = cv2.boundingRect(approx)

                current_ratio = w / h

                logger.info(f"Lower ratio limit: {LOWER_RATIO_LIMIT}")
                logger.info(f"Upper ratio limit: {UPPER_RATIO_LIMIT}")
                logger.info(f"Current ratio: {current_ratio:.2f}")

                if not self.check_aspect_ratio(current_ratio):
                    logger.info(f"Contour with bounding box ratio {current_ratio:.2f} is not a valid page, skipping.")
                    continue

                if current_ratio < LOWER_RATIO_LIMIT or current_ratio > UPPER_RATIO_LIMIT:
                    logger.info(f"Contour with bounding box ratio {current_ratio:.2f} is not a valid page, skipping.")
                    continue                

                # logger.info("Page detected.") 
                
                # Order the points of the detected page
                corners = self.order_points(approx.reshape(4, 2))

                # Warp the perspective of the frame to get a top-down view of the page
                warped_frame = self.warp_perspective(frame, corners)

                #return warped_frame

                return self.return_original_frame(
                    approx,
                    frame
                )
            
        #logger.warning("No page detected.")
        return frame