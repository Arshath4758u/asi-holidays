from django.contrib import admin

from .models import Package


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ("title", "region", "category", "destination", "duration_days", "price_from", "price_currency", "is_published", "is_featured")
    list_editable = ("price_from", "is_published", "is_featured")
    list_filter = ("region", "category", "is_published", "is_featured")
    search_fields = ("title", "destination")
    prepopulated_fields = {"slug": ("title",)}
    fieldsets = (
        (None, {"fields": ("title", "slug", "destination", "region", "category", "tour_type", "departure_cities",
                           "duration_days", "duration_label", "summary", "image", "moods")}),
        ("Price", {"fields": ("price_from", "price_currency", "price_on_request")}),
        ("Plan", {"fields": ("highlights", "itinerary", "inclusions", "exclusions", "notes")}),
        ("Filters", {"fields": ("suits_vegetarian", "suits_jain", "suits_halal", "suits_kids", "suits_seniors")}),
        ("Visibility", {"fields": ("is_published", "is_featured")}),
    )
