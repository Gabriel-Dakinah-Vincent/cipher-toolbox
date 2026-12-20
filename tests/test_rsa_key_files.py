import os
import stat
import sys

import pytest

from cipher_tool import encrypt, decrypt
from cipher_tool.modern.asymmetric.rsa.model import RSACipher


@pytest.fixture
def key_file(tmp_path):
    path = str(tmp_path / "key.pem")
    RSACipher.generate_key_files(path)
    return path


def test_roundtrip_with_key_files(key_file):
    ciphertext = encrypt("rsa", "HELLO" * 100, public_key_file=f"{key_file}.pub")
    assert decrypt("rsa", ciphertext, private_key_file=key_file) == "HELLO" * 100


def test_key_files_do_not_touch_the_shared_key(key_file):
    before = RSACipher._shared_keys
    encrypt("rsa", "x", private_key_file=key_file)
    assert RSACipher._shared_keys is before


@pytest.mark.skipif(sys.platform == "win32", reason="POSIX permissions")
def test_private_key_is_owner_only(key_file):
    assert stat.S_IMODE(os.stat(key_file).st_mode) & 0o077 == 0


@pytest.mark.parametrize("existing", ["key.pem", "key.pem.pub"])
def test_existing_files_are_not_overwritten(tmp_path, existing):
    (tmp_path / existing).write_text("keep")
    with pytest.raises(ValueError, match="Refusing to overwrite"):
        RSACipher.generate_key_files(str(tmp_path / "key.pem"))
    assert [p.name for p in tmp_path.iterdir()] == [existing]
    assert (tmp_path / existing).read_text() == "keep"


def test_passphrase(tmp_path):
    path = str(tmp_path / "key.pem")
    RSACipher.generate_key_files(path, passphrase="correct horse")
    ciphertext = encrypt("rsa", "secret", public_key_file=f"{path}.pub")
    assert decrypt("rsa", ciphertext, private_key_file=path, passphrase="correct horse") == "secret"
    with pytest.raises(ValueError, match="protected by a passphrase"):
        decrypt("rsa", ciphertext, private_key_file=path)
    with pytest.raises(ValueError, match="wrong passphrase"):
        decrypt("rsa", ciphertext, private_key_file=path, passphrase="wrong")


def test_public_key_cannot_decrypt(key_file):
    ciphertext = encrypt("rsa", "x", public_key_file=f"{key_file}.pub")
    with pytest.raises(ValueError, match="private key is required"):
        decrypt("rsa", ciphertext, public_key_file=f"{key_file}.pub")
