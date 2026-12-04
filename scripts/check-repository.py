#!/usr/bin/env python3
"""Offline checks for documentation links, assets, configuration and source syntax."""
import ast
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        for name in ("src", "href", "srcset"):
            if values.get(name):
                self.links.append(values[name])


def local_target(source, destination, webroot=None):
    destination = destination.strip().strip("<>")
    parts = urlsplit(destination)
    if parts.scheme or parts.netloc or not parts.path:
        return None
    path = unquote(parts.path)
    if path.startswith("/"):
        return webroot / path.lstrip("/") if webroot else None
    return source.parent / path


def main():
    result = subprocess.run(
        ["git", "-c", "core.fsmonitor=false", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=ROOT, check=True, capture_output=True,
    )
    files = sorted({ROOT / name for name in result.stdout.decode().split("\0") if name})
    errors = []
    markdown_count = 0
    for source in files:
        if not source.is_file():
            continue
        if source.suffix == ".md":
            markdown_count += 1
            text = source.read_text(encoding="utf-8")
            # Example snippets are not active document links.
            text = re.sub(r"```.*?```", "", text, flags=re.S)
            refs = re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)
            html = References()
            html.feed(text)
            for value in refs + html.links:
                target = local_target(source, value)
                if target is not None and not target.exists():
                    errors.append(f"{source.relative_to(ROOT)}: missing {value}")
        if source.suffix == ".py":
            try:
                ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
            except (SyntaxError, UnicodeDecodeError) as error:
                errors.append(str(error))
        if source.suffix == ".svg":
            try:
                ET.parse(source)
            except ET.ParseError as error:
                errors.append(f"{source.relative_to(ROOT)}: {error}")

    portal = ROOT / "portal"
    webroot = portal if portal.exists() else ROOT / "site/dist"
    parser = References()
    page = webroot / "index.html"
    parser.feed(page.read_text(encoding="utf-8"))
    for value in parser.links:
        target = local_target(page, value, webroot)
        if target is not None and not target.exists():
            errors.append(f"{page.relative_to(ROOT)}: missing {value}")
    if portal.exists():
        projects = json.loads((portal / "projects.json").read_text(encoding="utf-8"))
        ids = [item["id"] for item in projects]
        if len(ids) != len(set(ids)):
            errors.append("portal/projects.json: duplicate project IDs")
        for item in projects:
            if not item.get("name") or not item.get("category") or urlsplit(item.get("url", "")).scheme not in ("http", "https"):
                errors.append(f"portal/projects.json: invalid entry {item.get('id')}")
        javascript = list(portal.glob("*.js")) + [ROOT / "web_client.js"]
    else:
        javascript = list(webroot.glob("*.js")) + list((ROOT / "site/src").glob("*.js"))
    for source in javascript:
        checked = subprocess.run(["node", "--check", str(source)], capture_output=True, text=True)
        if checked.returncode:
            errors.append(checked.stderr.strip())
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"PASS: {markdown_count} Markdown documents, SVG assets, homepage references, configuration and {len(javascript)} JavaScript files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
