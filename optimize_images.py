#!/usr/bin/env python3
"""Réduit les images de images/uploads/ en WebP (1600 px max) et met à jour les JSON.
Les originaux sont déplacés dans originals/ (non publié, voir .gitignore).
Prérequis : pip install pillow
Usage : python3 optimize_images.py   (relançable sans risque)"""
import json, shutil, sys
from pathlib import Path
try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Installez Pillow d'abord :  pip install pillow")

ROOT = Path(__file__).parent
SRC = ROOT / "images" / "uploads"
ORIG = ROOT / "originals"
MAX, QUALITY = 1600, 82
EXT = {".jpg", ".jpeg", ".png"}
ORIG.mkdir(exist_ok=True)

converted = {}
for f in sorted(SRC.iterdir()):
    if f.suffix.lower() not in EXT:
        continue
    out = f.with_suffix(".webp")
    with Image.open(f) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((MAX, MAX))
        im.save(out, "WEBP", quality=QUALITY, method=6)
    shutil.move(str(f), ORIG / f.name)
    converted[f"images/uploads/{f.name}"] = f"images/uploads/{out.name}"
    print(f"{f.name} → {out.name}  ({out.stat().st_size // 1024} Ko)")

def swap(u):
    return converted.get(u, u)

p = ROOT / "data" / "works.json"
d = json.loads(p.read_text(encoding="utf-8"))
for w in d["works"]:
    w["images"] = [swap(u) for u in w["images"]]
p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")

p = ROOT / "data" / "site.json"
s = json.loads(p.read_text(encoding="utf-8"))
s["portrait"] = swap(s["portrait"])
s["sculptures_images"] = [swap(u) for u in s.get("sculptures_images", [])]
p.write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"\n{len(converted)} image(s) converties.")
