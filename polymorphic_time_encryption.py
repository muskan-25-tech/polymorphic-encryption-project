import os
import time
import base64
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# -----------------------------
# Time-based key derivation
# -----------------------------
def derive_time_key(shared_secret: bytes, timestamp: int, nonce: bytes) -> bytes:
    material = shared_secret + timestamp.to_bytes(8, 'big') + nonce
    return hashlib.sha256(material).digest()

# -----------------------------
# Polymorphic Encryption
# -----------------------------
def encrypt_data(data: str, shared_secret: bytes, validity_seconds=120):
    nonce = os.urandom(12)                     # unique nonce (polymorphism)
    current_time = int(time.time())
    expiry_time = current_time + validity_seconds

    key = derive_time_key(shared_secret, current_time, nonce)
    aesgcm = AESGCM(key)

    ciphertext = aesgcm.encrypt(
        nonce,
        data.encode(),
        None
    )

    bundle = (
        nonce +
        expiry_time.to_bytes(8, 'big') +
        ciphertext
    )

    return base64.b64encode(bundle).decode()

# -----------------------------
# Time-based Decryption
# -----------------------------
def decrypt_data(bundle: str, shared_secret: bytes):
    try:
        bundle_bytes = base64.b64decode(bundle)

        nonce = bundle_bytes[:12]
        expiry_time = int.from_bytes(bundle_bytes[12:20], 'big')
        ciphertext = bundle_bytes[20:]

        current_time = int(time.time())

        if current_time > expiry_time:
            return " Decryption Failed: Time Expired"

        key = derive_time_key(shared_secret, current_time, nonce)
        aesgcm = AESGCM(key)

        plaintext = aesgcm.decrypt(
            nonce,
            ciphertext,
            None
        )

        return plaintext.decode()

    except Exception:
        return " Decryption Failed: Invalid or Tampered Data"

# -----------------------------
# Main Execution
# -----------------------------
if __name__ == "__main__":
    shared_secret = b"ORG_LEVEL_SECRET_KEY"

    message = input("Enter message to encrypt: ")

    encrypted_bundle = encrypt_data(message, shared_secret)

    print("\n Polymorphic Encrypted Bundle:")
    print(encrypted_bundle)

    print("\n Valid for 2 minutes only")

    time.sleep(130)   # demo delay

    result = decrypt_data(encrypted_bundle, shared_secret)
    print("\n Decryption Result:", result)


