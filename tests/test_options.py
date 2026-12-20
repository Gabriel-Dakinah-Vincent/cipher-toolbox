import base64
import json
import sys

import pytest

from cipher_tool import cli, encrypt, decrypt
from cipher_tool.core.registry import CIPHER_REGISTRY, describe_ciphers


@pytest.mark.parametrize("cipher", ["aes", "chacha20"])
def test_authenticated_roundtrip(cipher):
    key = "k" * 32 + "one"
    token = encrypt(cipher, "secret \u00e9", key=key, authenticated=True)
    assert decrypt(cipher, token, key=key, authenticated=True) == "secret \u00e9"


@pytest.mark.parametrize("cipher", ["aes", "chacha20"])
def test_authenticated_rejects_wrong_key_and_tampering(cipher):
    key = "k" * 32 + "one"
    token = encrypt(cipher, "secret", key=key, authenticated=True)
    with pytest.raises(ValueError, match="wrong key or the data was modified"):
        decrypt(cipher, token, key="k" * 32 + "two", authenticated=True)

    data = bytearray(base64.b64decode(token))
    data[-1] ^= 1
    with pytest.raises(ValueError, match="wrong key or the data was modified"):
        decrypt(cipher, base64.b64encode(data).decode(), key=key, authenticated=True)


def test_authenticated_needs_a_key_and_the_right_format():
    with pytest.raises(ValueError, match="requires a key"):
        encrypt("aes", "x", authenticated=True)
    with pytest.raises(ValueError, match="not authenticated ciphertext"):
        decrypt("aes", encrypt("aes", "x", key="k"), key="k", authenticated=True)
    token = encrypt("aes", "x", key="k", authenticated=True)
    with pytest.raises(ValueError, match="not authenticated ciphertext"):
        decrypt("chacha20", token, key="k", authenticated=True)


@pytest.mark.parametrize("text", ["TAX", "HELLO WORLD", "XXXX", "a", ""])
@pytest.mark.parametrize("key", ["K", "KEY", "ZEBRA"])
def test_columnar_without_padding_is_exact(text, key):
    ciphertext = encrypt("columnar", text, key=key, pad=False)
    assert len(ciphertext) == len(text)
    assert decrypt("columnar", ciphertext, key=key, pad=False) == text


def test_rsa_honours_a_later_key_size():
    small = encrypt("rsa", "a", key_size=2048)
    large = encrypt("rsa", "b", key_size=3072)
    assert len(base64.b64decode(large)) == 4 + 3072 // 8
    assert decrypt("rsa", small) == "a"
    assert decrypt("rsa", large) == "b"


@pytest.mark.parametrize("new_size", [2048, 3072])
def test_rsa_keygen_discards_earlier_keys(new_size):
    pytest.importorskip("fastmcp")
    from cipher_tool.mcp_server.server import rsa_keygen

    old = encrypt("rsa", "old", key_size=2048)
    encrypt("rsa", "old", key_size=3072)
    rsa_keygen(new_size)
    with pytest.raises(ValueError, match="Decryption failed"):
        decrypt("rsa", old)
    assert decrypt("rsa", encrypt("rsa", "new")) == "new"


def test_mcp_limits_rsa_key_size():
    pytest.importorskip("fastmcp")
    from cipher_tool.mcp_server.server import rsa_keygen, encrypt_text, decrypt_text

    for call in (lambda: rsa_keygen(8192),
                 lambda: encrypt_text("rsa", "x", key_size=8192),
                 lambda: decrypt_text("rsa", "x", key_size=8192)):
        with pytest.raises(ValueError, match="4096 or less"):
            call()


def test_mcp_help_describes_the_options():
    pytest.importorskip("fastmcp")
    from cipher_tool.mcp_server import server

    for text in (server.mcp.instructions, server.list_ciphers(), server.resource_parameters()):
        assert "authenticated" in text and "pad" in text


def test_descriptions_cover_every_cipher():
    described = describe_ciphers()
    assert [cipher["name"] for cipher in described] == list(CIPHER_REGISTRY)
    assert all(cipher["family"] and cipher["description"] for cipher in described)
    json.dumps(described)


def run_cli(monkeypatch, capsys, *args):
    monkeypatch.setattr(sys, "argv", ["cipher-tool", *args])
    cli.main()
    return capsys.readouterr().out


def test_cli_json(monkeypatch, capsys):
    out = run_cli(monkeypatch, capsys, "encrypt", "caesar", "HELLO", "--shift", "3", "--json")
    assert json.loads(out) == {"cipher": "caesar", "result": "KHOOR"}
    listed = json.loads(run_cli(monkeypatch, capsys, "list", "--json"))
    assert len(listed) == len(CIPHER_REGISTRY)


def test_cli_rejects_an_empty_key(monkeypatch, capsys):
    with pytest.raises(SystemExit):
        run_cli(monkeypatch, capsys, "encrypt", "vigenere", "HELLO", "--key", "")
    assert "Key must not be empty" in capsys.readouterr().err


def test_mcp_keygen_hides_the_private_key_by_default():
    pytest.importorskip("fastmcp")
    from cipher_tool.mcp_server.server import rsa_keygen

    result = rsa_keygen()
    assert "PUBLIC KEY" in result and "PRIVATE KEY" not in result
