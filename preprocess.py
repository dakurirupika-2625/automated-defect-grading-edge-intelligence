import cv2


def preprocess_image(image):
    """Convert a color image to grayscale and smooth it."""
    if image is None or image.size == 0:
        raise ValueError("Image could not be loaded.")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    return gray, blurred
