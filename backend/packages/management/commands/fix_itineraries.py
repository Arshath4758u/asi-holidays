import json
from pathlib import Path

from django.core.management.base import BaseCommand

from packages.models import Package

DATA = Path(__file__).resolve().parents[2] / "data" / "catalogue.json"


class Command(BaseCommand):
    help = ("Updates ONLY the itinerary text of existing packages from the catalogue file "
            "(repairs lines that were cut in the middle of a word). Prices, titles, photos and "
            "every other field are left exactly as they are. Safe to run again.")

    def handle(self, *args, **options):
        changed = 0
        for t in json.loads(DATA.read_text(encoding="utf8")):
            text = "\n".join(t["itinerary"])
            changed += Package.objects.filter(slug=t["slug"]).exclude(itinerary=text).update(itinerary=text)
        self.stdout.write(f"{changed} package itinerary(ies) updated. Nothing else was changed.")
