import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
results = model.predict("street.jpg", conf=0.25)
cv2.imwrite("result.jpg", results[0].plot())

boxes = results[0].boxes
classes = boxes.cls.tolist() if boxes is not None else []
print("Detected classes:", classes)
print("Saved annotated image to: result.jpg")