from django.contrib import admin

from .models import FAQ, PolicyPage, SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(PolicyPage)
class PolicyPageAdmin(admin.ModelAdmin):
    list_display = ("slug", "updated_at")

    def has_add_permission(self, request):
        return PolicyPage.objects.count() < len(PolicyPage.Slug.choices)


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "is_approved", "order")
    list_editable = ("is_approved", "order")
    search_fields = ("question", "keywords", "answer")
