import json
from pathlib import Path
import re
from urllib.parse import unquote

base_dir = Path.home() / "Code/flo-site"
uploads_dir = base_dir / "images/uploads"
data_dir = base_dir / "data"

# Index local webp files by their leading hex ID (e.g., "a5ae404796")
by_prefix = {}
for p in uploads_dir.glob("*.webp"):
    prefix = p.stem.split("-", 1)[0].lower()
    by_prefix.setdefault(prefix, []).append(f"images/uploads/{p.name}")


def resolve_image(url: str) -> str:
    if not url.startswith("http"):
        return url
    filename = unquote(url.rsplit("/", 1)[-1])
    prefix = filename.split("-", 1)[0].split("_", 1)[0].lower()
    matches = by_prefix.get(prefix, [])
    if len(matches) == 1:
        return matches[0]
    # Fallback: try matching normalized slug
    slug = re.sub(r"[^a-z0-9]+", "-", filename.rsplit(".", 1)[0].lower()).strip("-")
    for p in uploads_dir.glob("*.webp"):
        if slug in p.stem.lower():
            return f"images/uploads/{p.name}"
    print(f"UNMATCHED: {url}")
    return url


def walk(node):
    if isinstance(node, list):
        return [walk(item) for item in node]
    if isinstance(node, dict):
        return {
            k: ([resolve_image(u) if isinstance(u, str) else walk(u) for u in v]
                if k == "images" and isinstance(v, list)
                else walk(v))
            for k, v in node.items()
        }
    return node


for json_file in data_dir.glob("*.json"):
    raw = json_file.read_text(encoding="utf-8")
    trailing_nl = "\n" if raw.endswith("\n") else ""
    updated = walk(json.loads(raw))
    json_file.write_text(
        json.dumps(updated, ensure_ascii=False, indent=2) + trailing_nl,
        encoding="utf-8",
    )