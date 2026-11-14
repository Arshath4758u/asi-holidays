from django.core.management.base import BaseCommand

from content.models import SiteSettings
from packages.destinations import DEPARTURE_CITIES, DESTINATIONS, slugify_destination
from packages.models import Package

WHATSAPP_NUMBER = "917339516033"
PHONE_DISPLAY = "+91 73395 16033"
ABOUT_TEXT = ("ASI Global Travel plans personal holidays from India for individuals, families, groups and "
              "corporate clients.")


class Command(BaseCommand):
    help = ("Set the ASI Global Travel contact details and create the 15 destinations as DRAFT packages. "
            "Safe to run again: existing packages are never overwritten and nothing is published.")

    def handle(self, *args, **options):
        site = SiteSettings.load()
        site.whatsapp_number = WHATSAPP_NUMBER
        site.phone_display = PHONE_DISPLAY
        site.about_text = ABOUT_TEXT
        site.save()

        created = 0
        for d in DESTINATIONS:
            _, made = Package.objects.get_or_create(
                slug=f"{slugify_destination(d['name'])}-holiday",
                defaults=dict(
                    title=f"{d['name']} Holiday",
                    destination=d["name"],
                    region=Package.Region.INTERNATIONAL,
                    category=Package.Category.HOLIDAY,
                    tour_type=Package.TourType.FIT,
                    departure_cities=DEPARTURE_CITIES,
                    duration_days=d["duration_days"],
                    price_from=0,
                    summary=d["summary"],
                    is_published=False,
                ),
            )
            created += int(made)
        self.stdout.write(f"Contact details set. {created} new draft destination package(s) created. "
                          f"Prices are 0 and nothing is published until confirmed.")
