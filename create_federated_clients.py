import os
import random
from collections import defaultdict

# ===== CHANGE PATHS IF NEEDED =====
BASE_DIR = r"D:\Face recogination project\data_processed"
TRAIN_IDS_FILE = os.path.join(BASE_DIR, "splits", "train_ids.txt")
OUTPUT_DIR = os.path.join(BASE_DIR, "federated")

CLIENT_SETTINGS = [10, 20, 50]
RANDOM_SEED = 42

MIN_IDS_PER_CLIENT = 50   # ensures non-empty meaningful clients
MAX_IDS_PER_CLIENT = 150  # enforces non-IID skew
# =================================

random.seed(RANDOM_SEED)

# Load train identities
with open(TRAIN_IDS_FILE, "r") as f:
    train_ids = [line.strip() for line in f if line.strip()]

print(f"Total train identities: {len(train_ids)}")

random.shuffle(train_ids)

for num_clients in CLIENT_SETTINGS:
    print(f"\nCreating {num_clients} federated clients...")

    out_dir = os.path.join(OUTPUT_DIR, f"clients_{num_clients}")
    os.makedirs(out_dir, exist_ok=True)

    # Initialize empty clients
    clients = defaultdict(list)

    idx = 0
    for cid in range(num_clients):
        # Random non-IID client size
        size = random.randint(MIN_IDS_PER_CLIENT, MAX_IDS_PER_CLIENT)

        for _ in range(size):
            if idx >= len(train_ids):
                break
            clients[cid].append(train_ids[idx])
            idx += 1

    # Distribute remaining identities randomly
    remaining = train_ids[idx:]
    for rid in remaining:
        cid = random.randint(0, num_clients - 1)
        clients[cid].append(rid)

    # Save client files
    total_assigned = 0
    for cid, ids in clients.items():
        client_file = os.path.join(out_dir, f"client_{cid:02d}.txt")
        with open(client_file, "w") as f:
            for i in ids:
                f.write(i + "\n")
        total_assigned += len(ids)

    print(f"  Total identities assigned: {total_assigned}")
    print(f"  Saved to: {out_dir}")

print("\nFederated client split COMPLETE.")
