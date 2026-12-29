"""Chapter 2: verify your installation and meet hashlib, hmac and secrets."""
import hashlib
import hmac
import secrets
import sys

import cryptography
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

print("Python      ", sys.version.split()[0])
print("cryptography", cryptography.__version__)

# Published test value: SHA-256("abc") always begins ba7816bf8f01cfea
digest = hashlib.sha256(b"abc").hexdigest()
assert digest.startswith("ba7816bf8f01cfea")
print("SHA-256 of 'abc':", digest[:16], "...")

# Authenticated encryption end to end
key = AESGCM.generate_key(bit_length=256)
nonce = secrets.token_bytes(12)
ct = AESGCM(key).encrypt(nonce, b"installation test", None)
pt = AESGCM(key).decrypt(nonce, ct, None)
print("Round trip OK:", pt == b"installation test", "| ciphertext bytes:", len(ct))

# The standard library tools used throughout the book
print(secrets.token_hex(16))      # 16 random bytes as 32 hex characters
print(secrets.randbelow(100))     # a random integer from 0 to 99
print(hmac.new(b"key", b"message", hashlib.sha256).hexdigest()[:24], "...")
