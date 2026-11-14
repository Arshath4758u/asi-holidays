from django.core.management.base import BaseCommand
from django.utils import timezone

from enquiries.models import OPEN_STATUSES, Enquiry


class Command(BaseCommand):
    help = "List open enquiries whose follow-up date has arrived."

    def handle(self, *args, **options):
        today = timezone.localdate()
        due = list(
            Enquiry.objects.filter(status__in=OPEN_STATUSES, next_follow_up__lte=today)
            .select_related("assigned_to").order_by("next_follow_up")
        )
        if not due:
            self.stdout.write("No follow-ups due.")
            return
        for e in due:
            owner = e.assigned_to.get_username() if e.assigned_to else "UNASSIGNED"
            self.stdout.write(f"{e.next_follow_up}  [{owner}]  {e.name}  {e.whatsapp_number}  {e.get_status_display()}")
        self.stdout.write(f"{len(due)} follow-up(s) due.")
