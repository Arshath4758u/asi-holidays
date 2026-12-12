from django.core.management.base import BaseCommand

from content.models import PolicyPage
from packages.management.commands.import_catalogue import INDIAN_TERMS


class Command(BaseCommand):
    help = "Puts the Terms and conditions text on the Terms page. Does not touch any other policy page."

    def handle(self, *args, **options):
        PolicyPage.objects.update_or_create(slug="terms", defaults={"body": INDIAN_TERMS})
        self.stdout.write("Terms and conditions page updated.")
