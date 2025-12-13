import os
import random

# ===== CHANGE PATH IF NEEDED =====
DATA_DIR = r"D:\Face recogination project\data_processed\celeba_identities"
OUTPUT_DIR = r"D:\Face recogination project\data_processed\splits"

TRAIN_RATIO = 0.70
VAL_RATIO   = 0.15
TEST_RATIO  = 0.15

RANDOM_SEED = 42
# =================================

assert abs(TRAIN_RATIO + VAL_RATIO + TEST_RATIO - 1.0) < 1e-6, "Ratios must sum to 1"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# List identities
identities = sorted([
    d for d in os.listdir(DATA_DIR)
    if os.path.isdir(os.path.join(DATA_DIR, d))
])

print(f"Total identities available: {len(identities)}")

random.seed(RANDOM_SEED)
random.shuffle(identities)

n_total = len(identities)
n_train = int(n_total * TRAIN_RATIO)
n_val   = int(n_total * VAL_RATIO)

train_ids = identities[:n_train]
val_ids   = identities[n_train:n_train + n_val]
test_ids  = identities[n_train + n_val:]

print(f"Train identities: {len(train_ids)}")
print(f"Validation identities: {len(val_ids)}")
print(f"Test identities: {len(test_ids)}")

# Save splits
def save_list(lst, path):
    with open(path, "w") as f:
        for item in lst:
            f.write(item + "\n")

save_list(train_ids, os.path.join(OUTPUT_DIR, "train_ids.txt"))
save_list(val_ids,   os.path.join(OUTPUT_DIR, "val_ids.txt"))
save_list(test_ids,  os.path.join(OUTPUT_DIR, "test_ids.txt"))

print("Train/Val/Test split COMPLETE.")
