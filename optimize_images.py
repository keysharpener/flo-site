#!/usr/bin/env python3
"""Convert the photos in images/uploads/ to WebP (1600 px max) and fix the paths in data/*.json.
  python3 optimize_images.py        -> locally: originals are moved to originals/ (not published)
  python3 optimize_images.py --ci   -> in GitHub Actions: originals are deleted
Safe to rerun. Requires: pip install pillow"""
import json, shutil, sys
from pathlib import Path
try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Installez Pillow d'abord :  pip install pillow")

ROOT = Path(__file__).parent
SRC = ROOT / "images" / "uploads"
ORIG = ROOT / "originals"
CI = "--ci" in sys.argv
RAW = {".jpg", ".jpeg", ".png"}
SRC.mkdir(parents=True, exist_ok=True)
if not CI:
    ORIG.mkdir(exist_ok=True)

n = 0
for f in sorted(SRC.iterdir()):
    if f.suffix.lower() not in RAW:
        continue
    out = f.with_suffix(".webp")
    with Image.open(f) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((1600, 1600))
        im.save(out, "WEBP", quality=82, method=6)
    f.unlink() if CI else shutil.move(str(f), ORIG / f.name)
    print(f"{f.name} → {out.name}  ({out.stat().st_size // 1024} Ko)")
    n += 1

def fix(v):
    """Replace a .jpg/.png path with .webp if the .webp file exists (keeps any leading /)."""
    if not (isinstance(v, str) and "images/uploads/" in v):
        return v
    p = Path(v.lstrip("/"))
    if p.suffix.lower() in RAW and (ROOT / p.with_suffix(".webp")).exists():
        return v[: len(v) - len(p.suffix)] + ".webp"
    return v

def walk(o):
    if isinstance(o, dict): return {k: walk(x) for k, x in o.items()}
    if isinstance(o, list): return [walk(x) for x in o]
    return fix(o)

for p in sorted((ROOT / "data").glob("*.json")):
    old = json.loads(p.read_text(encoding="utf-8"))
    new = walk(old)
    if new != old:
        p.write_text(json.dumps(new, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"chemins corrigés dans {p.name}")
print(f"\n{n} image(s) convertie(s).")
