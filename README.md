Markdown-# Simple Object Detection (YOLOv8)

A lightweight Python script for object detection on images using the pretrained **YOLOv8n** (COCO) model from Ultralytics.

## Result Example

![Object Detection Result](result.jpg)

## Tech Stack
- **Python 3.12**
- **Ultralytics YOLOv8n** (pretrained on the COCO dataset)

## Project Structure
- `detect.py` — main script that loads YOLOv8n, runs inference on `street.jpg`, and saves the annotated output to `result.jpg`.
- `requirements.txt` — Python dependencies.
- `street.jpg` — sample input image.
- `result.jpg` — output image with detected bounding boxes and labels.

## Quick Start

1. Clone the repository:
   ```bash
   git clone [https://github.com/bereznojd906-cyber/simple-object-detection.git](https://github.com/bereznojd906-cyber/simple-object-detection.git)
   cd simple-object-detection