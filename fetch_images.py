#!/usr/bin/env python3
"""Télécharge toutes les images de l'ancien site vers images/uploads/
et met à jour data/works.json et data/site.json.
Usage : python3 fetch_images.py          (relançable sans risque)
        python3 fetch_images.py --dry    (liste seulement)"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
DEST = ROOT / "images" / "uploads"
DRY = "--dry" in sys.argv
HEADERS = {"User-Agent": "Mozilla/5.0", "Referer": "https://florencefrancillon.fr/"}

def local_name(url):
    name = urllib.parse.unquote(url.rsplit("/", 1)[-1])
    name = re.sub(r"[^\w.\-]+", "-", name, flags=re.UNICODE).strip("-").lower()
    return name or "image.jpg"

def fetch(url, path):
    if path.exists() and path.stat().st_size > 0:
        return True
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as r:
                path.write_bytes(r.read())
            return True
        except Exception as e:
            err = e
            time.sleep(1.5)
    print(f"  ÉCHEC  {url}  ({err})")
    return False

def convert(url, failed):
    if not url.startswith("http"):
        return url
    name = local_name(url)
    path = DEST / name
    print(("  à télécharger " if DRY else "  ") + name)
    if not DRY and not fetch(url, path):
        failed.append(url)
        return url            # on garde l'ancien lien si le téléchargement échoue
    return f"images/uploads/{name}"

def main():
    DEST.mkdir(parents=True, exist_ok=True)
    failed = []

    p = ROOT / "data" / "works.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    for w in d["works"]:
        w["images"] = [convert(u, failed) for u in w["images"]]
    if not DRY: p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")

    p = ROOT / "data" / "site.json"
    s = json.loads(p.read_text(encoding="utf-8"))
    s["portrait"] = convert(s["portrait"], failed)
    s["sculptures_images"] = [convert(u, failed) for u in s.get("sculptures_images", [])]
    if not DRY: p.write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\nTerminé. {len(failed)} échec(s)." if not DRY else "\nSimulation terminée.")
    for u in failed: print("  à refaire :", u)

main()
