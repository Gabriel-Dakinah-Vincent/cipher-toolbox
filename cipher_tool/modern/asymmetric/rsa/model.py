from cipher_tool.core.base import BaseCipher
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
import base64
import os
from typing import Optional


class RSACipher(BaseCipher):
    """
    RSA cipher implementation.
    Without a key file, one key pair is generated per Python process and shared
    by all instances, so ciphertext cannot be decrypted after the process exits.
    Use generate_key_files() and pass a key file to keep a key.
    """

    _shared_keys = None  # Current pair, shared across encrypt/decrypt
    _keys_by_size = {}   # Private keys used in this process, by size

    def __init__(
        self,
        key_size: Optional[int] = None,
        private_key_file: Optional[str] = None,
        public_key_file: Optional[str] = None,
        passphrase: Optional[str] = None,
    ):
        if private_key_file is not None and public_key_file is not None:
            raise ValueError("Give either a private key file or a public key file, not both")

        self._from_file = private_key_file is not None or public_key_file is not None

        if private_key_file is not None:
            self.private_key = self._load_private_key(private_key_file, passphrase)
            self.public_key = self.private_key.public_key()
            return

        if public_key_file is not None:
            self.private_key = None
            self.public_key = self._load_public_key(public_key_file)
            return

        current = RSACipher._shared_keys
        if current is not None:
            RSACipher._keys_by_size[current['private'].key_size] = current['private']

        # Reuse the current pair unless a different size was asked for
        if current is None or (key_size is not None and current['private'].key_size != key_size):
            size = 2048 if key_size is None else key_size
            private_key = RSACipher._keys_by_size.get(size) or rsa.generate_private_key(
                public_exponent=65537,
                key_size=size
            )
            RSACipher._keys_by_size[size] = private_key
            RSACipher._shared_keys = {'private': private_key, 'public': private_key.public_key()}

        self.private_key = RSACipher._shared_keys['private']
        self.public_key = RSACipher._shared_keys['public']

    @classmethod
    def replace_shared_key(cls, private_key) -> None:
        """Make private_key the in-process key and discard all earlier ones."""
        cls._keys_by_size = {private_key.key_size: private_key}
        cls._shared_keys = {'private': private_key, 'public': private_key.public_key()}

    @staticmethod
    def generate_key_files(
        private_key_file: str,
        key_size: int = 2048,
        passphrase: Optional[str] = None,
    ) -> str:
        """
        Write a new key pair in PEM format and return the public key path.

        The private key goes to private_key_file, created with owner-only
        permissions (not enforced on Windows). The public key goes to the same
        path with ".pub" added. Existing files are never overwritten.
        """
        public_key_file = f"{private_key_file}.pub"
        for path in (private_key_file, public_key_file):
            if os.path.lexists(path):
                raise ValueError(f"Refusing to overwrite existing file: {path}")

        if passphrase is None:
            encryption = serialization.NoEncryption()
        elif passphrase:
            encryption = serialization.BestAvailableEncryption(passphrase.encode())
        else:
            raise ValueError("Passphrase must not be empty")

        key = rsa.generate_private_key(public_exponent=65537, key_size=key_size)
        private_pem = key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            encryption,
        )
        public_pem = key.public_key().public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        )

        fd = os.open(private_key_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as handle:
            handle.write(private_pem)
        with open(public_key_file, "xb") as handle:
            handle.write(public_pem)
        return public_key_file

    @staticmethod
    def is_passphrase_protected(private_key_file: str) -> bool:
        with open(private_key_file, "rb") as handle:
            return b"ENCRYPTED" in handle.read()

    @staticmethod
    def _load_private_key(path: str, passphrase: Optional[str]):
        password = None
        if RSACipher.is_passphrase_protected(path):
            if not passphrase:
                raise ValueError("The private key is protected by a passphrase")
            password = passphrase.encode()
        with open(path, "rb") as handle:
            data = handle.read()
        try:
            key = serialization.load_pem_private_key(data, password=password)
        except ValueError:
            raise ValueError(f"Could not load private key {path}: wrong passphrase or invalid file")
        if not isinstance(key, rsa.RSAPrivateKey):
            raise ValueError(f"Not an RSA private key: {path}")
        return key

    @staticmethod
    def _load_public_key(path: str):
        with open(path, "rb") as handle:
            data = handle.read()
        try:
            key = serialization.load_pem_public_key(data)
        except ValueError:
            raise ValueError(f"Could not load public key: {path}")
        if not isinstance(key, rsa.RSAPublicKey):
            raise ValueError(f"Not an RSA public key: {path}")
        return key

    def encrypt(self, text: str) -> str:
        text_bytes = text.encode()
        
        # For simplicity, limit text size to what RSA can handle
        max_chunk_size = (self.public_key.key_size // 8) - 2 * (hashes.SHA256().digest_size) - 2
        if len(text_bytes) > max_chunk_size:
            # Split into chunks
            chunks = [text_bytes[i:i + max_chunk_size] for i in range(0, len(text_bytes), max_chunk_size)]
        else:
            chunks = [text_bytes]
        
        encrypted_chunks = []
        for chunk in chunks:
            encrypted_chunk = self.public_key.encrypt(
                chunk,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            encrypted_chunks.append(encrypted_chunk)
        
        # Store chunk count in the first 4 bytes
        chunk_count = len(encrypted_chunks).to_bytes(4, 'big')
        return base64.b64encode(chunk_count + b''.join(encrypted_chunks)).decode()

    def decrypt(self, text: str) -> str:
        if self.private_key is None:
            raise ValueError("A private key is required to decrypt")

        try:
            # Decode from base64
            encrypted_data = base64.b64decode(text.encode())
            
            # Extract chunk count
            chunk_count = int.from_bytes(encrypted_data[:4], 'big')
            encrypted_data = encrypted_data[4:]
            
            # Pick the in-process key that matches the ciphertext's block size
            private_key = self.private_key
            if not self._from_file and chunk_count:
                size = len(encrypted_data) // chunk_count * 8
                private_key = RSACipher._keys_by_size.get(size, private_key)

            # Calculate chunk size
            chunk_size = private_key.key_size // 8
            chunks = [encrypted_data[i:i + chunk_size] for i in range(0, len(encrypted_data), chunk_size)]
            
            if len(chunks) != chunk_count:
                raise ValueError("Chunk count mismatch")
            
            decrypted_chunks = []
            for chunk in chunks:
                decrypted_chunk = private_key.decrypt(
                    chunk,
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=None
                    )
                )
                decrypted_chunks.append(decrypted_chunk)
            
            return b''.join(decrypted_chunks).decode()
        except Exception as e:
            raise ValueError(f"Decryption failed: {e}")