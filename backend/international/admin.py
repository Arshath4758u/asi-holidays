from django.contrib import admin

from .models import CurrencyRate, DestinationGuide


@admin.register(CurrencyRate)
class CurrencyRateAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "per_inr", "rate_date", "is_active")
    list_editable = ("per_inr", "rate_date", "is_active")


@admin.register(DestinationGuide)
class DestinationGuideAdmin(admin.ModelAdmin):
    list_display = ("name", "best_time", "language", "is_published", "updated_at")
    list_editable = ("is_published",)
    search_fields = ("name", "overview")
    readonly_fields = ("updated_at",)
    fieldsets = (
        (None, {"fields": ("name", "is_published", "overview")}),
        ("Facts", {"fields": ("best_time", "time_zone", "currency_note", "language")}),
        ("Visa (verified and dated only)", {"fields": ("visa_note",)}),
        ("Record", {"fields": ("updated_at",)}),
    )
