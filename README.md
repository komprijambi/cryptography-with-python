# Cryptography with Python: companion code (free chapters)

Free, runnable Python code that goes with the opening chapters of
**[Cryptography with Python: A Hands-On Beginner's Guide from Classical Ciphers to Modern Encryption](https://leanpub.com/cryptographywithpython)** by Kompri (Avicenna Library, 2026).

The book teaches cryptography by building it: you write classical ciphers in Python
and break them, then use AES, hashes, MACs, RSA, elliptic curves and digital
signatures correctly with the widely used `cryptography` library.

## What is in this repository

| File | Chapter | What it does |
|---|---|---|
| `ch01_first_taste.py` | 1. What Is Cryptography? | A Caesar cipher (learning code, insecure), real encryption with Fernet, and how SHA-256 changes completely when one character changes |
| `ch02_check_install.py` | 2. Setting Up Your Python Environment | Checks your installation against a published SHA-256 test value, runs AES-GCM end to end, and introduces `hashlib`, `hmac` and `secrets` |

## Run it

```bash
pip install -r requirements.txt
python ch01_first_taste.py
python ch02_check_install.py
```

Everything also runs in Google Colab.

## The complete book

The full book has 22 chapters in five parts (foundations, classical ciphers,
symmetric cryptography, public-key cryptography, and cryptography in the real world,
including TLS and post-quantum standards such as ML-KEM), plus 10 labs and 3
projects: a classical cipher breaker, an encrypted file vault and a small secure
messaging system.

- Leanpub: https://leanpub.com/cryptographywithpython
- All books: https://avicennalibrary.com

## About the author

Kompri is an Indonesian academic, author and educator based in Jambi, Indonesia,
with more than seventeen years of academic experience and some fifty published books.

## License

The code in this repository is released under the MIT License. The book text is not
included and remains under the author's copyright. The Caesar cipher is for learning
only; never use it to protect real data.
