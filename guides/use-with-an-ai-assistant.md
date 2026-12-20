---
description: "Connect the MCP server and practise cryptography in a chat."
icon: robot
---

# Use it with an AI assistant

This guide takes you from nothing to working with the ciphers in a chat. You need Python 3.10 or newer and an assistant that supports the Model Context Protocol.

{% stepper %}
{% step %}
### Install and connect

Follow the setup steps on the [MCP server](../reference/mcp-server.md) page, then restart your client.
{% endstep %}

{% step %}
### Check the connection

Ask:

> Which ciphers can you use?

The assistant should call the `list_ciphers` tool.
{% endstep %}

{% step %}
### Encrypt something

> Encrypt MEET AT NOON with a Vigenère cipher, key SECRET.

This calls `encrypt`. Then ask it to decrypt the result and check you get your message back.
{% endstep %}

{% step %}
### Learn from it

> Here is a Caesar message: KHOOR ZRUOG. Try every shift and tell me which one is English. Explain why this works.
{% endstep %}
{% endstepper %}

## Ready-made prompts

If your client shows MCP prompts, these save typing:

| Prompt | What it does |
| --- | --- |
| `explain-cipher` | History, algorithm and weaknesses of one cipher |
| `compare-ciphers` | Two ciphers side by side |
| `brute-force-caesar` | Tries all 25 shifts |
| `cipher-security-audit` | Structured report on one cipher |
| `cipher-quiz` | A five-question quiz |

{% hint style="warning" %}
Messages and keys you type become part of the conversation. Practise with made-up text, never with real passwords or private data.
{% endhint %}

Check the assistant's explanations against the [cipher pages](../reference/ciphers-and-parameters.md). Tool results come from the library, but the explanations are written by the model and can be wrong.
