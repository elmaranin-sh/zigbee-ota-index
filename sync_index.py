"""Combine the device release indexes listed in sources.txt."""

import json
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen


def collect(sources):
    images = []
    for source in sources:
        with urlopen(source, timeout=30) as response:
            entries = json.load(response)
        if not isinstance(entries, list) or not entries:
            raise ValueError(f"{source} must contain a list of firmware images")
        for entry in entries:
            for field in ("manufacturerCode", "imageType", "fileVersion"):
                if not isinstance(entry.get(field), int):
                    raise ValueError(f"{source} has an invalid {field}")
            if not entry.get("url"):
                raise ValueError(f"{source} has an image without a URL")
            url = urljoin(source, entry["url"])
            if urlsplit(url).scheme != "https":
                raise ValueError(f"{source} has an invalid firmware URL: {url}")
            images.append({**entry, "url": url})
    return images


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    sources = (root / "sources.txt").read_text().split()
    if not sources:
        raise ValueError("sources.txt must contain at least one device index")
    images = collect(sources)
    (root / "index.json").write_text(json.dumps(images, indent=2, ensure_ascii=False) + "\n")
