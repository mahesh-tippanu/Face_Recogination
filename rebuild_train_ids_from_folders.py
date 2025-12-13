import os
import random

BASE = r"D:\Face recogination project\data_processed"
CELEBA_DIR = os.path.join(BASE, "celeba_identities")
SPLITS_DIR = os.path.join(BASE, "splits")

os.makedirs(SPLITS_DIR, exist_ok=True)

ids = sorted([
    d for d in os.listdir(CELEBA_DIR)
    if os.path.isdir(os.path.join(CELEBA_DIR, d))
])

print("Total identities:", len(ids))

random.seed(42)
random.shuffle(ids)

n = len(ids)
train = ids[:int(0.7*n)]
val   = ids[int(0.7*n):int(0.85*n)]
test  = ids[int(0.85*n):]

for name, data in [("train_ids.txt", train),
                   ("val_ids.txt", val),
                   ("test_ids.txt", test)]:
    with open(os.path.join(SPLITS_DIR, name), "w") as f:
        f.write("\n".join(data))

print("Splits rebuilt directly from folder names.")
