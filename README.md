---
description: "Educational cipher toolkit with a CLI, a Python API and an MCP server."
icon: house
---

# Cipher Toolbox

Learn how encryption works with **12 ciphers**, from Caesar to RSA, through one simple interface.

[![PyPI](https://img.shields.io/pypi/v/cipher-toolbox)](https://pypi.org/project/cipher-toolbox/) [![Python versions](https://img.shields.io/pypi/pyversions/cipher-toolbox)](https://pypi.org/project/cipher-toolbox/) [![Downloads](https://img.shields.io/pypi/dm/cipher-toolbox)](https://pypi.org/project/cipher-toolbox/) [![License](https://img.shields.io/pypi/l/cipher-toolbox)](https://opensource.org/licenses/MIT) [![Open issues](https://img.shields.io/github/issues/Gabriel-Dakinah-Vincent/cipher-toolbox)](https://github.com/Gabriel-Dakinah-Vincent/cipher-toolbox/issues) [![Last commit](https://img.shields.io/github/last-commit/Gabriel-Dakinah-Vincent/cipher-toolbox)](https://github.com/Gabriel-Dakinah-Vincent/cipher-toolbox/commits/main)

{% hint style="warning" %}
For education and experimentation only. Do not use it for sensitive or regulated data. See [Security](security.md).
{% endhint %}

## Start here

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Install</strong></td><td>pip, source or MCP</td><td><a href="getting-started/installation.md">installation.md</a></td></tr><tr><td><strong>Quick start</strong></td><td>Your first message in a minute</td><td><a href="getting-started/quick-start.md">quick-start.md</a></td></tr><tr><td><strong>MCP server</strong></td><td>Use it from AI assistants</td><td><a href="reference/mcp-server.md">mcp-server.md</a></td></tr></tbody></table>

## Try it

{% tabs %}
{% tab title="CLI" %}
```bash
pip install cipher-toolbox

cipher-tool encrypt caesar "HELLO WORLD" --shift 3
# Encrypted: KHOOR ZRUOG
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt

print(encrypt("caesar", "HELLO WORLD", shift=3))  # KHOOR ZRUOG
```
{% endtab %}
{% endtabs %}

## Learn

* [Break a Caesar cipher](guides/break-a-caesar-cipher.md) in a few lines of Python
* [Crack a Vigenère cipher](guides/crack-vigenere.md) with frequency analysis
* Stuck? See [Troubleshooting and FAQ](help/troubleshooting.md)

## Ciphers

| Family | Ciphers |
| --- | --- |
| [Substitution](ciphers/classical/substitution/README.md) | Caesar, Atbash, Affine |
| [Polyalphabetic](ciphers/classical/polyalphabetic/README.md) | Vigenère, Beaufort, Autokey |
| [Transposition](ciphers/classical/transposition/README.md) | Rail Fence, Columnar |
| [Symmetric](ciphers/modern/symmetric/README.md) | XOR, AES, ChaCha20 |
| [Asymmetric](ciphers/modern/asymmetric/README.md) | RSA |

## Explore the docs

<table data-view="cards"><thead><tr><th>Title</th><th data-card-target data-type="content-ref">Target</th><th data-type="rating" data-max="5"></th><th data-hidden data-card-cover data-type="image">Cover image</th></tr></thead><tbody><tr><td>CLI reference</td><td><a href="reference/cli-reference.md">cli-reference.md</a></td><td>null</td><td><a href="https://images.unsplash.com/photo-1762242298589-582f5f6c3fb1?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHwxfHxDT01NQU5EJTIwTElORXxlbnwwfHx8fDE3NzE1ODU2ODh8MA&#x26;ixlib=rb-4.1.0&#x26;q=85">https://images.unsplash.com/photo-1762242298589-582f5f6c3fb1?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHwxfHxDT01NQU5EJTIwTElORXxlbnwwfHx8fDE3NzE1ODU2ODh8MA&#x26;ixlib=rb-4.1.0&#x26;q=85</a></td></tr><tr><td>Python API</td><td><a href="reference/python-api.md">python-api.md</a></td><td>null</td><td><a href="https://images.unsplash.com/photo-1658204191944-374e8115a2de?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHw1fHxhcGl8ZW58MHx8fHwxNzcxNTg1Njk3fDA&#x26;ixlib=rb-4.1.0&#x26;q=85">https://images.unsplash.com/photo-1658204191944-374e8115a2de?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHw1fHxhcGl8ZW58MHx8fHwxNzcxNTg1Njk3fDA&#x26;ixlib=rb-4.1.0&#x26;q=85</a></td></tr><tr><td>Ciphers and parameters</td><td><a href="reference/ciphers-and-parameters.md">ciphers-and-parameters.md</a></td><td>null</td><td><a href="https://images.unsplash.com/photo-1677602686233-23ac18fad0de?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHw2fHxDaXBoZXJ8ZW58MHx8fHwxNzcxNTg1NzM1fDA&#x26;ixlib=rb-4.1.0&#x26;q=85">https://images.unsplash.com/photo-1677602686233-23ac18fad0de?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHw2fHxDaXBoZXJ8ZW58MHx8fHwxNzcxNTg1NzM1fDA&#x26;ixlib=rb-4.1.0&#x26;q=85</a></td></tr><tr><td>Contributing</td><td><a href="project/contributing.md">contributing.md</a></td><td>null</td><td><a href="https://images.unsplash.com/photo-1730531678444-6a754099570f?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHw5fHxDb250cmlidXRlfGVufDB8fHx8MTc3MTU4NTc3MXww&#x26;ixlib=rb-4.1.0&#x26;q=85">https://images.unsplash.com/photo-1730531678444-6a754099570f?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHw5fHxDb250cmlidXRlfGVufDB8fHx8MTc3MTU4NTc3MXww&#x26;ixlib=rb-4.1.0&#x26;q=85</a></td></tr><tr><td>Security policy</td><td><a href="project/security.md">security.md</a></td><td>null</td><td><a href="https://images.unsplash.com/photo-1523961131990-5ea7c61b2107?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHw3fHxTZWN1cml0eXxlbnwwfHx8fDE3NzE1ODU3OTJ8MA&#x26;ixlib=rb-4.1.0&#x26;q=85">https://images.unsplash.com/photo-1523961131990-5ea7c61b2107?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHw3fHxTZWN1cml0eXxlbnwwfHx8fDE3NzE1ODU3OTJ8MA&#x26;ixlib=rb-4.1.0&#x26;q=85</a></td></tr><tr><td>Changelog</td><td><a href="project/changelog.md">changelog.md</a></td><td>null</td><td><a href="https://images.unsplash.com/photo-1499244571948-7ccddb3583f1?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHwxfHxjaGFuZ2V8ZW58MHx8fHwxNzcxNTg1ODI4fDA&#x26;ixlib=rb-4.1.0&#x26;q=85">https://images.unsplash.com/photo-1499244571948-7ccddb3583f1?crop=entropy&#x26;cs=srgb&#x26;fm=jpg&#x26;ixid=M3wxOTcwMjR8MHwxfHNlYXJjaHwxfHxjaGFuZ2V8ZW58MHx8fHwxNzcxNTg1ODI4fDA&#x26;ixlib=rb-4.1.0&#x26;q=85</a></td></tr></tbody></table>

## License

MIT licensed. See [LICENSE](https://github.com/Gabriel-Dakinah-Vincent/cipher-toolbox/blob/main/LICENSE).
