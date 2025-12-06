from Crypto.Cipher import AES
import os

def generate_key():
    return os.urandom(16)

def encrypt_file(key, data: bytes):
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(data)
    return cipher.nonce + tag + ciphertext
