#!/usr/bin/env python3
"""Usage unique : telecharge et recadre les photos de l'article dalle beton (Wikimedia Commons, domaine public)."""
import subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path
UA = "MHStructureSiteBot/1.0 (https://www.mhstructure.com)"
def commons(name):
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name) + "?width=1920"
JOBS = [
    ("hero.jpg", commons("Joint Concrete Placement with NMCB 5 onboard NAF Atsugi (9878742).jpg")),
    ("img-2.jpg", commons("US Navy Seabees with NMCB-5 build a dental facility on Lombrum Naval Base, Papua New Guinea (7001619).jpg")),
    ("img-3.jpg", commons("US Navy 051215-N-0553R-001 Builder 3rd Class Charles Hannah assigned to Naval Mobile Construction Battalion One (NMCB-1) uses a trowel to finish concrete.jpg")),
]
out = Path("images/conseils/dalle-beton-epaisseur-ferraillage"); out.mkdir(parents=True, exist_ok=True)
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
