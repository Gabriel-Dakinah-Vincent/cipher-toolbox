---
description: "Install Cipher Toolbox with pip, from source, or with MCP support."
icon: download
---

# Installation

**Requirements:** Python 3.9 or newer. The MCP server needs Python 3.10 or newer.

{% tabs %}
{% tab title="Library and CLI" %}
```bash
pip install cipher-toolbox
```
{% endtab %}

{% tab title="With MCP server" %}
```bash
pip install "cipher-toolbox[mcp]"
```
{% endtab %}

{% tab title="For contributors" %}
```bash
git clone https://github.com/Gabriel-Dakinah-Vincent/cipher-toolbox.git
cd cipher-toolbox
pip install -e ".[all]"
```
{% endtab %}
{% endtabs %}

## Use a virtual environment

{% tabs %}
{% tab title="macOS and Linux" %}
```bash
python -m venv .venv
source .venv/bin/activate
pip install cipher-toolbox
```
{% endtab %}

{% tab title="Windows" %}
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install cipher-toolbox
```
{% endtab %}
{% endtabs %}

## Check the installation

```bash
cipher-tool list
```

## Features not yet on PyPI

The latest release on PyPI is **0.1.9**. Items marked **0.1.10** are on the `main` branch. To use them now, install from GitHub:

```bash
pip install "git+https://github.com/Gabriel-Dakinah-Vincent/cipher-toolbox.git"
```

## Manage the package

<details>

<summary>Upgrade, pin, inspect and remove</summary>

```bash
pip install --upgrade cipher-toolbox
pip install "cipher-toolbox==0.1.9"
pip show cipher-toolbox
pip index versions cipher-toolbox
pip download -d ./packages cipher-toolbox
pip uninstall cipher-toolbox
```

If `pip` points at the wrong Python, use `python -m pip`.

</details>
