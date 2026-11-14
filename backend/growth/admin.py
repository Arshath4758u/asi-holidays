from django.contrib import admin, messages
from django.utils.text import slugify

from packages.models import Package

from .models import Offer, PageSEO, Unsubscribe
from .seo import generate


@admin.register(PageSEO)
class PageSEOAdmin(admin.ModelAdmin):
    list_display = ("slug", "package", "meta_title", "approved", "approved_at", "updated_at")
    list_filter = ("approved",)
    search_fields = ("slug", "meta_title", "body")
    readonly_fields = ("approved_at", "updated_at")
    actions = ["generate_draft", "approve", "unapprove"]

    @admin.action(description="Generate draft text for selected pages (from package details)")
    def generate_draft(self, request, queryset):
        ai_count = plain_count = skipped = 0
        for page in queryset.select_related("package"):
            if page.package is None:
                skipped += 1
                continue
            draft, used_ai = generate(page.package)
            page.meta_title = draft["meta_title"]
            page.meta_description = draft["meta_description"]
            page.body = draft["body"]
            page.approved = False  # a new draft always needs approval
            page.save()
            ai_count += used_ai
            plain_count += not used_ai
        msg = f"Drafts written: {ai_count} with AI, {plain_count} from package details. Review and approve each one."
        if skipped:
            msg += f" {skipped} skipped (no package linked)."
        self.message_user(request, msg, level=messages.WARNING if skipped else messages.SUCCESS)

    @admin.action(description="Approve selected pages (publish their text)")
    def approve(self, request, queryset):
        for page in queryset:
            page.approved = True
            page.save()
        self.message_user(request, f"{queryset.count()} page(s) approved.")

    @admin.action(description="Unpublish selected pages")
    def unapprove(self, request, queryset):
        n = queryset.update(approved=False, approved_at=None)
        self.message_user(request, f"{n} page(s) unpublished.")


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ("title", "campaign", "package", "valid_from", "valid_until", "is_active", "is_live_now", "views")
    list_filter = ("is_active", "campaign")
    search_fields = ("title", "campaign", "summary")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("views",)

    @admin.display(boolean=True, description="Live now")
    def is_live_now(self, obj):
        return obj.is_live()


@admin.register(Unsubscribe)
class UnsubscribeAdmin(admin.ModelAdmin):
    list_display = ("whatsapp_number", "created_at")
    search_fields = ("whatsapp_number",)
