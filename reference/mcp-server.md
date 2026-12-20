---
description: Use Cipher Toolbox from AI assistants over the Model Context Protocol.
---

# MCP server

{% hint style="info" %}
Items marked **0.1.10** are on the `main` branch but not yet on PyPI. To use them now, install from source: `pip install "git+https://github.com/Gabriel-Dakinah-Vincent/cipher-toolbox.git"`
{% endhint %}

### Install

Needs Python 3.10 or newer.

{% code title="Install with MCP support" %}
```bash
pip install "cipher-toolbox[mcp]"
cipher-toolbox-mcp --help
```
{% endcode %}

From 0.1.10 you can also run it without installing: `uvx --with fastmcp cipher-toolbox`

### Configure a client

{% code title="claude_desktop_config.json" %}
```json
{
  "mcpServers": {
    "cipher-toolbox": {
      "command": "cipher-toolbox-mcp",
      "args": ["--transport", "stdio"]
    }
  }
}
```
{% endcode %}

### Tools

| Tool           | Purpose                              |
| -------------- | ------------------------------------ |
| `encrypt`      | Encrypt text with any cipher         |
| `decrypt`      | Decrypt text with any cipher         |
| `list_ciphers` | List ciphers and parameters          |
| `rsa_keygen`   | Make a new key pair for this session |
| `fetch_docs`   | Link to a documentation page         |

From 0.1.10, `rsa_keygen` returns the private key only with
`include_private_key=true`. Anything it returns becomes part of the conversation.

The server also provides reference resources under `docs://` and prompts for
common tasks.

### HTTP transport

{% code title="HTTP" %}
```bash
cipher-toolbox-mcp --transport http --host 127.0.0.1 --port 8000
```
{% endcode %}

{% hint style="warning" %}
The server has no authentication. Version 0.1.9 listens on all network
interfaces unless you pass `--host 127.0.0.1`. From 0.1.10 that is the default.
{% endhint %}
