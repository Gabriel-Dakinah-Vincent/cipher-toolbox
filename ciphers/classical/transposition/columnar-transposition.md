---
description: "Write the text in rows, then read the columns in keyword order."
icon: table-columns
---

# Columnar transposition


## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | str | `"KEY"` | Its alphabetical order sets the column order |
| `pad` | bool | `True` | New in 0.1.10. `False` keeps spaces and adds no padding |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt columnar "HELLO WORLD" --key "KEY"
# Encrypted: EORXHLODLWLX

cipher-tool decrypt columnar "EORXHLODLWLX" --key "KEY"
# Decrypted: HELLOWORLD
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("columnar", "HELLO WORLD", key="KEY")
print(ciphertext)  # EORXHLODLWLX

print(decrypt("columnar", ciphertext, key="KEY"))  # HELLOWORLD
```
{% endtab %}
{% endtabs %}

## Exact mode

{% hint style="info" %}
**New in 0.1.10**, which is not yet on PyPI. See [how to get it](../../../getting-started/installation.md#features-not-yet-on-pypi).
{% endhint %}

{% code title="Keep the text exactly (0.1.10)" %}
```bash
cipher-tool encrypt columnar "HELLO WORLD" --key "KEY" --no-pad
# Encrypted: EOODHLWLL R

cipher-tool decrypt columnar "EOODHLWLL R" --key "KEY" --no-pad
# Decrypted: HELLO WORLD
```
{% endcode %}

## How it works

The text is laid out in rows as wide as the keyword. Columns are read in the alphabetical order of the keyword's letters.

By default, spaces are removed and the last row is padded with `X`. Decryption strips trailing `X`s, **including real ones**.

## Security

{% hint style="danger" %}
**Not secure.** Trying column orders and looking for readable fragments breaks short keys.
{% endhint %}
