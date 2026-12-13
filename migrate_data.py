#!/usr/bin/env python3
"""Sépare data/site.json en bio.json, sculptures.json, expositions.json
et crée sections.json. À lancer une seule fois (sans danger si relancé)."""
import json
from pathlib import Path
D = Path(__file__).parent / "data"
src = D / "site.json"
def dump(name, obj):
    (D / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
if src.exists():
    s = json.loads(src.read_text(encoding="utf-8"))
    dump("bio.json", {"portrait": s.get("portrait", ""), "bio": s.get("bio", "")})
    dump("sculptures.json", {"text": s.get("sculptures_text", ""), "images": s.get("sculptures_images", [])})
    dump("expositions.json", {"expositions": s.get("expositions", [])})
    src.rename(D / "site.json.old")
    print("site.json séparé en bio.json, sculptures.json, expositions.json (ancien fichier : site.json.old)")
else:
    print("site.json absent : rien à séparer.")
if not (D / "sections.json").exists():
    dump("sections.json", {"sections": []})
    print("sections.json créé (vide).")
