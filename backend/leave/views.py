from django.utils import timezone
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .planner import UnsupportedCountry, plan


class LeavePlanView(APIView):
    """GET or POST with: year (optional), country (default IN), state (optional), leave_days (0-60)."""

    def get(self, request):
        return self._respond(request.query_params)

    def post(self, request):
        return self._respond(request.data)

    def _respond(self, data):
        this_year = timezone.localdate().year
        try:
            year = int(data.get("year") or this_year)
            leave_days = int(data.get("leave_days", 0))
        except (TypeError, ValueError):
            return Response({"detail": "year and leave_days must be numbers."}, status=status.HTTP_400_BAD_REQUEST)
        if not this_year <= year <= this_year + 2:
            return Response({"year": [f"Choose a year from {this_year} to {this_year + 2}."]},
                            status=status.HTTP_400_BAD_REQUEST)
        if not 0 <= leave_days <= 60:
            return Response({"leave_days": ["Enter between 0 and 60 leave days."]},
                            status=status.HTTP_400_BAD_REQUEST)
        country = str(data.get("country") or "IN").strip()[:2]
        state = str(data.get("state") or "").strip().upper()[:5] or None
        try:
            return Response(plan(year, leave_days, country, state))
        except UnsupportedCountry as exc:
            return Response({"country": [str(exc)]}, status=status.HTTP_400_BAD_REQUEST)
