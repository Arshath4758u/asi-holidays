from rest_framework import status
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from packages.models import Package

from .engine import estimate
from .models import PricingRule


def _int(data, key, default=0):
    try:
        return int(data.get(key, default) or default)
    except (TypeError, ValueError):
        raise ValueError(f"{key} must be a whole number.")


def _package_and_rule(slug):
    package = Package.objects.filter(slug=slug, is_published=True).first()
    if package is None:
        return None, None
    rule, _ = PricingRule.objects.get_or_create(package=package)
    return package, rule


class EstimateView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "estimate"

    def post(self, request):
        package, rule = _package_and_rule(str(request.data.get("slug", "")))
        if package is None:
            return Response({"slug": ["Choose a package."]}, status=status.HTTP_404_NOT_FOUND)
        try:
            result = estimate(
                rule, package,
                adults=_int(request.data, "adults", 2),
                children=_int(request.data, "children", 0),
                single_rooms=_int(request.data, "single_rooms", 0),
                days=_int(request.data, "days", package.duration_days) or None,
                hotel=str(request.data.get("hotel", "standard")),
                month=_int(request.data, "month", 0) or None,
            )
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(result)


class GroupQuoteView(APIView):
    """Staff only. Takes a traveller list and returns the breakdown for a group quote.
    Body: {slug, days?, hotel?, month?, travellers: [{"type": "adult"|"child", "single": true|false}, ...]}"""
    permission_classes = [IsAdminUser]

    def post(self, request):
        package, rule = _package_and_rule(str(request.data.get("slug", "")))
        if package is None:
            return Response({"slug": ["Choose a package."]}, status=status.HTTP_404_NOT_FOUND)
        travellers = request.data.get("travellers") or []
        if not isinstance(travellers, list) or not 1 <= len(travellers) <= 200:
            return Response({"travellers": ["Send between 1 and 200 travellers."]}, status=status.HTTP_400_BAD_REQUEST)
        adults = children = singles = 0
        for t in travellers:
            if not isinstance(t, dict):
                return Response({"travellers": ["Each traveller needs a type and single flag."]},
                                status=status.HTTP_400_BAD_REQUEST)
            if t.get("type") == "child":
                children += 1
            else:
                adults += 1
            if t.get("single") is True:
                singles += 1
        try:
            result = estimate(
                rule, package, adults=adults, children=children, single_rooms=singles,
                days=_int(request.data, "days", package.duration_days) or None,
                hotel=str(request.data.get("hotel", "standard")),
                month=_int(request.data, "month", 0) or None,
            )
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        result["travellers_count"] = len(travellers)
        return Response(result)
