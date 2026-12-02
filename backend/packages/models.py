from django.db import models


class Package(models.Model):
    class Region(models.TextChoices):
        INDIA = "india", "India"
        INTERNATIONAL = "international", "International"

    class Category(models.TextChoices):
        HOLIDAY = "holiday", "General holiday"
        HONEYMOON = "honeymoon", "Honeymoon"
        FAMILY = "family", "Family"
        GROUP = "group", "Group tour"
        CORPORATE = "corporate", "Corporate travel"
        CUSTOM = "custom", "Customised itinerary"

    class TourType(models.TextChoices):
        FIT = "fit", "FIT (independent travellers)"
        GROUP = "group", "Fixed group departure"

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    region = models.CharField(max_length=15, choices=Region.choices, default=Region.INDIA)
    category = models.CharField(max_length=20, choices=Category.choices, default=Category.HOLIDAY, help_text="Trip type")
    destination = models.CharField(max_length=120)
    tour_type = models.CharField(max_length=10, choices=TourType.choices, default=TourType.FIT)
    departure_cities = models.CharField(max_length=200, blank=True,
                                        help_text="Comma separated, e.g. Trichy, Chennai, Bengaluru, Coimbatore")
    duration_days = models.PositiveSmallIntegerField()
    price_from = models.DecimalField(max_digits=10, decimal_places=0, help_text="Per person, in price_currency")
    price_currency = models.CharField(max_length=3, default="INR", help_text="Currency of price_from, e.g. KWD or INR")
    price_on_request = models.BooleanField(default=False, help_text="Show Request a Quote instead of a price")
    duration_label = models.CharField(max_length=40, blank=True, help_text="e.g. 4 Days / 3 Nights")
    highlights = models.TextField(blank=True, help_text="One highlight per line")
    notes = models.TextField(blank=True, help_text="Important notes, one per line")
    summary = models.TextField(help_text="One-line highlight shown on cards")
    itinerary = models.TextField(blank=True, help_text="Day-wise plan, one day per line")
    inclusions = models.TextField(blank=True, help_text="One item per line")
    exclusions = models.TextField(blank=True, help_text="One item per line")
    image = models.ImageField(upload_to="packages/", blank=True)
    moods = models.CharField(max_length=80, blank=True, help_text="Comma separated, for the mood quiz: relax, adventure, family, culture")
    # Filters shown on the Packages page
    suits_vegetarian = models.BooleanField("Vegetarian food available", default=False)
    suits_jain = models.BooleanField("Jain food available", default=False)
    suits_halal = models.BooleanField("Halal food available", default=False)
    suits_kids = models.BooleanField("Good for kids", default=False)
    suits_seniors = models.BooleanField("Good for seniors", default=False)

    is_published = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False, help_text="Shown under Popular packages on the home page")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_featured", "-created_at"]

    def __str__(self):
        return self.title
