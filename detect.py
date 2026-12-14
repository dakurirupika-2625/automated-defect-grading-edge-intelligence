import cv2
import numpy as np

from preprocess import preprocess_image
from Severity import calculate_severity


def detect_defect(image):
    """Create a threshold-based mask of candidate dark regions."""
    if image is None or image.size == 0:
        raise ValueError("Image could not be loaded.")

    _, blurred = preprocess_image(image)

    threshold = cv2.adaptiveThreshold(
        blurred,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        21,
        5,
    )

    kernel = np.ones((3, 3), dtype=np.uint8)
    opened = cv2.morphologyEx(threshold, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, kernel)
    return mask


def main():
    image_path = r"v1.1\images\screws_001.png"
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Image not found: {image_path}")

    mask = detect_defect(image)
    defect_pixels, total_pixels, percentage, grade = calculate_severity(mask)

    # Overlay candidate pixels in red.
    preview = image.copy()
    preview[mask > 0] = (0, 0, 255)

    label = f"DEMO {grade} | flagged area: {percentage:.2f}%"
    cv2.putText(
        preview,
        label,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2,
        cv2.LINE_AA,
    )

    cv2.imwrite("defect_preview.png", preview)
    print(f"Flagged area: {defect_pixels}/{total_pixels} pixels ({percentage:.2f}%)")
    print(f"Demo severity grade: {grade}")
    print("Saved preview to defect_preview.png")

    cv2.imshow("Threshold demo - red pixels are flagged", preview)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
