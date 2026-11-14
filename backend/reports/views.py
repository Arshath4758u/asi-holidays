from datetime import timedelta

from django.contrib.admin.views.decorators import staff_member_required
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.shortcuts import render
from django.utils import timezone

from enquiries.models import OPEN_STATUSES, Enquiry
from enquiries.permissions import can_see_all


def _bars(rows, label_key, value_key):
    biggest = max((r[value_key] for r in rows), default=0) or 1
    return [{**r, "pct": round(r[value_key] * 100 / biggest)} for r in rows]


@staff_member_required
def dashboard(request):
    if not can_see_all(request.user):
        raise PermissionDenied("Reports are for owners.")
    today = timezone.localdate()
    this_monday = today - timedelta(days=today.weekday())

    weeks = []
    for back in range(7, -1, -1):
        start = this_monday - timedelta(weeks=back)
        end = start + timedelta(days=6)
        weeks.append({
            "label": start.strftime("%d %b"),
            "count": Enquiry.objects.filter(created_at__date__gte=start, created_at__date__lte=end).count(),
        })

    funnel = [{"label": label, "count": Enquiry.objects.filter(status=value).count()}
              for value, label in Enquiry.Status.choices]
    destinations = [{"label": d["destination"], "count": d["n"]} for d in
                    Enquiry.objects.exclude(destination="").values("destination")
                    .annotate(n=Count("id")).order_by("-n")[:8]]

    total = Enquiry.objects.count()
    won = Enquiry.objects.filter(status=Enquiry.Status.WON).count()
    context = {
        "total": total,
        "last_30_days": Enquiry.objects.filter(created_at__date__gte=today - timedelta(days=30)).count(),
        "open_leads": Enquiry.objects.filter(status__in=OPEN_STATUSES).count(),
        "follow_ups_due": Enquiry.objects.filter(status__in=OPEN_STATUSES, next_follow_up__lte=today).count(),
        "conversion_percent": round(won * 100 / total) if total else 0,
        "weeks": _bars(weeks, "label", "count"),
        "funnel": _bars(funnel, "label", "count"),
        "destinations": _bars(destinations, "label", "count"),
        "title": "Reports",
    }
    return render(request, "reports/dashboard.html", context)
