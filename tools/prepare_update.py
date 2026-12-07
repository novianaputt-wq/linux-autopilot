from pathlib import Path
from datetime import datetime
import shutil

ROOT = Path(__file__).resolve().parent.parent
BACKUP = ROOT / "backups" / datetime.now().strftime("%Y%m%d-%H%M%S")

FILES = [
    "web/templates/index.html",
    "web/static/css/style.css",
    "web/static/js/app.js",
    "web/app.py",
]

BACKUP.mkdir(parents=True, exist_ok=True)

for filename in FILES:
    source = ROOT / filename

    if source.exists():
        destination = BACKUP / filename
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        print(f"[BACKUP] {filename}")
    else:
        print(f"[SKIP] {filename} tidak ditemukan")

print("\nBackup selesai.")
print(f"Lokasi backup: {BACKUP}")
