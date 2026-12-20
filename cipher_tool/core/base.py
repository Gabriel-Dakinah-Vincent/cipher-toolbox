from abc import ABC, abstractmethod


class BaseCipher(ABC):
    """
    Abstract base class for all ciphers.
    """

    @abstractmethod
    def encrypt(self, text: str) -> str:
        pass

    @abstractmethod
    def decrypt(self, text: str) -> str:
        pass

    @staticmethod
    def _is_letter(char: str) -> bool:
        """True for A-Z and a-z only; other characters pass through unchanged."""
        return char.isascii() and char.isalpha()

    @staticmethod
    def _require_key(key: str) -> None:
        if not key:
            raise ValueError("Key must not be empty")

    @staticmethod
    def _shift_char(char: str, shift: int) -> str:
        if not BaseCipher._is_letter(char):
            return char

        base = ord('A') if char.isupper() else ord('a')
        return chr((ord(char) - base + shift) % 26 + base)