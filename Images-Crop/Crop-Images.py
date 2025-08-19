import cv2
import os
import imagehash
from PIL import Image

# ====== CONFIG ======
VIDEO_PATH = "D:/Python_Developemnt/Images-Crop/traffic.mp4"
OUTPUT_DIR = "frames"
CROP_REGION = (100, 100, 400, 400)  # (x, y, w, h)

# create output folder
os.makedirs(OUTPUT_DIR, exist_ok=True)

# open video
cap = cv2.VideoCapture(VIDEO_PATH)

prev_hash = None
frame_count = 0
saved_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    # crop region of interest
    x, y, w, h = CROP_REGION
    crop = frame[y:y+h, x:x+w]

    # compute hash of cropped image
    pil_img = Image.fromarray(cv2.cvtColor(crop, cv2.COLOR_BGR2RGB))
    curr_hash = imagehash.average_hash(pil_img)

    # save only if different from previous
    if prev_hash is None or curr_hash - prev_hash > 5:  # threshold
        filename = os.path.join(OUTPUT_DIR, f"frame_{frame_count}.jpg")
        cv2.imwrite(filename, crop)
        saved_count += 1
        prev_hash = curr_hash

print(f"✅ Done! Saved {saved_count} unique cropped frames.")
cap.release()
