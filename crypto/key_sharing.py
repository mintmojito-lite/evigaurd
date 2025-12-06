# Fake key sharing for demo mode
def split_key(key: bytes, num_shares=5, threshold=3):
    return [
        (i, key.hex())  # dummy shares for demo
        for i in range(1, num_shares + 1)
    ]
