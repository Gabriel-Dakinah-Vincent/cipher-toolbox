import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def test_server_json_matches_the_package():
    server = json.loads(read("server.json"))
    project = read("pyproject.toml")
    version = re.search(r'^version = "(.+)"$', project, re.M).group(1)
    package = server["packages"][0]

    assert server["version"] == package["version"] == version
    assert re.search(rf'^{package["identifier"]} = "cipher_tool\.mcp_server', project, re.M)
    assert f"<!-- mcp-name: {server['name']} -->" in read("README.md")
    assert len(server["description"]) <= 100
