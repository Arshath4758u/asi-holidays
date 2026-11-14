import re
from xml.sax.saxutils import escape

from django.conf import settings
from django.db.models import F
from django.http import HttpResponse
from django.utils import timezone
from rest_framework import status
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from packages.models import Package

from .models import Offer, PageSEO, Unsubscribe


def _digits(value):
    return re.sub(r"\D", "", str(value or ""))


class PageSEOView(APIView):
    def get(self, request, slug):
        page = PageSEO.objects.filter(slug=slug, approved=True).first()
        if page is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response({"meta_title": page.meta_title, "meta_description": page.meta_description, "body": page.body})


class OfferListView(APIView):
    def get(self, request):
        today = timezone.localdate()
        offers = Offer.objects.filter(is_active=True)
        live = [o for o in offers if o.is_live(today)]
        return Response([{"title": o.title, "slug": o.slug, "summary": o.summary,
                          "discount_text": o.discount_text, "valid_until": o.valid_until} for o in live])


class OfferDetailView(APIView):
    def get(self, request, slug):
        offer = Offer.objects.filter(slug=slug).first()
        if offer is None or not offer.is_live():
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        Offer.objects.filter(pk=offer.pk).update(views=F("views") + 1)
        return Response({"title": offer.title, "summary": offer.summary, "discount_text": offer.discount_text,
                         "valid_until": offer.valid_until, "package": offer.package.slug if offer.package else None})


class UnsubscribeView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "unsubscribe"

    def post(self, request):
        number = _digits(request.data.get("whatsapp_number"))
        if 10 <= len(number) <= 13:
            Unsubscribe.objects.get_or_create(whatsapp_number=number)
        # Same answer whether or not the number was known, so nobody can probe the list.
        return Response({"ok": True, "message": "You will not receive broadcast messages from ASI Global Travel."})


def _base():
    return getattr(settings, "SITE_URL", "https://asiglobaltravel.com").rstrip("/")


def sitemap_xml(request):
    base = _base()
    urls = ["/", "/packages", "/about", "/contact", "/policies"]
    urls += [f"/packages/{slug}" for slug in Package.objects.filter(is_published=True).values_list("slug", flat=True)]
    body = "".join(f"  <url><loc>{escape(base + path)}</loc></url>\n" for path in urls)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")
    return HttpResponse(xml, content_type="application/xml")


def robots_txt(request):
    text = ("User-agent: *\n"
            "Disallow: /admin/\n"
            "Disallow: /api/\n"
            f"Sitemap: {_base()}/sitemap.xml\n")
    return HttpResponse(text, content_type="text/plain")
