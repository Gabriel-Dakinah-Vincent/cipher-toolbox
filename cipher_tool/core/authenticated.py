"""
Passphrase-based authenticated encryption, used by AES and ChaCha20.

Token layout before base64:
    magic "CTAE" | version 1 | algorithm id | salt (16) | nonce (12) | ciphertext and tag

The key is derived with scrypt from the whole passphrase. The header and salt
are authenticated along with the ciphertext.
"""
import base64
import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

_MAGIC = b"CTAE"
_VERSION = 1
_SALT_SIZE = 16
_NONCE_SIZE = 12
_TAG_SIZE = 16
_HEADER_SIZE = len(_MAGIC) + 2


def _derive_key(passphrase: str, salt: bytes) -> bytes:
    return Scrypt(salt=salt, length=32, n=2**17, r=8, p=1).derive(passphrase.encode())


def seal(aead_class, algorithm_id: int, passphrase: str, text: str) -> str:
    header = _MAGIC + bytes([_VERSION, algorithm_id])
    salt = os.urandom(_SALT_SIZE)
    nonce = os.urandom(_NONCE_SIZE)
    aead = aead_class(_derive_key(passphrase, salt))
    ciphertext = aead.encrypt(nonce, text.encode(), header + salt)
    return base64.b64encode(header + salt + nonce + ciphertext).decode()


def unseal(aead_class, algorithm_id: int, passphrase: str, token: str) -> str:
    try:
        data = base64.b64decode(token.encode(), validate=True)
    except ValueError:
        raise ValueError("Decryption failed: not valid base64")

    header = _MAGIC + bytes([_VERSION, algorithm_id])
    minimum = _HEADER_SIZE + _SALT_SIZE + _NONCE_SIZE + _TAG_SIZE
    if len(data) < minimum or data[:_HEADER_SIZE] != header:
        raise ValueError(
            "Decryption failed: not authenticated ciphertext for this cipher "
            "(was it encrypted without the authenticated option?)"
        )

    salt_end = _HEADER_SIZE + _SALT_SIZE
    salt = data[_HEADER_SIZE:salt_end]
    nonce = data[salt_end:salt_end + _NONCE_SIZE]
    aead = aead_class(_derive_key(passphrase, salt))
    try:
        plaintext = aead.decrypt(nonce, data[salt_end + _NONCE_SIZE:], header + salt)
    except InvalidTag:
        raise ValueError("Decryption failed: wrong key or the data was modified")
    return plaintext.decode()
