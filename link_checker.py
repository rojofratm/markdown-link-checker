"""Find missing local targets in simple inline Markdown links."""
import re
from pathlib import Path
from urllib.parse import urlsplit, unquote
def broken_links(file):
    file = Path(file)
    broken = []
    for target in re.findall(r'\[[^\]\n]*\]\(([^\s()]+)\)',file.read_text(encoding="utf-8")):
        url = urlsplit(target)
        if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
            continue
        if not (file.parent / unquote(url.path)).exists():
            broken.append(target)
    return broken
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    args = parser.parse_args()
    for file in sorted(Path(args.directory).rglob("*.md")):
        for target in broken_links(file):
            print(f"{file}: {target}")
