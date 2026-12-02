from datetime import date

from django.core.management.base import BaseCommand

from international.models import CurrencyRate

CURRENCIES = [
    ("USD", "US Dollar"), ("EUR", "Euro"), ("GBP", "British Pound"),
    ("AED", "UAE Dirham"), ("SAR", "Saudi Riyal"), ("QAR", "Qatari Riyal"), ("OMR", "Omani Rial"),
    ("SGD", "Singapore Dollar"), ("MYR", "Malaysian Ringgit"), ("THB", "Thai Baht"),
    ("IDR", "Indonesian Rupiah"), ("VND", "Vietnamese Dong"), ("LKR", "Sri Lankan Rupee"),
    ("NPR", "Nepalese Rupee"), ("JPY", "Japanese Yen"), ("CHF", "Swiss Franc"), ("AUD", "Australian Dollar"),
    ("KWD", "Kuwaiti Dinar"),
]


class Command(BaseCommand):
    help = "Add the supported currencies. Rates start unset and stay off until staff enter them."

    def handle(self, *args, **options):
        created = 0
        for code, name in CURRENCIES:
            _, made = CurrencyRate.objects.get_or_create(
                code=code,
                defaults=dict(name=name, per_inr=0, rate_date=date.today(), is_active=False),
            )
            created += int(made)
        self.stdout.write(f"{created} currencies added. Enter each rate in the admin and tick 'is active'.")
