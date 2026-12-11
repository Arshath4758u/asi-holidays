"""Adds destination photos to tour packages. Run from the backend folder: python add_photos.py
Packages that already have a photo are left as they are."""
import os
import re
from collections import Counter
from pathlib import Path

import django
from django.core.files import File

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from packages.models import Package

PHOTOS = Path(__file__).resolve().parent.parent / "frontend" / "public" / "destinations"
used, added, missing = Counter(), 0, []

for p in Package.objects.order_by("slug"):
    if p.image:
        continue
    slug = re.sub(r"[^a-z0-9]+", "-", p.destination.lower()).strip("-")
    files = [PHOTOS / f"{slug}{'' if i == 1 else f'-{i}'}.jpg" for i in range(1, 7)]
    files = [f for f in files if f.exists()]
    if not files:
        missing.append(f"{p.title} ({p.destination})")
        continue
    photo = files[used[slug] % len(files)]
    used[slug] += 1
    with photo.open("rb") as fh:
        p.image.save(f"{p.slug[:60]}.jpg", File(fh), save=True)
    added += 1

print(f"Photos added: {added}")
print("No photo found for:", missing or "none")
