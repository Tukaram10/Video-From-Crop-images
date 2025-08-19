import os
import imagehash
from PIL import Image

# ====== CONFIG ======
FRAMES_DIR = "frames"   # folder containing extracted frames
HASH_SIZE = 16          # larger = more sensitive
THRESHOLD = 5           # smaller = stricter duplicate removal

# track seen hashes
hashes = {}
removed = 0

for filename in os.listdir(FRAMES_DIR):
    path = os.path.join(FRAMES_DIR, filename)

    try:
        img = Image.open(path)
        img_hash = imagehash.average_hash(img, hash_size=HASH_SIZE)

        # check against existing
        duplicate_found = False
        for h in hashes:
            if abs(img_hash - h) <= THRESHOLD:
                duplicate_found = True
                break

        if duplicate_found:
            os.remove(path)  # delete duplicate
            removed += 1
        else:
            hashes[img_hash] = path

    except Exception as e:
        print(f"Skipping {filename}: {e}")

print(f"✅ Done! Removed {removed} duplicate images.")
