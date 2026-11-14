import re

from django.db import IntegrityError, transaction
from django.utils import timezone
from rest_framework import status
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from packages.models import Package

from .models import CallBooking, CallSlot, Consultant, Review


def _digits(value):
    return re.sub(r"\D", "", str(value or ""))


def _is_yes(value):
    return str(value).lower() in ("true", "1", "on", "yes")


class ConsultantListView(APIView):
    def get(self, request):
        data = [
            {"name": c.name, "role": c.role, "languages": c.languages, "bio": c.bio, "photo_url": c.photo_url}
            for c in Consultant.objects.filter(show_on_site=True)
        ]
        return Response(data)


class ReviewListCreateView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "review"

    def get(self, request):
        reviews = Review.objects.filter(status=Review.Status.APPROVED, consent_publish=True)[:50]
        return Response([
            {"author_name": r.author_name, "rating": r.rating, "text": r.text, "trip": r.trip,
             "is_verified": r.is_verified, "date": r.created_at.date().isoformat()}
            for r in reviews
        ])

    def post(self, request):
        if request.data.get("website"):  # honeypot: pretend success for bots
            return Response({"ok": True}, status=status.HTTP_201_CREATED)
        name = str(request.data.get("author_name", ""))[:120].strip()
        text = str(request.data.get("text", ""))[:1000].strip()
        errors = {}
        if len(name) < 2:
            errors["author_name"] = ["Please enter your name."]
        try:
            rating = int(request.data.get("rating"))
        except (TypeError, ValueError):
            rating = 0
        if not 1 <= rating <= 5:
            errors["rating"] = ["Choose a rating from 1 to 5."]
        if len(text) < 10:
            errors["text"] = ["Please write a few words about your trip."]
        if not _is_yes(request.data.get("consent_publish")):
            errors["consent_publish"] = ["Please agree before we publish your review."]
        if errors:
            return Response(errors, status=status.HTTP_400_BAD_REQUEST)
        package = Package.objects.filter(slug=request.data.get("package_slug", ""), is_published=True).first()
        Review.objects.create(author_name=name, rating=rating, text=text,
                              trip=str(request.data.get("trip", ""))[:120], package=package,
                              consent_publish=True)
        # Reviews are never published automatically. Staff approve each one first.
        return Response({"ok": True, "message": "Thank you. We check every review before it appears."},
                        status=status.HTTP_201_CREATED)


class SlotListView(APIView):
    def get(self, request):
        slots = CallSlot.objects.filter(is_booked=False, starts_at__gte=timezone.now(),
                                        consultant__show_on_site=True).select_related("consultant")
        consultant = request.query_params.get("consultant")
        if consultant and consultant.isdigit():
            slots = slots.filter(consultant_id=int(consultant))
        return Response([
            {"id": s.pk, "consultant": s.consultant.name, "starts_at": s.starts_at.isoformat(),
             "duration_minutes": s.duration_minutes}
            for s in slots[:60]
        ])


class BookCallView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "call_book"

    def post(self, request):
        if request.data.get("website"):  # honeypot
            return Response({"ok": True}, status=status.HTTP_201_CREATED)
        try:
            slot_id = int(request.data.get("slot_id"))
        except (TypeError, ValueError):
            return Response({"slot_id": ["Choose a time slot."]}, status=status.HTTP_400_BAD_REQUEST)
        name = str(request.data.get("name", ""))[:120].strip()
        number = _digits(request.data.get("whatsapp_number"))
        errors = {}
        if len(name) < 2:
            errors["name"] = ["Please enter your name."]
        if not 10 <= len(number) <= 13:
            errors["whatsapp_number"] = ["Enter a valid WhatsApp number."]
        if not _is_yes(request.data.get("consent_followup")):
            errors["consent_followup"] = ["Please agree to be contacted about this call."]
        if errors:
            return Response(errors, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():
            slot = (CallSlot.objects.select_for_update()
                    .filter(pk=slot_id, consultant__show_on_site=True).first())
            if slot is None:
                return Response({"slot_id": ["That slot is not available."]}, status=status.HTTP_404_NOT_FOUND)
            if slot.is_booked or slot.starts_at < timezone.now():
                return Response({"slot_id": ["Sorry, that slot has just been taken. Please choose another."]},
                                status=status.HTTP_409_CONFLICT)
            try:
                CallBooking.objects.create(slot=slot, name=name, whatsapp_number=number,
                                           topic=str(request.data.get("topic", ""))[:200],
                                           consent_followup=True)
            except IntegrityError:  # a booking for this slot already exists
                return Response({"slot_id": ["Sorry, that slot has just been taken."]}, status=status.HTTP_409_CONFLICT)
            slot.is_booked = True
            slot.save(update_fields=["is_booked"])
        return Response({"ok": True, "message": "Call booked. We will confirm on WhatsApp."},
                        status=status.HTTP_201_CREATED)
