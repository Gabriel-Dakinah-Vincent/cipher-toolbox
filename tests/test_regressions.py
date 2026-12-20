import pytest

from cipher_tool import encrypt, decrypt


@pytest.mark.parametrize("text", ["HELLO WORLD", "Hi there, friend!", "A B C D E", ""])
def test_autokey_roundtrip_with_non_letters(text):
    assert decrypt("autokey", encrypt("autokey", text, key="KEY"), key="KEY") == text


def test_autokey_skips_non_letters_in_key_stream():
    spaced = encrypt("autokey", "HELLO WORLD", key="KEY")
    assert spaced.replace(" ", "") == encrypt("autokey", "HELLOWORLD", key="KEY")


@pytest.mark.parametrize("cipher, params", [
    ("caesar", {}), ("atbash", {}), ("affine", {}),
    ("vigenere", {}), ("beaufort", {}), ("autokey", {}),
])
def test_non_ascii_passes_through(cipher, params):
    text = "Caf\u00e9 \u00fcber \u03b1\u03b2"
    ciphertext = encrypt(cipher, text, **params)
    assert "\u00e9" in ciphertext and "\u03b1\u03b2" in ciphertext
    assert decrypt(cipher, ciphertext, **params) == text


@pytest.mark.parametrize("cipher", ["vigenere", "beaufort", "autokey", "columnar", "xor"])
def test_empty_key_is_rejected(cipher):
    with pytest.raises(ValueError, match="Key must not be empty"):
        encrypt(cipher, "HELLO", key="")
