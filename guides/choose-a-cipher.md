---
description: "Pick the right cipher for a lesson, a puzzle or a demo."
icon: compass
---

# Choose a cipher

{% hint style="warning" %}
None of these choices makes this library suitable for protecting real or regulated data.
{% endhint %}

| You want to | Use | Why |
| --- | --- | --- |
| Introduce encryption to beginners | [Caesar](../ciphers/classical/substitution/caesar-cipher.md) | One number, easy to do by hand |
| Show a fixed substitution | [Atbash](../ciphers/classical/substitution/atbash-cipher.md) | No key at all |
| Teach modular arithmetic | [Affine](../ciphers/classical/substitution/affine-cipher.md) | Needs modular inverses |
| Set a puzzle that takes some work | [Vigenère](../ciphers/classical/polyalphabetic/vigenere-cipher.md) | Needs frequency analysis |
| Show that order matters as well as letters | [Rail Fence](../ciphers/classical/transposition/rail-fence-cipher.md) or [Columnar](../ciphers/classical/transposition/columnar-transposition.md) | Letters are moved, not replaced |
| Explain the XOR operation | [XOR](../ciphers/modern/symmetric/xor-cipher.md) | The building block of stream ciphers |
| Demonstrate modern symmetric encryption | [AES](../ciphers/modern/symmetric/aes-cipher.md) or [ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) | Real algorithms with a shared key |
| Demonstrate public and private keys | [RSA](../ciphers/modern/asymmetric/rsa-cipher.md) | Different keys to encrypt and decrypt |

## A suggested learning path

1. Encrypt with Caesar, then [break it](break-a-caesar-cipher.md).
2. Move to Vigenère, then [break that too](crack-vigenere.md).
3. Compare with AES and see why counting letters no longer helps.
4. Finish with RSA to solve the problem of sharing keys.

For a strength comparison of every cipher, see [Security](../security.md).
