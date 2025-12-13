import os
import shutil
from collections import defaultdict

# ====== CHANGE THESE PATHS IF NEEDED ======
CELEBA_ROOT = r"D:\Face recogination project\Celeba"
IMAGE_DIR = os.path.join(CELEBA_ROOT, "img_align_celeba")
IDENTITY_FILE = os.path.join(CELEBA_ROOT, "identity_CelebA.txt")

OUTPUT_DIR = r"D:\Face recogination project\data_processed\celeba_identities"
MIN_IMAGES_PER_ID = 5
# ========================================

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Read identity mapping
id_map = defaultdict(list)

with open(IDENTITY_FILE, "r") as f:
    for line in f:
        img, pid = line.strip().split()
        id_map[pid].append(img)

print(f"Total identities found: {len(id_map)}")

kept = 0

for pid, images in id_map.items():
    if len(images) < MIN_IMAGES_PER_ID:
        continue

    person_dir = os.path.join(OUTPUT_DIR, f"id_{int(pid):06d}")
    os.makedirs(person_dir, exist_ok=True)

    for img in images:
        src = os.path.join(IMAGE_DIR, img)
        dst = os.path.join(person_dir, img)
        if os.path.exists(src):
            shutil.copy(src, dst)

    kept += 1

print(f"Identities kept (>= {MIN_IMAGES_PER_ID} images): {kept}")
print("CelebA identity separation COMPLETE.")
