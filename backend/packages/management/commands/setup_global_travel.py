from django.core.management.base import BaseCommand

from content.models import SiteSettings

WHATSAPP_NUMBER = "917339516033"
PHONE_DISPLAY = "+91 73395 16033"
ABOUT_TEXT = ("ASI Global Travel plans personal holidays from India for individuals, families, groups and "
              "corporate clients.")


class Command(BaseCommand):
    help = "Set the ASI Global Travel contact details. Safe to run again."

    def handle(self, *args, **options):
        site = SiteSettings.load()
        site.whatsapp_number = WHATSAPP_NUMBER
        site.phone_display = PHONE_DISPLAY
        site.about_text = ABOUT_TEXT
        site.save()
        self.stdout.write("Contact details set.")
