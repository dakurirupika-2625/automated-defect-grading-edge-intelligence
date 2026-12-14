# Automated Defect Grading in Edge Intelligence:
# Uncertainty-Quantified Visual Inspection and Severity Grading

A Python and OpenCV prototype for visual inspection. It preprocesses an image, creates a threshold-based mask of candidate regions, and assigns a provisional severity grade based on the percentage of pixels flagged.

## Current status

This is an early prototype. The detector uses image thresholding; it does not yet provide validated defect detection, uncertainty quantification, or edge-device deployment. Severity thresholds are provisional and should be replaced with the criteria defined by the project’s reference paper or application.

The MVTec Screws dataset contains screw and nut images with object type and oriented bounding-box annotations. It does not provide defect labels or severity grades, so it cannot by itself validate defect grading.

## Project files

- `preprocess.py` — converts an image to grayscale and applies Gaussian blur.
- `detect.py` — creates a candidate-region mask and displays or saves a sample result.
- `Severity.py` — calculates flagged area and assigns a provisional grade.
- `inspect_dataset.py` — dataset inspection helper.

## Requirements

- Python 3
- OpenCV (`opencv-python`)
- NumPy

Install dependencies:

```bash
python -m pip install opencv-python numpy
