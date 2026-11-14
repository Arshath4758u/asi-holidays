from django.db import models
from django.utils import timezone

from packages.models import Package


class PageSEO(models.Model):
    """Search metadata for a package page. Only approved text is ever published."""
    slug = models.SlugField(unique=True, help_text="Same as the package slug")
    package = models.ForeignKey(Package, null=True, blank=True, on_delete=models.SET_NULL, related_name="seo")
    meta_title = models.CharField(max_length=70)
    meta_description = models.CharField(max_length=160)
    body = models.TextField(blank=True, help_text="Short description, about 120 words")
    approved = models.BooleanField(default=False, help_text="Tick after reading and correcting the text")
    approved_at = models.DateTimeField(null=True, blank=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["slug"]
        verbose_name = "page SEO"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._snapshot = self._content()

    def _content(self):
        return (self.__dict__.get("meta_title"), self.__dict__.get("meta_description"), self.__dict__.get("body"))

    def save(self, *args, **kwargs):
        # Any edit to the text needs a fresh approval.
        if self.pk and self._content() != getattr(self, "_snapshot", None):
            self.approved = False
            self.approved_at = None
        if self.approved and self.approved_at is None:
            self.approved_at = timezone.now()
        super().save(*args, **kwargs)
        self._snapshot = self._content()

    def __str__(self):
        return self.slug


class Offer(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    campaign = models.CharField(max_length=80, blank=True, help_text="Tracking name, e.g. monsoon-kerala-2026")
    package = models.ForeignKey(Package, null=True, blank=True, on_delete=models.SET_NULL, related_name="offers")
    summary = models.TextField(blank=True)
    discount_text = models.CharField(max_length=120, blank=True, help_text="e.g. Save Rs 5,000 per couple")
    valid_from = models.DateField(null=True, blank=True)
    valid_until = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0, editable=False)

    class Meta:
        ordering = ["-valid_until", "title"]

    def is_live(self, today=None):
        today = today or timezone.localdate()
        if not self.is_active:
            return False
        if self.valid_from and today < self.valid_from:
            return False
        if self.valid_until and today > self.valid_until:
            return False
        return True

    def __str__(self):
        return self.title


class Unsubscribe(models.Model):
    """Digits-only WhatsApp number that asked not to receive broadcasts."""
    whatsapp_number = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.whatsapp_number
