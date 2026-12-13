#!/usr/bin/env python3
"""Télécharge les images de l'ancien site vers images/uploads/ et met à jour tous les data/*.json.
Usage : python3 fetch_images.py   (relançable)   |   --dry pour simuler"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
ROOT = Path(__file__).parent
DEST = ROOT / "images" / "uploads"
DRY = "--dry" in sys.argv
HEADERS = {"User-Agent": "Mozilla/5.0", "Referer": "https://florencefrancillon.fr/"}
IMG = re.compile(r"\.(jpe?g|png|gif|webp)$", re.I)
failed = []

def local_name(url):
    name = urllib.parse.unquote(url.rsplit("/", 1)[-1])
    return re.sub(r"[^\w.\-]+", "-", name).strip("-").lower() or "image.jpg"

def fetch(url, path):
    if path.exists() and path.stat().st_size > 0:
        return True
    err = None
    for _ in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=30) as r:
                path.write_bytes(r.read())
            return True
        except Exception as e:
            err = e; time.sleep(1.5)
    print(f"  ÉCHEC  {url}  ({err})")
    return False

def convert(v):
    if not (v.startswith("http") and IMG.search(urllib.parse.urlparse(v).path)):
        return v
    name = local_name(v)
    print(("  à télécharger " if DRY else "  ") + name)
    if not DRY and not fetch(v, DEST / name):
        failed.append(v); return v
    return f"images/uploads/{name}"

def walk(o):
    if isinstance(o, dict): return {k: walk(x) for k, x in o.items()}
    if isinstance(o, list): return [walk(x) for x in o]
    return convert(o) if isinstance(o, str) else o

DEST.mkdir(parents=True, exist_ok=True)
for p in sorted((ROOT / "data").glob("*.json")):
    new = walk(json.loads(p.read_text(encoding="utf-8")))
    if not DRY: p.write_text(json.dumps(new, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"\nTerminé. {len(failed)} échec(s)." if not DRY else "\nSimulation terminée.")
for u in failed: print("  à refaire :", u)
