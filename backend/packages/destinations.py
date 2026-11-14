"""The 15 launch destinations for ASI Global Travel (FIT and group tours).
Durations are indicative; itinerary, price, airfare and visa rules are confirmed before publishing."""

DEPARTURE_CITIES = "Trichy, Chennai, Bengaluru, Coimbatore"

GROUP_ORDER = [
    "Southeast Asia & Asia",
    "Middle East & nearby",
    "Cultural & experience tours",
    "Europe & long-haul",
]

DESTINATIONS = [
    {"name": "Malaysia", "group": "Southeast Asia & Asia", "duration": "4N/5D", "duration_days": 5,
     "summary": "Affordable short international holiday; family and group packages."},
    {"name": "Singapore", "group": "Southeast Asia & Asia", "duration": "4N/5D", "duration_days": 5,
     "summary": "City attractions; family and first-time outbound travellers."},
    {"name": "Thailand", "group": "Southeast Asia & Asia", "duration": "4N/5D or 5N/6D", "duration_days": 5,
     "summary": "Beach, city and family holidays; varied price points."},
    {"name": "Vietnam", "group": "Southeast Asia & Asia", "duration": "5N/6D or 6N/7D", "duration_days": 6,
     "summary": "Scenic and cultural group tours."},
    {"name": "Bali", "group": "Southeast Asia & Asia", "duration": "5N/6D or 6N/7D", "duration_days": 6,
     "summary": "Leisure, couples and family holidays in Indonesia."},
    {"name": "Sri Lanka", "group": "Southeast Asia & Asia", "duration": "4N/5D or 5N/6D", "duration_days": 5,
     "summary": "Short scenic, cultural and family tour."},
    {"name": "Nepal", "group": "Southeast Asia & Asia", "duration": "4N/5D", "duration_days": 5,
     "summary": "Nature, culture and mountain experiences."},
    {"name": "Dubai / UAE", "group": "Middle East & nearby", "duration": "4N/5D or 5N/6D", "duration_days": 5,
     "summary": "City experiences, family holidays and shopping."},
    {"name": "Azerbaijan", "group": "Middle East & nearby", "duration": "4N/5D", "duration_days": 5,
     "summary": "Baku city break and culture-led holiday."},
    {"name": "Turkey", "group": "Middle East & nearby", "duration": "6N/7D or 7N/8D", "duration_days": 7,
     "summary": "Istanbul and Cappadocia; a cultural experience."},
    {"name": "Egypt", "group": "Middle East & nearby", "duration": "5N/6D or 6N/7D", "duration_days": 6,
     "summary": "History and iconic sightseeing."},
    {"name": "Japan", "group": "Cultural & experience tours", "duration": "6N/7D or 7N/8D", "duration_days": 7,
     "summary": "Premium cultural and seasonal group tour."},
    {"name": "Uzbekistan", "group": "Cultural & experience tours", "duration": "5N/6D", "duration_days": 6,
     "summary": "Silk Road heritage and cultural tour."},
    {"name": "Georgia", "group": "Cultural & experience tours", "duration": "5N/6D", "duration_days": 6,
     "summary": "Scenic, culture and value-oriented tour."},
    {"name": "Switzerland / Europe", "group": "Europe & long-haul", "duration": "7N/8D or 9N/10D", "duration_days": 8,
     "summary": "Premium Europe; curated itineraries (single or multi-country)."},
]


def slugify_destination(name):
    return "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-").replace("--", "-")
