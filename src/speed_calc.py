import cv2
import numpy as np

# Kamera kalibrasyon degerini sahaya gore ayarla
# bu deger test ortaminda olculerek belirlendi
PIXEL_PER_METER = 8.5

lk_params = dict(
    winSize=(15, 15),
    maxLevel=2,
    criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 0.03)
)

prev_gray = None
prev_pts = None

def calculate_speed(frame, bbox, fps=30):
    global prev_gray, prev_pts

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    x1, y1, x2, y2 = bbox
    roi = gray[y1:y2, x1:x2]

    if prev_gray is None or prev_pts is None:
        prev_pts = cv2.goodFeaturesToTrack(roi, maxCorners=30, qualityLevel=0.3, minDistance=7)
        prev_gray = gray.copy()
        return None

    next_pts, status, _ = cv2.calcOpticalFlowPyrLK(prev_gray, gray, prev_pts, None, **lk_params)

    good_new = next_pts[status == 1]
    good_old = prev_pts[status == 1]

    if len(good_new) == 0:
        prev_gray = gray.copy()
        prev_pts = None
        return None

    # piksel mesafesini gercek mesafeye cevir
    pixel_dist = np.median(np.linalg.norm(good_new - good_old, axis=1))
    speed_kmh = (pixel_dist / PIXEL_PER_METER) * fps * 3.6

    prev_gray = gray.copy()
    prev_pts = cv2.goodFeaturesToTrack(roi, maxCorners=30, qualityLevel=0.3, minDistance=7)

    return round(speed_kmh, 1)
