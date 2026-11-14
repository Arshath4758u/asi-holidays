import csv
import re

from django.core.management.base import BaseCommand

from enquiries.models import Enquiry
from growth.models import Unsubscribe
from trust.models import CallBooking


def _digits(value):
    return re.sub(r"\D", "", str(value or ""))


class Command(BaseCommand):
    help = ("Export WhatsApp numbers that agreed to be contacted and have not unsubscribed. "
            "Send messages only with WhatsApp-approved templates.")

    def add_arguments(self, parser):
        parser.add_argument("--out", default="broadcast_list.csv")

    def handle(self, *args, **opts):
        consented = {}
        for number in Enquiry.objects.filter(consent_followup=True).values_list("whatsapp_number", flat=True):
            consented.setdefault(_digits(number), "enquiry")
        for number in CallBooking.objects.filter(consent_followup=True).values_list("whatsapp_number", flat=True):
            consented.setdefault(_digits(number), "call booking")
        opted_out = set(Unsubscribe.objects.values_list("whatsapp_number", flat=True))
        rows = [(n, src) for n, src in sorted(consented.items())
                if 10 <= len(n) <= 13 and n not in opted_out]
        with open(opts["out"], "w", newline="", encoding="utf-8") as fh:
            writer = csv.writer(fh)
            writer.writerow(["whatsapp_number", "source"])
            writer.writerows(rows)
        self.stdout.write(f"{len(rows)} contact(s) written to {opts['out']} "
                          f"({len(opted_out)} unsubscribed numbers excluded).")
