RAW_PATH = 'data/raw' 

# Size of the page to be detected (in cm)
PAGE_WIDTH_CM = 23  # size of the album page in cm (width)
PAGE_HEIGHT_CM = 27  # size of the album page in cm (height)
RATIO = PAGE_WIDTH_CM / PAGE_HEIGHT_CM  # Aspect ratio of the page
UPPER_RATIO_LIMIT = RATIO * 1.1  # Upper limit for the aspect ratio of the detected page
LOWER_RATIO_LIMIT = RATIO * 0.9  # Lower limit for the aspect ratio of the detected page