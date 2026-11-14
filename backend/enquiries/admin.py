from datetime import timedelta
from urllib.parse import urlencode

from django.contrib import admin, messages
from django.contrib.auth import get_user_model
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html

from ai.models import ReplyDraft

from .models import OPEN_STATUSES, Enquiry, WhatsAppClick
from .permissions import can_see_all, scoped

SCORE_COLOURS = {"hot": "#b3261e", "warm": "#b26a00", "cold": "#4a5a8a"}


class ReplyDraftInline(admin.StackedInline):
    model = ReplyDraft
    extra = 0
    can_delete = False
    fields = ("status", "body", "ai_original", "open_link")
    readonly_fields = ("ai_original", "open_link")

    @admin.display(description="Send")
    def open_link(self, obj):
        if obj.pk and obj.status != ReplyDraft.Status.REJECTED:
            return format_html('<a href="{}" target="_blank" rel="noopener">Open in WhatsApp</a>', obj.whatsapp_url)
        return "-"


class FollowUpFilter(admin.SimpleListFilter):
    title = "follow-up"
    parameter_name = "follow_up"

    def lookups(self, request, model_admin):
        return [("due", "Due now"), ("upcoming", "Scheduled"), ("none", "No date set")]

    def queryset(self, request, queryset):
        today = timezone.localdate()
        open_leads = queryset.filter(status__in=OPEN_STATUSES)
        if self.value() == "due":
            return open_leads.filter(next_follow_up__lte=today)
        if self.value() == "upcoming":
            return open_leads.filter(next_follow_up__gt=today)
        if self.value() == "none":
            return open_leads.filter(next_follow_up__isnull=True)
        return queryset


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "chat", "destination", "travel", "travellers", "budget", "score",
                    "status", "assigned_to", "follow_up", "created_at")
    list_editable = ("status", "assigned_to")
    list_filter = ("status", "lead_score", "assigned_to", "package", "source", FollowUpFilter)
    search_fields = ("name", "whatsapp_number", "email", "destination")
    date_hierarchy = "created_at"
    readonly_fields = ("created_at", "ai_summary", "language", "status_changed_at")
    inlines = [ReplyDraftInline]
    actions = ["assign_to_me", "schedule_follow_up", "mark_contacted", "mark_quoted",
               "mark_won", "mark_lost", "start_quote"]

    # --- staff only see their own leads; owners see all ---
    def get_queryset(self, request):
        return scoped(super().get_queryset(request), request.user)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "assigned_to" and not can_see_all(request.user):
            kwargs["queryset"] = get_user_model().objects.filter(pk=request.user.pk)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    @admin.display(description="WhatsApp")
    def chat(self, obj):
        number = obj.whatsapp_number
        if len(number) == 10:  # Indian number without country code
            number = "91" + number
        return format_html('<a href="https://wa.me/{}" target="_blank" rel="noopener">{}</a>', number, obj.whatsapp_number)

    @admin.display(description="Travel")
    def travel(self, obj):
        return obj.departure_date or obj.travel_month or "-"

    @admin.display(description="Lead", ordering="lead_score")
    def score(self, obj):
        if not obj.lead_score:
            return "-"
        return format_html('<b style="color:{}">{}</b>', SCORE_COLOURS.get(obj.lead_score, "#000"), obj.get_lead_score_display())

    @admin.display(description="Follow-up", ordering="next_follow_up")
    def follow_up(self, obj):
        if not obj.next_follow_up or obj.status not in OPEN_STATUSES:
            return "-"
        if obj.follow_up_due:
            return format_html('<b style="color:#b3261e">Due {}</b>', obj.next_follow_up)
        return obj.next_follow_up

    # --- status actions (save() records the time of each change) ---
    def _set_status(self, request, queryset, status, label):
        count = 0
        for enquiry in queryset:
            enquiry.status = status
            enquiry.save()
            count += 1
        self.message_user(request, f"{count} enquiries marked {label}.")

    @admin.action(description="Mark as contacted")
    def mark_contacted(self, request, queryset):
        self._set_status(request, queryset, Enquiry.Status.CONTACTED, "contacted")

    @admin.action(description="Mark as quote sent")
    def mark_quoted(self, request, queryset):
        self._set_status(request, queryset, Enquiry.Status.QUOTED, "quote sent")

    @admin.action(description="Mark as booked")
    def mark_won(self, request, queryset):
        self._set_status(request, queryset, Enquiry.Status.WON, "booked")

    @admin.action(description="Mark as lost")
    def mark_lost(self, request, queryset):
        self._set_status(request, queryset, Enquiry.Status.LOST, "lost")

    # --- assignment and follow-up ---
    @admin.action(description="Assign selected to me")
    def assign_to_me(self, request, queryset):
        n = queryset.update(assigned_to=request.user)
        self.message_user(request, f"{n} enquiries assigned to you.")

    @admin.action(description="Set follow-up date to 2 days from today")
    def schedule_follow_up(self, request, queryset):
        date = timezone.localdate() + timedelta(days=2)
        n = queryset.update(next_follow_up=date)
        self.message_user(request, f"{n} enquiries will be followed up on {date}.")

    @admin.action(description="Start a quote for the selected enquiry")
    def start_quote(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(request, "Select exactly one enquiry to start a quote.", level=messages.WARNING)
            return None
        enquiry = queryset.select_related("package").get()
        params = {"enquiry": enquiry.pk, "travellers": enquiry.travellers}
        if enquiry.package:
            params.update({
                "title": enquiry.package.title,
                "price_per_person": int(enquiry.package.price_from),
                "inclusions": enquiry.package.inclusions,
                "exclusions": enquiry.package.exclusions,
            })
        return HttpResponseRedirect(reverse("admin:quotes_quote_add") + "?" + urlencode(params))


@admin.register(WhatsAppClick)
class WhatsAppClickAdmin(admin.ModelAdmin):
    list_display = ("created_at", "package", "page")
    list_filter = ("package",)
