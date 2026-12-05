import os
import hashlib
import base64

def generate_keystream(key, nonce, length):
    result = b""
    counter = 0

    while len(result) < length:
        block = hashlib.sha256(
            key + nonce + counter.to_bytes(8, "big")
        ).digest()

        result += block
        counter += 1

    return result[:length]


def encrypt(plaintext, secret_key):
    key = secret_key.encode()
    nonce = os.urandom(16)

    data = plaintext.encode("utf-8")
    keystream = generate_keystream(key, nonce, len(data))

    ciphertext = bytes(
        a ^ b for a, b in zip(data, keystream)
    )

    return base64.b64encode(
        nonce + ciphertext
    ).decode("utf-8")


def decrypt(encrypted_text, secret_key):
    key = secret_key.encode()

    raw = base64.b64decode(
        encrypted_text, validate=True
    )

    if len(raw) < 16:
        raise ValueError("Ciphertext tidak valid")

    nonce = raw[:16]
    ciphertext = raw[16:]

    keystream = generate_keystream(
        key, nonce, len(ciphertext)
    )

    plaintext = bytes(
        a ^ b for a, b in zip(ciphertext, keystream)
    )

    return plaintext.decode("utf-8")
