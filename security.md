---
description: "Which ciphers protect data, and which are for learning only."
icon: shield-halved
---

# Security

{% hint style="danger" %}
Cipher Toolbox is for education and experimentation. Do not use it to protect sensitive or regulated data.
{% endhint %}

## How strong is each cipher?

| Cipher | Verdict | Why |
| --- | --- | --- |
| Caesar | ❌ Broken | 25 possible shifts |
| Atbash | ❌ Broken | No key |
| Affine | ❌ Broken | 312 keys |
| Vigenère, Beaufort | ❌ Broken | Repeating key |
| Autokey | ❌ Broken | Key stream is readable language |
| Rail Fence, Columnar | ❌ Broken | Letters are only reordered |
| XOR | ❌ Broken | Repeating key |
| AES, ChaCha20 (default) | ⚠️ Limited | No tamper detection or key derivation |
| AES, ChaCha20 (authenticated, 0.1.10) | ✅ Sound construction | Needs a strong passphrase |
| RSA, 2048 bits or more | ✅ Sound primitive | No key management beyond local files |

"Sound" describes the algorithm and how it is used. This library has not had an independent security audit.

## Use it safely

* Always pass your own key. The built-in defaults are public.
* Avoid typing real secrets on the command line, where they can stay in shell history.
* Never commit private keys.

## Report a vulnerability

See the [security policy](project/security.md). Please do not open a public issue.
