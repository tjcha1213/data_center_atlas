#!/usr/bin/env python3
"""Verify the supplied static export without changing its website files."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import hashlib
import json
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent.parent
manifest = json.loads((ROOT / "export-checksums.json").read_text())
for name, expected in manifest.items():
    assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, f"Export changed: {name}"
    if name.endswith(".json"):
        json.loads((ROOT / name).read_text())

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.assets, self.scripts, self.ids = [], [], set()
        self.inline = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag in ("img", "script", "iframe") and attrs.get("src"):
            self.assets.append(attrs["src"])
        if tag == "link" and attrs.get("href"):
            self.assets.append(attrs["href"])
        if tag == "script" and not attrs.get("src"):
            self.inline = []

    def handle_data(self, data):
        if self.inline is not None:
            self.inline.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.inline is not None:
            self.scripts.append("".join(self.inline))
            self.inline = None

page = Page()
page.feed((ROOT / "index.html").read_text())
for script in page.scripts:
    page.assets.extend(re.findall(r'fetch\([\"\x27]([^\"\x27]+)[\"\x27]', script))
for asset in page.assets:
    parsed = urlsplit(asset)
    if parsed.scheme or parsed.netloc or not parsed.path:
        continue
    path = (ROOT / unquote(parsed.path)).resolve()
    assert path.is_relative_to(ROOT) and path.is_file(), f"Missing local asset: {asset}"
for section in ("operating", "restrictions", "backlash", "howto"):
    assert "view-" + section in page.ids, f"Missing section: {section}"

node = shutil.which("node")
if node:
    with tempfile.TemporaryDirectory(prefix="atlas-syntax-") as directory:
        for index, script in enumerate(page.scripts):
            path = Path(directory) / f"inline-{index}.js"
            path.write_text(script)
            subprocess.run([node, "--check", str(path)], check=True, capture_output=True)
    print(f"PASS: {len(page.scripts)} inline JavaScript blocks passed syntax checks.")
else:
    print("SKIPPED: JavaScript syntax checks (Node.js is not installed).")
print(f"PASS: all {len(manifest)} exported files match their original hashes; JSON, local assets, and four page sections are valid.")
