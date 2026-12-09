import json
from pathlib import Path

from django.core.management.base import BaseCommand

from content.models import PolicyPage
from packages.destinations import DEPARTURE_CITIES
from packages.models import Package
from packages.tagging import tags_for

DATA = Path(__file__).resolve().parents[2] / "data" / "catalogue.json"

# Tours shown under Popular packages on the home page.
FEATURED_KEYS = {"1", "6", "32"}

# Placeholder Indian terms. Replace with the client's final wording before going live.
INDIAN_TERMS = """Standard terms and conditions (placeholder, to be replaced with the final wording supplied by ASI Global Travel).

1. Prices are per person on a twin-sharing basis unless stated otherwise, and are subject to availability at the time of booking.
2. Hotel rates may change due to holidays, events, peak seasons and availability. Changes in hotel category or travel during peak periods may involve additional costs.
3. International airfare, visas, travel insurance, tourism taxes, entrance fees and personal expenses are not included unless stated in the inclusions.
4. Refunds for unused services are subject to the cancellation policy and the terms of the airline, hotel and other suppliers.
5. Any dispute is subject to the laws of India and the jurisdiction of the competent courts in India."""


# Mid-market rate from the converter screenshot: 1 KWD = 299.18 INR. Change it if the client gives other rates.
KWD_TO_INR = 299.18


def _inr(kd):
    """Catalogue prices are in KD. Packages store rupees, rounded to the nearest 100."""
    return int(round((kd or 0) * KWD_TO_INR / 100.0) * 100)


def _text(lines):
    return "\n".join(lines)


class Command(BaseCommand):
    help = ("Import the 47-tour catalogue as published packages (prices in KWD, or Request a Quote). "
            "Old sample and draft packages are unpublished, not deleted. Safe to run again.")

    def handle(self, *args, **options):
        tours = json.loads(DATA.read_text(encoding="utf8"))
        keep = []
        for t in tours:
            keep.append(t["slug"])
            Package.objects.update_or_create(
                slug=t["slug"],
                defaults=dict(
                    title=t["title"],
                    destination=t["destination"],
                    region=t["region"],
                    tour_type=t["tour_type"],
                    departure_cities=DEPARTURE_CITIES,
                    duration_days=t["duration_days"],
                    duration_label=t["duration_label"],
                    price_from=_inr(t["price_kd"]),
                    price_currency="INR",
                    price_on_request=t["price_on_request"],
                    summary=t["summary"],
                    highlights=_text(t["highlights"]),
                    itinerary=_text(t["itinerary"]),
                    inclusions=_text(t["inclusions"]),
                    exclusions=_text(t["exclusions"]),
                    notes=_text(t["notes"]),
                    is_published=True,
                    is_featured=t["key"] in FEATURED_KEYS,
                    **tags_for(t),
                ),
            )
        unpublished = Package.objects.filter(is_published=True).exclude(slug__in=keep).update(is_published=False)
        PolicyPage.objects.update_or_create(slug="terms", defaults={"body": INDIAN_TERMS})
        self.stdout.write(f"{len(keep)} tours published. {unpublished} old package(s) unpublished. "
                          f"Indian terms set (placeholder).")
