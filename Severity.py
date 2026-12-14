import cv2


def calculate_severity(mask):
    """Grade the percentage of pixels marked in a binary mask."""
    if mask is None or mask.size == 0:
        raise ValueError("Invalid defect mask.")

    total_pixels = mask.shape[0] * mask.shape[1]
    defect_pixels = cv2.countNonZero(mask)
    percentage = defect_pixels / total_pixels * 100

    if percentage == 0:
        grade = "GOOD"
    elif percentage <= 5:
        grade = "MINOR"
    elif percentage <= 20:
        grade = "MAJOR"
    else:
        grade = "REJECT"

    return defect_pixels, total_pixels, percentage, grade
