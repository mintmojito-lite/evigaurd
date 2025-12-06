import os

STORAGE_DIR = "stored_evidence"
os.makedirs(STORAGE_DIR, exist_ok=True)

def save_encrypted_file(data: bytes):
    file_path = os.path.join(STORAGE_DIR, f"enc_{len(os.listdir(STORAGE_DIR))}.bin")
    with open(file_path, "wb") as f:
        f.write(data)
    return file_path
