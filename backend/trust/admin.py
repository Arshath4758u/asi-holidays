from django.contrib import admin, messages

from .models import CallBooking, CallSlot, Consultant, Review


@admin.register(Consultant)
class ConsultantAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "languages", "show_on_site", "order")
    list_editable = ("show_on_site", "order")
    search_fields = ("name", "role")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("author_name", "rating", "trip", "status", "consent_publish", "is_verified", "created_at")
    list_editable = ("is_verified",)
    list_filter = ("status", "consent_publish", "is_verified", "rating")
    search_fields = ("author_name", "text", "trip")
    readonly_fields = ("created_at", "booked_enquiry")
    actions = ["approve", "reject"]

    @admin.action(description="Approve selected reviews (only those with publishing consent)")
    def approve(self, request, queryset):
        ok = queryset.filter(consent_publish=True).update(status=Review.Status.APPROVED)
        skipped = queryset.count() - ok
        msg = f"{ok} review(s) approved."
        if skipped:
            msg += f" {skipped} skipped: no publishing consent."
            self.message_user(request, msg, level=messages.WARNING)
        else:
            self.message_user(request, msg)

    @admin.action(description="Reject selected reviews")
    def reject(self, request, queryset):
        n = queryset.update(status=Review.Status.REJECTED)
        self.message_user(request, f"{n} review(s) rejected.")


@admin.register(CallSlot)
class CallSlotAdmin(admin.ModelAdmin):
    list_display = ("consultant", "starts_at", "duration_minutes", "is_booked")
    list_filter = ("consultant", "is_booked")
    date_hierarchy = "starts_at"


@admin.register(CallBooking)
class CallBookingAdmin(admin.ModelAdmin):
    list_display = ("name", "whatsapp_number", "slot", "topic", "consent_followup", "created_at")
    search_fields = ("name", "whatsapp_number", "topic")
    readonly_fields = ("created_at",)
