"""Write THIRD_PARTY_NOTICES.txt from components.json: python3 tools/notices.py."""

import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
RULE = "=" * 80


def fetch(source: dict) -> str:
    """Read a licence, or the lines of a source file that hold one."""
    with urllib.request.urlopen(source["url"]) as response:  # noqa: S310 - our own list
        lines = response.read().decode().splitlines()
    first, last = source.get("lines", [1, len(lines)])
    if last > len(lines):
        raise SystemExit(f"{source['url']} has only {len(lines)} lines")
    return "\n".join(line.rstrip() for line in lines[first - 1 : last]).strip("\n")


def main() -> None:
    """Write each licence once, under the components it covers."""
    components = json.loads((ROOT / "components.json").read_text())["components"]
    by_text = {}
    for part in components:
        text = "\n\n".join(fetch(source) for source in part["text"])
        by_text.setdefault(text, []).append(part)
    out = ["The firmware images include the software below, each under its own licence."]
    for text, parts in by_text.items():
        names = "\n".join(f"{p['name']} {p['version']} ({p['licence']})" for p in parts)
        out.append(f"{RULE}\n{names}\n{RULE}\n\n{text}")
    (ROOT / "THIRD_PARTY_NOTICES.txt").write_text("\n\n".join(out) + "\n")


if __name__ == "__main__":
    main()
