---
description: "Common errors, what causes them and how to fix them."
icon: life-ring
---

# Troubleshooting and FAQ

## The cipher-tool command is not found

```
cipher-tool: command not found
```

**Cause:** The package is not installed, or its virtual environment is not active.

**Fix:** Activate the environment, or run `python -m cipher_tool.cli list`. See [Installation](../getting-started/installation.md).

## Python cannot import the package

```
ModuleNotFoundError: No module named 'cipher_tool'
```

**Cause:** The package is installed into a different Python. Note that you install `cipher-toolbox` but import `cipher_tool`.

**Fix:** Install with `python -m pip install cipher-toolbox`, using the same `python` that runs your script.

## A parameter is rejected

```
Error: AESCipher.__init__() got an unexpected keyword argument 'shift'
Error: AtbashCipher() takes no arguments
```

**Cause:** You passed a parameter that this cipher does not take.

**Fix:** Check [Ciphers and parameters](../reference/ciphers-and-parameters.md).

## Affine rejects my value of a

```
Error: 'a' must be coprime to 26
```

**Cause:** `a` shares a factor with 26, so decryption would be impossible.

**Fix:** Use 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23 or 25.

## Autokey fails on a sentence

```
Error: string index out of range
```

**Cause:** Version 0.1.9 cannot handle spaces or punctuation with Autokey.

**Fix:** Remove them, or use 0.1.10 ([how to get it](../getting-started/installation.md#features-not-yet-on-pypi)).

## Decryption with AES or ChaCha20 fails

```
Error: Decryption failed: Invalid padding bytes.
Error: Decryption failed: 'utf-8' codec can't decode byte ...
```

**Cause:** Usually the key differs from the one used to encrypt, or the ciphertext was cut off when copied. In the default format a wrong key can occasionally produce nonsense instead of an error.

**Fix:** Use the same key and copy the whole value, without the `Encrypted: ` label. With 0.1.10, `--authenticated` always detects a wrong key or changed data.

## RSA cannot decrypt

```
Error: Decryption failed: Decryption failed
```

**Cause:** Every CLI run creates a new RSA key pair, so the key that encrypted the message no longer exists.

**Fix:** Use [key files](../ciphers/modern/asymmetric/rsa-cipher.md#key-files) (0.1.10), or encrypt and decrypt within one Python process.

## Columnar changes my text

**Cause:** By default spaces are removed and trailing `X`s are stripped, including real ones.

**Fix:** Use `--no-pad` on both commands (0.1.10).

## My text starts with a dash

```
cipher-tool encrypt: error: the following arguments are required: text
```

**Cause:** The command line reads it as an option.

**Fix:** Put `--` before the text: `cipher-tool encrypt caesar --shift 3 -- "-abc"`

## The shell changes my text

**Cause:** Inside double quotes, shells expand characters such as `$` and, in interactive Bash, `!`.

**Fix:** Use single quotes: `'pa$$word!'`

## The MCP server does not start

```
ImportError: The cipher-toolbox MCP server requires the 'mcp' optional extra.
```

**Cause:** The MCP extra is not installed, or Python is older than 3.10.

**Fix:** Run `pip install "cipher-toolbox[mcp]"` with Python 3.10 or newer.

## My AI client cannot find the server

**Cause:** The client does not see the environment where you installed it.

**Fix:** Put the full path to `cipher-toolbox-mcp` in the client's configuration. Find the path with:

{% tabs %}
{% tab title="macOS and Linux" %}
```bash
which cipher-toolbox-mcp
```
{% endtab %}

{% tab title="Windows" %}
```powershell
where cipher-toolbox-mcp
```
{% endtab %}
{% endtabs %}

Then restart the client.

## Frequently asked questions

<details>

<summary>Can I protect real data with this?</summary>

No. It is for education and experimentation. See [Security](../security.md).

</details>

<details>

<summary>Why is the AES output different every time?</summary>

A new random IV or nonce is used for each encryption, so the same message never looks the same twice.

</details>

<details>

<summary>Why are spaces and punctuation left unchanged?</summary>

Classical substitution and polyalphabetic ciphers change only letters. This keeps examples readable, but it also helps an attacker.

</details>

<details>

<summary>How do I report a bug or a vulnerability?</summary>

Report bugs as GitHub issues. For vulnerabilities, follow the [security policy](../project/security.md) and do not open a public issue.

</details>
