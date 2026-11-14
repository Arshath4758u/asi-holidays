from django.contrib import admin, messages

from .models import PricingRule


@admin.register(PricingRule)
class PricingRuleAdmin(admin.ModelAdmin):
    list_display = ("package", "configured", "extra_day_rate", "hotel_summary", "peak_months", "group_discount_percent")
    list_filter = ("configured",)
    list_editable = ("configured",)
    search_fields = ("package__title",)
    actions = ["mark_confirmed"]

    @admin.display(description="Hotel x (std / comfort / premium)")
    def hotel_summary(self, obj):
        return f"{obj.standard_multiplier} / {obj.comfort_multiplier} / {obj.premium_multiplier}"

    @admin.action(description="Mark selected prices as confirmed")
    def mark_confirmed(self, request, queryset):
        n = queryset.update(configured=True)
        self.message_user(request, f"{n} price rule(s) marked as confirmed.", level=messages.SUCCESS)
