from django.db import models

from enquiries.models import Enquiry


class Quote(models.Model):
    enquiry = models.ForeignKey(Enquiry, on_delete=models.CASCADE, related_name="quotes")
    title = models.CharField(max_length=200)
    price_per_person = models.DecimalField(max_digits=10, decimal_places=0, help_text="INR per person")
    travellers = models.PositiveSmallIntegerField(default=1)
    inclusions = models.TextField(blank=True, help_text="One item per line")
    exclusions = models.TextField(blank=True, help_text="One item per line")
    notes = models.TextField(blank=True)
    valid_until = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    @property
    def total(self):
        return self.price_per_person * self.travellers

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Sending a quote moves an open lead to "Quote sent" (never reopens booked or lost leads).
        if self.enquiry.status in (Enquiry.Status.NEW, Enquiry.Status.CONTACTED):
            self.enquiry.status = Enquiry.Status.QUOTED
            self.enquiry.save()

    def __str__(self):
        return f"{self.title} for {self.enquiry.name}"
