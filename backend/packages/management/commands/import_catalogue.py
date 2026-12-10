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
INDIAN_TERMS = """TERMS & CONDITIONS

Hotel Rate Fluctuations: Hotel rates may vary at any time of the year due to several factors, including holiday weekends, conventions, festivals, special events, blackout dates, weather conditions, and seasonal demand.

Package Pricing: The quoted price is on a per-person basis, based on twin-sharing accommodation, and is subject to availability at the time of booking.

Hotel Changes & Peak Periods: Any hotel changes or travel during peak periods will involve additional costs.

Alternative Arrangements: Travel Club Holidays reserves the right to provide alternative hotel accommodation and transfers of an equivalent or higher standard, subject to availability.

Wi-Fi: Wi-Fi availability is at the discretion of the hotel. If additional charges apply, the guest must pay directly to the hotel.

Hotel Incidentals: Guests may be required to provide a credit card or cash deposit at the hotel towards incidental expenses. No charges will be levied unless guests use services not included in the package. Any incidental expenses must be settled directly by the guest with the hotel.

Unused Services: No refunds, either in part or in full, will be provided for any unused services included in the package, such as ground transportation, meals, accommodation or sightseeing tours.

Governing Law & Jurisdiction: Any complaints, disputes or claims arising from this package or the services provided by Travel Club Holidays shall be handled in accordance with the applicable laws of the State of Kuwait and shall be subject to the jurisdiction of the competent courts of Kuwait."""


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
        PolicyPage.objects.filter(slug__in=["privacy", "cancellation"]).delete()
        self.stdout.write(f"{len(keep)} tours published. {unpublished} old package(s) unpublished. "
                          f"Indian terms set (placeholder).")
