import re

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from packages.destinations import DEPARTURE_CITIES, DESTINATIONS
from packages.models import Package

from .facts import FACTS
from .models import CurrencyRate, DestinationGuide


def dest_slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def _guides():
    return {g.name: g for g in DestinationGuide.objects.filter(is_published=True)}


def _or_pending(value):
    return value if value else "To be confirmed"


def _summary(d, guide):
    return {
        "name": d["name"],
        "slug": dest_slug(d["name"]),
        "group": d["group"],
        "duration": d["duration"],
        "duration_days": d["duration_days"],
        "summary": d["summary"],
        "departure_cities": DEPARTURE_CITIES,
        "best_time": _or_pending(guide.best_time if guide else ""),
    }


def _package(p):
    return {
        "slug": p.slug,
        "title": p.title,
        "duration_days": p.duration_days,
        "duration_label": p.duration_label,
        "price_from": int(p.price_from),
        "price_currency": p.price_currency,
        "price_on_request": p.price_on_request,
        "summary": p.summary,
        "tour_type": p.tour_type,
        "departure_cities": p.departure_cities,
    }


def _int(value):
    try:
        return int(value) if value not in (None, "") else None
    except (TypeError, ValueError):
        return None


class CurrencyListView(APIView):
    """All supported currencies. A currency converts prices only when it is active and has a rate."""

    def get(self, request):
        rows = [{"code": "INR", "name": "Indian Rupee", "per_inr": 1, "has_rate": True, "rate_date": None}]
        for r in CurrencyRate.objects.all():
            has_rate = bool(r.is_active and r.per_inr and r.per_inr > 0)
            rows.append({
                "code": r.code,
                "name": r.name,
                "per_inr": float(r.per_inr),
                "has_rate": has_rate,
                "rate_date": r.rate_date.isoformat() if has_rate else None,
            })
        return Response(rows)


class DestinationListView(APIView):
    def get(self, request):
        guides = _guides()
        return Response([_summary(d, guides.get(d["name"])) for d in DESTINATIONS])


class DestinationDetailView(APIView):
    def get(self, request, slug):
        d = next((x for x in DESTINATIONS if dest_slug(x["name"]) == slug), None)
        if d is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        guide = _guides().get(d["name"])
        best, zone, currency, language = FACTS.get(d["name"], ("", "", "", ""))
        data = _summary(d, guide)
        if not data["best_time"] or data["best_time"] == "To be confirmed":
            data["best_time"] = guide.best_time if guide and guide.best_time else (best or "To be confirmed")
        data.update({
            "overview": (guide.overview if guide and guide.overview else d["summary"]),
            "time_zone": (guide.time_zone if guide and guide.time_zone else (zone or "To be confirmed")),
            "currency_note": (guide.currency_note if guide and guide.currency_note else (currency or "To be confirmed")),
            "language": (guide.language if guide and guide.language else (language or "To be confirmed")),
            "visa_note": (guide.visa_note if guide and guide.visa_note
                          else "Visa requirements are confirmed before you book."),
        })
        packages = Package.objects.filter(is_published=True, destination=d["name"]).order_by("price_from")
        data["packages"] = [_package(p) for p in packages]
        return Response(data)


class FinderView(APIView):
    """Query params (all optional): q, group, min_days, max_days, tour_type, departure, max_price (INR)."""

    def get(self, request):
        p = request.query_params
        q = str(p.get("q", ""))[:80].strip().lower()
        group = str(p.get("group", ""))[:60]
        min_days, max_days = _int(p.get("min_days")), _int(p.get("max_days"))
        tour_type = str(p.get("tour_type", ""))[:10]
        departure = str(p.get("departure", ""))[:40].strip().lower()
        max_price = _int(p.get("max_price"))

        guides = _guides()
        matched = []
        for d in DESTINATIONS:
            text = f"{d['name']} {d['group']} {d['summary']}".lower()
            if q and q not in text:
                continue
            if group and d["group"] != group:
                continue
            if min_days and d["duration_days"] < min_days:
                continue
            if max_days and d["duration_days"] > max_days:
                continue
            matched.append(d)

        packages = Package.objects.filter(is_published=True, destination__in=[d["name"] for d in matched])
        if tour_type in ("fit", "group"):
            packages = packages.filter(tour_type=tour_type)
        if departure:
            packages = packages.filter(departure_cities__icontains=departure)
        if max_price:
            packages = packages.filter(price_from__lte=max_price)
        if min_days:
            packages = packages.filter(duration_days__gte=min_days)
        if max_days:
            packages = packages.filter(duration_days__lte=max_days)

        return Response({
            "destinations": [_summary(d, guides.get(d["name"])) for d in matched],
            "packages": [_package(x) for x in packages.order_by("price_from")[:60]],
        })
