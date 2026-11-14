from django.db import models


class CurrencyRate(models.Model):
    """Exchange rates entered by staff. Nothing is converted until a rate is active.
    Enter the rate you are willing to quote, with the date you set it."""
    code = models.CharField(max_length=3, unique=True, help_text="ISO code, e.g. USD")
    name = models.CharField(max_length=40, help_text="e.g. US Dollar")
    per_inr = models.DecimalField(max_digits=12, decimal_places=6,
                                  help_text="How many units of this currency equal 1 INR")
    rate_date = models.DateField(help_text="The date this rate was set")
    is_active = models.BooleanField(default=False, help_text="Tick to show prices in this currency")

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return f"{self.code} ({self.name})"


class DestinationGuide(models.Model):
    """Destination details written by staff. Only published guides are shown.
    Leave a field blank and the site shows 'To be confirmed'."""
    name = models.CharField(max_length=80, unique=True,
                            help_text="Must match a destination name, e.g. Malaysia or Dubai / UAE")
    best_time = models.CharField(max_length=120, blank=True, help_text="e.g. November to February")
    time_zone = models.CharField(max_length=60, blank=True, help_text="e.g. GMT+8")
    currency_note = models.CharField(max_length=120, blank=True, help_text="e.g. Malaysian Ringgit (MYR)")
    language = models.CharField(max_length=60, blank=True, help_text="e.g. Malay, English")
    visa_note = models.TextField(blank=True, help_text="Only verified, dated visa information")
    overview = models.TextField(blank=True)
    is_published = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
