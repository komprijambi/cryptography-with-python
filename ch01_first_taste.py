"""Chapter 1: a first taste of Python cryptography.

1. A Caesar cipher: learning code, completely insecure (Chapter 5 shows why).
2. Fernet from the `cryptography` library: real, hard-to-misuse encryption.
3. SHA-256: change one character and the fingerprint changes completely.
"""
import hashlib
from cryptography.fernet import Fernet


def caesar(text, shift):
    result = ""
    for ch in text.upper():
        if ch.isalpha():
            result += chr((ord(ch) - ord("A") + shift) % 26 + ord("A"))
        else:
            result += ch
    return result


secret = caesar("MEET ME AFTER CLASS", 3)
print("Ciphertext:", secret)
print("Decrypted: ", caesar(secret, -3))
print()

key = Fernet.generate_key()          # a fresh random key; keep it secret
f = Fernet(key)
token = f.encrypt(b"Meet me after class")
print("Key length (characters):", len(key))
print("Token starts with:", token[:20], "...")
print("Decrypted:", f.decrypt(token))
print()

for msg in [b"Meet me after class", b"Meet me after class.", b"meet me after class"]:
    print(hashlib.sha256(msg).hexdigest()[:32], msg)
