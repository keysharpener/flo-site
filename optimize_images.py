#!/usr/bin/env python3
"""Réduit les images de images/uploads/ en WebP (1600 px max) et met à jour tous les data/*.json.
Originaux déplacés dans originals/ (non publié). Prérequis : pip install pillow"""
import json, shutil, sys
from pathlib import Path
try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Installez Pillow d'abord :  pip install pillow")
ROOT = Path(__file__).parent
SRC = ROOT / "images" / "uploads"; ORIG = ROOT / "originals"
ORIG.mkdir(exist_ok=True)
converted = {}
for f in sorted(SRC.iterdir()):
    if f.suffix.lower() not in {".jpg", ".jpeg", ".png"}: continue
    out = f.with_suffix(".webp")
    with Image.open(f) as im:
        im = ImageOps.exif_transpose(im).convert("RGB"); im.thumbnail((1600, 1600))
        im.save(out, "WEBP", quality=82, method=6)
    shutil.move(str(f), ORIG / f.name)
    converted[f"images/uploads/{f.name}"] = f"images/uploads/{out.name}"
    print(f"{f.name} → {out.name}  ({out.stat().st_size // 1024} Ko)")
def walk(o):
    if isinstance(o, dict): return {k: walk(x) for k, x in o.items()}
    if isinstance(o, list): return [walk(x) for x in o]
    return converted.get(o, o) if isinstance(o, str) else o
for p in sorted((ROOT / "data").glob("*.json")):
    p.write_text(json.dumps(walk(json.loads(p.read_text(encoding="utf-8"))), ensure_ascii=False, indent=2), encoding="utf-8")
print(f"\n{len(converted)} image(s) converties.")
