from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from enquiries.models import Enquiry
from packages.models import Package


class Consultant(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120, blank=True, help_text="e.g. Honeymoon specialist")
    languages = models.CharField(max_length=120, blank=True, help_text="e.g. English, Tamil, Hindi")
    bio = models.TextField(blank=True)
    photo_url = models.URLField(blank=True, help_text="Link to an approved photo of the consultant")
    show_on_site = models.BooleanField(default=False, help_text="Tick to publish this profile")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Review(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    author_name = models.CharField(max_length=120)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    text = models.TextField(max_length=1000)
    trip = models.CharField(max_length=120, blank=True, help_text="Trip or destination the review is about")
    package = models.ForeignKey(Package, null=True, blank=True, on_delete=models.SET_NULL, related_name="reviews")
    consent_publish = models.BooleanField(default=False, help_text="The reviewer agreed to publication")
    booked_enquiry = models.ForeignKey(Enquiry, null=True, blank=True, on_delete=models.SET_NULL, related_name="reviews",
                                       help_text="The booked enquiry this trip came from")
    is_verified = models.BooleanField(default=False,
                                      help_text="Tick ONLY after confirming the trip happened (e.g. linked booking)")
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    @property
    def publishable(self):
        return self.status == self.Status.APPROVED and self.consent_publish

    def __str__(self):
        return f"{self.author_name} ({self.rating}/5)"


class CallSlot(models.Model):
    consultant = models.ForeignKey(Consultant, on_delete=models.CASCADE, related_name="slots")
    starts_at = models.DateTimeField()
    duration_minutes = models.PositiveSmallIntegerField(default=30)
    is_booked = models.BooleanField(default=False, editable=False)

    class Meta:
        ordering = ["starts_at"]
        constraints = [models.UniqueConstraint(fields=["consultant", "starts_at"], name="unique_consultant_slot")]

    def __str__(self):
        return f"{self.consultant} at {self.starts_at:%d %b %H:%M}"


class CallBooking(models.Model):
    slot = models.OneToOneField(CallSlot, on_delete=models.PROTECT, related_name="booking")
    name = models.CharField(max_length=120)
    whatsapp_number = models.CharField(max_length=20)
    topic = models.CharField(max_length=200, blank=True)
    consent_followup = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.slot}"
