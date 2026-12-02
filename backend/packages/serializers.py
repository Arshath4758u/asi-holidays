from rest_framework import serializers

from .models import Package


def _lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


class PackageListSerializer(serializers.ModelSerializer):
    region_label = serializers.CharField(source="get_region_display", read_only=True)
    category_label = serializers.CharField(source="get_category_display", read_only=True)

    class Meta:
        model = Package
        fields = [
            "id", "title", "slug", "region", "region_label", "category", "category_label",
            "destination", "duration_days", "duration_label", "price_from", "price_currency", "price_on_request",
            "summary", "image", "is_featured",
            "tour_type", "departure_cities",
            "suits_vegetarian", "suits_jain", "suits_halal", "suits_kids", "suits_seniors",
        ]


class PackageDetailSerializer(PackageListSerializer):
    itinerary = serializers.SerializerMethodField()
    inclusions = serializers.SerializerMethodField()
    exclusions = serializers.SerializerMethodField()
    highlights = serializers.SerializerMethodField()
    notes = serializers.SerializerMethodField()

    class Meta(PackageListSerializer.Meta):
        fields = PackageListSerializer.Meta.fields + ["itinerary", "inclusions", "exclusions", "highlights", "notes"]

    def get_itinerary(self, obj):
        return _lines(obj.itinerary)

    def get_inclusions(self, obj):
        return _lines(obj.inclusions)

    def get_exclusions(self, obj):
        return _lines(obj.exclusions)

    def get_highlights(self, obj):
        return _lines(obj.highlights)

    def get_notes(self, obj):
        return _lines(obj.notes)
