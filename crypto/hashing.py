import hashlib

def compute_hash(data: bytes):
    return hashlib.sha256(data).hexdigest()
