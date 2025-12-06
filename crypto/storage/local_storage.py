import os
from uuid import uuid4

STORAGE_DIR = "evidence_files"

if not os.path.exists(STORAGE_DIR):
    os.makedirs(STORAGE_DIR)

def save_encrypted_file(data: bytes) -> str:
    """
    Save encrypted bytes to a file and return its path.
    """
    file_id = str(uuid4())
    file_path = os.path.join(STORAGE_DIR, f"{file_id}.bin")

    with open(file_path, "wb") as f:
        f.write(data)

    return file_path
