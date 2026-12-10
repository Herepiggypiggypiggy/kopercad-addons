#!/usr/bin/env python3
"""Add or replace one row of index.json for a built .kcaddon package.

    scripts/update_index.py PACKAGE.kcaddon [--index index.json] [--repo OWNER/NAME]

Reads manifest.toml from the package (id, name, version, publisher, description, requires_app,
api_version), measures size and SHA-256 of the file itself and writes the download address of the
release asset `<id>-<version>`. Rows are keyed by (id, version); the file stays sorted by id and
version. Standard library only.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import tomllib
import zipfile
from datetime import date


def version_key(v):
    return tuple(int(p) if p.isdigit() else 0 for p in re.split(r"[.\-+]", v))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("package")
    ap.add_argument("--index", default="index.json")
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "Herepiggypiggypiggy/kopercad-addons"))
    ap.add_argument("--raw", action="store_true", help="use the raw.githubusercontent.com address of packages/<file> on main instead of the release address")
    args = ap.parse_args()

    with zipfile.ZipFile(args.package) as z:
        manifest = tomllib.loads(z.read("manifest.toml").decode("utf-8"))
    a = manifest["addon"]
    data = open(args.package, "rb").read()
    name = os.path.basename(args.package)
    tag = f"{a['id']}-{a['version']}"
    if name != f"{tag}.kcaddon":
        sys.exit(f"{name}: the file name must be {tag}.kcaddon")

    row = {
        "id": a["id"],
        "name": a.get("name", a["id"]),
        "version": a["version"],
        "publisher": a.get("publisher", ""),
        "description": a.get("description", ""),
        "requires_app": a.get("requires_app", ""),
        "api_version": a.get("api_version", 1),
        "requires_addons": list(a.get("requires_addons", [])),
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "url": (f"https://raw.githubusercontent.com/{args.repo}/main/packages/{name}" if args.raw
                else f"https://github.com/{args.repo}/releases/download/{tag}/{name}"),
    }
    index = json.load(open(args.index, encoding="utf-8"))
    index["addons"] = [r for r in index["addons"] if (r["id"], r["version"]) != (row["id"], row["version"])]
    index["addons"].append(row)
    index["addons"].sort(key=lambda r: (r["id"], version_key(r["version"])))
    index["updated"] = date.today().isoformat()
    with open(args.index, "w", encoding="utf-8", newline="\n") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"{tag}: {row['size']} bytes, sha256 {row['sha256']}")


if __name__ == "__main__":
    main()
