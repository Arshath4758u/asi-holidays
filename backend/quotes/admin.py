from django.contrib import admin, messages
from django.http import HttpResponse

from enquiries.models import Enquiry
from enquiries.permissions import scoped

from .models import Quote
from .pdf import build_quote_pdf


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ("title", "enquiry", "price_per_person", "travellers", "total_display", "valid_until", "created_at")
    search_fields = ("title", "enquiry__name")
    readonly_fields = ("created_at", "total_display")
    actions = ["download_pdf"]

    def get_queryset(self, request):
        return scoped(super().get_queryset(request), request.user, lookup="enquiry__assigned_to")

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "enquiry":
            kwargs["queryset"] = scoped(Enquiry.objects.all(), request.user)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    @admin.display(description="Total (INR)")
    def total_display(self, obj):
        return f"{int(obj.total):,}" if obj.pk else "-"

    @admin.action(description="Download selected quote as PDF")
    def download_pdf(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(request, "Select exactly one quote to download.", level=messages.WARNING)
            return None
        quote = queryset.select_related("enquiry").get()
        response = HttpResponse(build_quote_pdf(quote), content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="asi-quote-{quote.pk}.pdf"'
        return response
