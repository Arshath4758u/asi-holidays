from django.db import models

from packages.models import Package


class PricingRule(models.Model):
    """Pricing rules for one package. Every multiplier starts at 1.00 (no change) and every
    amount starts at 0. Nothing is shown as a price until someone ticks 'configured' after
    checking the numbers with Mr. Ameer."""

    package = models.OneToOneField(Package, on_delete=models.CASCADE, related_name="pricing")
    configured = models.BooleanField(default=False, help_text="Tick only after the numbers below are confirmed")
    extra_day_rate = models.DecimalField(max_digits=10, decimal_places=0, default=0,
                                         help_text="INR per person for each day above (or below) the package length")
    standard_multiplier = models.DecimalField(max_digits=4, decimal_places=2, default=1)
    comfort_multiplier = models.DecimalField(max_digits=4, decimal_places=2, default=1)
    premium_multiplier = models.DecimalField(max_digits=4, decimal_places=2, default=1)
    peak_months = models.CharField(max_length=40, blank=True,
                                   help_text="Month numbers that are peak season, e.g. 4,5,10,11,12. Blank = none")
    peak_multiplier = models.DecimalField(max_digits=4, decimal_places=2, default=1)
    group_discount_from = models.PositiveSmallIntegerField(null=True, blank=True,
                                                           help_text="Number of travellers needed for the group discount")
    group_discount_percent = models.DecimalField(max_digits=4, decimal_places=1, default=0)
    single_supplement = models.DecimalField(max_digits=10, decimal_places=0, default=0,
                                            help_text="INR per person who has a room alone")
    child_fare_percent = models.PositiveSmallIntegerField(default=100, help_text="Child fare as a % of the adult fare")

    def __str__(self):
        return f"Pricing: {self.package.title}"
