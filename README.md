# Car Number Plate Recognition

This project implements a robust, real-time Optical Character Recognition (OCR) pipeline specifically designed for car number plates. It follows the "Three Steps" methodology: **Detection**, **Alignment**, and **OCR**.

## Features

- **Real-time Detection**: Uses classical OpenCV techniques (contours, aspect ratio filtering) for fast and efficient plate localization.
- **Image Enhancement**: Specialized alignment and binarization logic to improve OCR accuracy under varying lighting conditions.
- **Stable Recognition**: Implements a temporal consistency filter to prevent flickering and misreads in video streams.
- **Validation**: Regex-based filtering to ensure results adhere to standard number plate formats.

## Project Structure

- `main.py`: Entry point for the real-time pipeline.
- `src/detect.py`: Plate localization logic.
- `src/align.py`: Image rectification and preprocessing.
- `src/ocr.py`: Tesseract OCR integration.
- `src/validate.py`: Post-processing validation.
- `src/temporal.py`: Multi-frame consensus filtering.
- `src/camera.py`: OpenCV camera handling.

## Getting Started

### Prerequisites

- Python 3.x
- Tesseract OCR engine
- Dependencies from `requirements.txt`

### Installation

```bash
pip install -r requirements.txt
```

### Usage

Run the main pipeline using your default camera:
```bash
python3 main.py --source 0
```

To process a video file or specific image:
```bash
python3 main.py --source data/test_video.mp4
```

To save detected plates to the `data/plates/` directory:
```bash
python3 main.py --save
```

## Reference

This implementation is based on the book *"Car Number Plate Extraction in Three Steps"*.