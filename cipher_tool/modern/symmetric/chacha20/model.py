from cipher_tool.core.base import BaseCipher
from cipher_tool.core.authenticated import seal, unseal
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
import base64
from typing import Optional


class ChaCha20Cipher(BaseCipher):
    """
    ChaCha20 cipher implementation.
    """

    def __init__(self, key: Optional[str] = None, authenticated: bool = False):
        """
        authenticated=True selects ChaCha20Poly1305 with a scrypt-derived key, which
        detects tampering and uses the whole key. It requires a key. The
        default format is unauthenticated and, without a key, not secret.
        """
        if authenticated and not key:
            raise ValueError("Authenticated mode requires a key")
        self.authenticated = authenticated
        self._passphrase = key
        if key is None:
            key = "01234567890123456789012345678901"
        # Ensure key is 32 bytes (default format)
        self.key = key.encode()[:32].ljust(32, b'0')

    def encrypt(self, text: str) -> str:
        if self.authenticated:
            return seal(ChaCha20Poly1305, 2, self._passphrase, text)

        # Generate random nonce
        nonce = os.urandom(16)
        
        # Create cipher
        cipher = Cipher(algorithms.ChaCha20(self.key, nonce), mode=None)
        encryptor = cipher.encryptor()
        
        # Encrypt
        ciphertext = encryptor.update(text.encode()) + encryptor.finalize()
        
        # Return nonce + ciphertext as base64
        return base64.b64encode(nonce + ciphertext).decode()

    def decrypt(self, text: str) -> str:
        if self.authenticated:
            return unseal(ChaCha20Poly1305, 2, self._passphrase, text)

        try:
            # Decode from base64
            data = base64.b64decode(text.encode())
            
            # Extract nonce and ciphertext
            nonce = data[:16]
            ciphertext = data[16:]
            
            # Create cipher
            cipher = Cipher(algorithms.ChaCha20(self.key, nonce), mode=None)
            decryptor = cipher.decryptor()
            
            # Decrypt
            plaintext = decryptor.update(ciphertext) + decryptor.finalize()
            
            return plaintext.decode()
        except Exception as e:
            raise ValueError(f"Decryption failed: {e}")