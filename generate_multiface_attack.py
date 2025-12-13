import os
import random
import shutil
import json

# ========= CONFIG =========
BASE_DIR = r"D:\Face recogination project\data_processed"
CELEBA_DIR = os.path.join(BASE_DIR, "celeba_identities")
FEDERATED_DIR = os.path.join(BASE_DIR, "federated", "clients_20")
OUTPUT_DIR = os.path.join(BASE_DIR, "attack_dataset")

ATTACK_FRACTION = 0.10
IMAGES_PER_ID = 3
RANDOM_SEED = 42
# ==========================

random.seed(RANDOM_SEED)

NORMAL_DIR = os.path.join(OUTPUT_DIR, "NormalPairs")
ATTACK_DIR = os.path.join(OUTPUT_DIR, "AttackPairs")
os.makedirs(NORMAL_DIR, exist_ok=True)
os.makedirs(ATTACK_DIR, exist_ok=True)

clients = sorted(os.listdir(FEDERATED_DIR))
num_clients = len(clients)

num_attack_clients = max(1, int(num_clients * ATTACK_FRACTION))
attack_clients = set(random.sample(clients, num_attack_clients))

print(f"Total clients: {num_clients}")
print(f"Malicious clients: {num_attack_clients}")

metadata = []

for client in clients:
    client_path = os.path.join(FEDERATED_DIR, client)

    with open(client_path, "r") as f:
        # 🔥 CRITICAL FIX: strip whitespace properly
        identities = [line.strip() for line in f if line.strip()]

    # 🔍 Debug: check how many folders actually exist
    valid = [i for i in identities if os.path.isdir(os.path.join(CELEBA_DIR, i))]

    print(f"{client}: raw={len(identities)}, valid={len(valid)}")

    if len(valid) < 2:
        print(f"Skipping {client} (not enough valid identities)")
        continue

    client_name = client.replace(".txt", "")

    if client in attack_clients:
        # ===== ATTACK CLIENT =====
        out_client = os.path.join(ATTACK_DIR, client_name)
        os.makedirs(out_client, exist_ok=True)

        target_id = random.choice(valid)
        donors = random.sample([i for i in valid if i != target_id], k=2)

        tgt_dir = os.path.join(out_client, target_id)
        os.makedirs(tgt_dir, exist_ok=True)

        # target images
        tgt_imgs = os.listdir(os.path.join(CELEBA_DIR, target_id))
        for img in random.sample(tgt_imgs, min(IMAGES_PER_ID, len(tgt_imgs))):
            shutil.copy(os.path.join(CELEBA_DIR, target_id, img),
                        os.path.join(tgt_dir, img))

        # donor images injected under same identity
        for donor in donors:
            donor_imgs = os.listdir(os.path.join(CELEBA_DIR, donor))
            for img in random.sample(donor_imgs, min(IMAGES_PER_ID, len(donor_imgs))):
                shutil.copy(os.path.join(CELEBA_DIR, donor, img),
                            os.path.join(tgt_dir, f"attack_{donor}_{img}"))

        metadata.append({
            "client": client_name,
            "type": "attack",
            "target": target_id,
            "donors": donors
        })

    else:
        # ===== NORMAL CLIENT =====
        out_client = os.path.join(NORMAL_DIR, client_name)
        os.makedirs(out_client, exist_ok=True)

        for identity in valid:
            id_dir = os.path.join(out_client, identity)
            os.makedirs(id_dir, exist_ok=True)

            imgs = os.listdir(os.path.join(CELEBA_DIR, identity))
            for img in random.sample(imgs, min(IMAGES_PER_ID, len(imgs))):
                shutil.copy(os.path.join(CELEBA_DIR, identity, img),
                            os.path.join(id_dir, img))

        metadata.append({
            "client": client_name,
            "type": "normal"
        })

with open(os.path.join(OUTPUT_DIR, "attack_metadata.json"), "w") as f:
    json.dump(metadata, f, indent=2)

print("Multi-face registration attack generation COMPLETE.")
