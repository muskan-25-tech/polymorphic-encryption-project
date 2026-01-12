## PROJECT TITLE:)
    Polymorphic Time-Based Encryption
## Short Description:)
  This project demonstrates a nonce-based polymorphic encryption system with time limited decrytion using python.
## Features / Concepts Used :)
- Polymorphic encryption (different output every time)
- Nonce to prevent replay attacks
- Time-based access control (2 minutes)
- AES-GCM secure encryption
## How It Works
- User enters a message
- System generates a nonce
- Encryption key is derived using time + nonce
- Data is encrypted using AES-GCM
- After 2 minutes, decryption is denied
## How to Run
- pip install cryptography
- python polymorphic_time_encryption.py
## Technologies
- Python 3.12
- cryptography library
