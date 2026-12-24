"""Checks the docs/gitbook branch of cipher-toolbox.

  check_docs.py <docs>

Checks page headers, SUMMARY.md, links, GitBook blocks, JSON blocks, and
table cells. HTB-LAB's check_docs.py was adapted from an earlier version of
this script; this version adds the content-ref/tabs/stepper tag-balance
checks that were since added over there, so both stay in sync.
"""
import json
import pathlib
import re
import sys

TAGS = ("hint", "tabs", "tab", "code", "stepper", "step", "content-ref")
BLOCK = re.compile(r'(?:{% code title="([^"]*)"[^%]*%}\n)?```(\w+)\n(.*?)```', re.S)


def anchors(text):
    return {re.sub(r"[^\w\- ]", "", heading).strip().lower().replace(" ", "-")
            for heading in re.findall(r"^#+ (.+)$", text, re.M)}


def structure(docs):
    import yaml

    bad = []
    pages = sorted(p for p in docs.rglob("*.md")
                    if not any(part.startswith(".") for part in p.relative_to(docs).parts))
    listed = set(re.findall(r"\]\(([^)]+\.md)\)", (docs / "SUMMARY.md").read_text()))
    files = {p.relative_to(docs).as_posix() for p in pages} - {"SUMMARY.md"}
    bad += [f"not in SUMMARY.md: {name}" for name in sorted(files - listed)]
    bad += [f"in SUMMARY.md but missing: {name}" for name in sorted(listed - files)]

    for page in pages:
        name = page.relative_to(docs).as_posix()
        text = page.read_text()
        header = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        if name != "SUMMARY.md" and not (header and re.search(r'^description: ".+"$', header[1], re.M)
                                         and re.search(r"^icon: \S+$", header[1], re.M)):
            bad.append(f"{name}: needs a header with a quoted description and an icon")
        if header:
            try:
                if not isinstance(yaml.safe_load(header[1]), dict):
                    bad.append(f"{name}: page header is not a mapping")
            except yaml.YAMLError:
                bad.append(f"{name}: page header is not valid YAML (quote text containing ':')")
        for tag in TAGS:
            opened = len(re.findall(r"{%% %s[ %%]" % tag, text))
            if opened != len(re.findall(r"{%% end%s %%}" % tag, text)):
                bad.append(f"{name}: unbalanced {tag} block")
        if len(re.findall(r"^```", text, re.M)) % 2:
            bad.append(f"{name}: unbalanced code fence")
        # A "|" inside a table cell, even inside code, splits the cell
        in_code, columns = False, None
        for number, line in enumerate(text.splitlines(), 1):
            if line.startswith("```"):
                in_code, columns = not in_code, None
            elif in_code:
                continue
            elif line.startswith("|"):
                count = len(re.findall(r"(?<!\\)\|", line))
                if columns is None:
                    columns = count
                elif count != columns:
                    bad.append(f"{name}:{number}: table row has {count - 1} cells, "
                               f"the header has {columns - 1} (a '|' inside a cell?)")
            else:
                columns = None
        for _, language, body in BLOCK.findall(text):
            if language == "json":
                try:
                    json.loads(body)
                except ValueError:
                    bad.append(f"{name}: invalid JSON block")
        for match in re.finditer(r'\]\(([^)\s]+)\)|href="([^"]+)"|url="([^"]+)"', text):
            url = next(group for group in match.groups() if group)
            if "://" in url or url.startswith("mailto:"):
                continue
            target, _, anchor = url.partition("#")
            destination = page.parent / target if target else page
            if not destination.is_file():
                bad.append(f"{name}: broken link {url}")
            elif anchor and anchor not in anchors(destination.read_text()):
                bad.append(f"{name}: missing heading for {url}")

    print(f"{len(files)} pages, {len(bad)} problems")
    return bad


if __name__ == "__main__":
    problems = structure(pathlib.Path(sys.argv[1]).resolve())
    for problem in problems:
        print("  " + problem)
    sys.exit(1 if problems else 0)
