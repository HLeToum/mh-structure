#!/usr/bin/env python3
"""Usage unique : telecharge et recadre les photos de l'article Mur de soutenement (Wikimedia Commons)."""
import subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path
UA = "MHStructureSiteBot/1.0 (https://www.mhstructure.com)"
def commons(name):
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name) + "?width=1920"
JOBS = [
    ("hero.jpg", commons('Retaining Wall Construction - Leicester - geograph.org.uk - 8013728.jpg')),
    ("img-2.jpg", commons('L type retaining walls 2023-04 1.jpg')),
    ("img-3.jpg", commons("Mur de soutènement d'une ancienne terrasse.JPG")),
]
out = Path("images/conseils/mur-de-soutenement-etude-structure"); out.mkdir(parents=True, exist_ok=True)
for nom, url in JOBS:
    src = Path("/tmp") / nom
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                src.write_bytes(r.read()); break
        except Exception as e:
            print("retry", e); time.sleep(2 ** t)
    else:
        sys.exit("echec " + url)
    subprocess.run([sys.executable, "tools/prepare-image.py", str(src), str(out / nom)], check=True)
