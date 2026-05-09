import cv2
import numpy as np
from ultralytics import YOLO

# YOLOv8n kullandim, nano model yeterince hizli
# daha iyi accuracy icin yolov8m denenebilir ama edge'de agir olur
model = YOLO("yolov8n.pt")

VEHICLE_CLASSES = {"car", "truck", "bus", "motorcycle"}
CONFIDENCE = 0.5

def detect_vehicles(frame):
    results = model(frame, conf=CONFIDENCE, verbose=False)
    found = []

    for r in results:
        for box in r.boxes:
            label = model.names[int(box.cls[0])]
            if label not in VEHICLE_CLASSES:
                continue
            conf = float(box.conf[0])
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            found.append({
                "label": label,
                "conf": conf,
                "bbox": (x1, y1, x2, y2)
            })

    return found

def any_vehicle(frame):
    # QoD tetiklemeden once bu fonksiyon cagrilir
    return len(detect_vehicles(frame)) > 0

def analyze_driver(face_frame):
    # su an placeholder, fine-tune sonrasi guncellencek
    # TODO: telefon tespiti, emniyet kemeri, drowsiness
    return {
        "phone": False,
        "seatbelt": True,
        "drowsy": False
    }
