---
description: "Use Cipher Toolbox from AI assistants over the Model Context Protocol."
icon: plug
---

# MCP server

The server gives an AI assistant the same ciphers as the CLI. It needs Python 3.10 or newer.

## Set up

{% stepper %}
{% step %}
### Install

```bash
pip install "cipher-toolbox[mcp]"
cipher-toolbox-mcp --help
```
{% endstep %}

{% step %}
### Add it to your client

For Claude Desktop, edit `claude_desktop_config.json`. Create the file if it does not exist.

* **macOS:** `~/Library/Application Support/Claude/`
* **Windows:** `%APPDATA%\Claude\`
* **Linux:** `~/.config/Claude/`

#### Option A: use the `cipher-toolbox-mcp` executable (recommended)

The installer puts a `cipher-toolbox-mcp` program next to Python. Find its full path:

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

Then use that path as the `command`:

{% code title="claude_desktop_config.json" %}
```json
{
  "mcpServers": {
    "cipher-toolbox": {
      "command": "C:\\Users\\YOUR_USERNAME\\AppData\\Local\\Programs\\Python\\Python313\\Scripts\\cipher-toolbox-mcp.exe",
      "args": ["--transport", "stdio"]
    }
  }
}
```
{% endcode %}

Replace the `command` value with the output of `where` or `which`. On macOS and Linux it looks like `/path/to/cipher-toolbox-mcp`.

If your client can already find the program on its `PATH`, the name alone is enough:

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

#### Option B: use Python directly

If Option A does not work, point the client at your Python interpreter instead:

{% code title="claude_desktop_config.json" %}
```json
{
  "mcpServers": {
    "cipher-toolbox": {
      "command": "C:\\Users\\YOUR_USERNAME\\AppData\\Local\\Programs\\Python\\Python313\\python.exe",
      "args": ["-m", "cipher_tool.mcp_server.server", "--transport", "stdio"]
    }
  }
}
```
{% endcode %}

{% hint style="warning" %}
Install `cipher-toolbox[mcp]` in the same Python environment that this `command` points to.
{% endhint %}

#### If you already have other servers

Add `"cipher-toolbox"` inside your existing `mcpServers` object. Do not overwrite the others:

```json
{
  "mcpServers": {
    "some-other-server": { "...": "..." },
    "cipher-toolbox": {
      "command": "/path/to/cipher-toolbox-mcp",
      "args": ["--transport", "stdio"]
    }
  }
}
```
{% endstep %}

{% step %}
### Restart and try it

Quit the client completely and open it again, because it reads the configuration only at start-up. Closing the window is not enough. On macOS use **Claude → Quit Claude**.

Then ask: *"Encrypt HELLO with a Caesar shift of 3."* If you get `KHOOR`, it works. Your client also lists the Cipher Toolbox tools in its tools menu.
{% endstep %}
{% endstepper %}

{% hint style="info" %}
If the client cannot find the command, use its full path, as in Option A.
{% endhint %}

From 0.1.10 you can also run the server without installing it: `uvx --with fastmcp cipher-toolbox`

## Tools

| Tool | Arguments | Purpose |
| --- | --- | --- |
| `encrypt` | `cipher`, `text`, cipher parameters | Encrypt text |
| `decrypt` | `cipher`, `ciphertext`, cipher parameters | Decrypt text |
| `list_ciphers` | none | List ciphers and parameters |
| `rsa_keygen` | `key_size`, `include_private_key` (0.1.10) | Make a new key pair for the session |
| `fetch_docs` | `topic` | Link to a page of this documentation |

From 0.1.10 the server limits RSA `key_size` to 4096 bits.

{% hint style="warning" %}
Anything a tool receives or returns, including keys, becomes part of the conversation. Do not send real secrets. From 0.1.10, `rsa_keygen` returns the private key only when asked.
{% endhint %}

## Resources

| URI | Content |
| --- | --- |
| `docs://overview` | Overview and quick example |
| `docs://installation` | Installation and client setup |
| `docs://classical-ciphers` | The 8 classical ciphers |
| `docs://modern-ciphers` | XOR, AES, ChaCha20 and RSA |
| `docs://security` | Weaknesses of each cipher |
| `docs://parameters` | Parameters and output formats |
| `docs://cipher/{name}` | Documentation for one cipher |

## Prompts

| Prompt | Arguments |
| --- | --- |
| `encrypt-message` | `plaintext`, `cipher`, `key_or_params` |
| `decrypt-message` | `ciphertext`, `cipher`, `key_or_params` |
| `explain-cipher` | `cipher` |
| `compare-ciphers` | `cipher_a`, `cipher_b`, `sample_text` |
| `brute-force-caesar` | `ciphertext` |
| `cipher-security-audit` | `cipher` |
| `encrypt-and-store-workflow` | `plaintext`, `cipher`, `key` |
| `cipher-quiz` | `difficulty`, `topic` |

## HTTP transport

```bash
cipher-toolbox-mcp --transport http --host 127.0.0.1 --port 8000
```

{% hint style="danger" %}
The server has **no authentication**. Version 0.1.9 listens on all network interfaces unless you pass `--host 127.0.0.1`. From 0.1.10 that is the default.
{% endhint %}
