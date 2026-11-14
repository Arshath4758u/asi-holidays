from datetime import datetime, timedelta

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from trust.models import CallSlot, Consultant


class Command(BaseCommand):
    help = "Create bookable call slots for a consultant, from tomorrow onward. Existing slots are kept."

    def add_arguments(self, parser):
        parser.add_argument("consultant_id", type=int)
        parser.add_argument("--days", type=int, default=14)
        parser.add_argument("--start", default="10:00", help="Daily start, HH:MM (site time zone)")
        parser.add_argument("--end", default="18:00", help="Daily end, HH:MM (site time zone)")
        parser.add_argument("--every", type=int, default=30, help="Slot length in minutes")

    def handle(self, *args, **opts):
        try:
            consultant = Consultant.objects.get(pk=opts["consultant_id"])
        except Consultant.DoesNotExist:
            raise CommandError("No consultant with that id.")
        start = datetime.strptime(opts["start"], "%H:%M").time()
        end = datetime.strptime(opts["end"], "%H:%M").time()
        every = timedelta(minutes=opts["every"])
        tz = timezone.get_current_timezone()
        today = timezone.localdate()
        created = 0
        for offset in range(1, opts["days"] + 1):
            day = today + timedelta(days=offset)
            cursor = datetime.combine(day, start)
            limit = datetime.combine(day, end)
            while cursor + every <= limit:
                _, made = CallSlot.objects.get_or_create(
                    consultant=consultant, starts_at=timezone.make_aware(cursor, tz),
                    defaults={"duration_minutes": opts["every"]},
                )
                created += int(made)
                cursor += every
        self.stdout.write(f"{created} slot(s) created for {consultant}.")
