from django.conf import settings
from django.db import models


class SavedTrip(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="saved_trips")
    package = models.ForeignKey("packages.Package", on_delete=models.CASCADE, related_name="saved_by")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [models.UniqueConstraint(fields=["user", "package"], name="unique_saved_trip")]

    def __str__(self):
        return f"{self.user.email}: {self.package.title}"
