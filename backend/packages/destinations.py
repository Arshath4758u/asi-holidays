"""Launch catalogue for ASI Global Travel: 47 tours, grouped into destinations.
Data lives in packages/data/catalogue.json. Prices are in KD unless the tour says Request a Quote."""

DEPARTURE_CITIES = "Chennai, Delhi, Kolkata, Bengaluru, Hyderabad"

GROUP_ORDER = ["India", "Middle East & Gulf", "Europe & Caucasus", "Asia & Pacific", "Africa & Indian Ocean", "Americas"]

DESTINATIONS = [
    {"name": "UAE", "group": "Middle East & Gulf", "duration": "4 Days / 3 Nights", "duration_days": 4, "summary": "Explore Dubai’s iconic landmarks, vibrant souks, spectacular skyline and golden desert. Enjoy a memorable holiday featuring city sightseeing, a traditional dhow"},
    {"name": "Georgia", "group": "Europe & Caucasus", "duration": "5 Days / 4 Nights", "duration_days": 5, "summary": "5 Days / 4 Nights | Tbilisi – Mtskheta – Gori – Gudauri – Kazbegi"},
    {"name": "Azerbaijan", "group": "Europe & Caucasus", "duration": "4 Days / 3 Nights", "duration_days": 4, "summary": "Explore Azerbaijan with its vibrant capital, scenic mountain landscapes, historic landmarks, cultural attractions, and exciting shopping experiences. Discover t"},
    {"name": "Egypt", "group": "Africa & Indian Ocean", "duration": "7 Days / 6 Nights", "duration_days": 7, "summary": "Discover the timeless wonders of Egypt, from the legendary Pyramids of Giza and the treasures of Cairo to a memorable Nile dinner cruise and the beautiful Red S"},
    {"name": "Turkey", "group": "Europe & Caucasus", "duration": "8 Days / 7 Nights", "duration_days": 8, "summary": "Discover Turkey’s History, Culture & Natural Wonders with Travel Club Holidays"},
    {"name": "India", "group": "India", "duration": "6 Days / 5 Nights", "duration_days": 6, "summary": "Discover India’s rich heritage, magnificent Mughal architecture, and royal culture on an unforgettable journey through Delhi, Agra, and Jaipur."},
    {"name": "Malaysia", "group": "Asia & Pacific", "duration": "5 Days / 4 Nights", "duration_days": 5, "summary": "5 Days / 4 Nights | 2 Nights Kuala Lumpur – 2 Nights Langkawi"},
    {"name": "Thailand", "group": "Asia & Pacific", "duration": "5 Days / 4 Nights", "duration_days": 5, "summary": "Experience the best of Thailand with a delightful combination of Pattaya’s tropical beaches and Bangkok’s cultural attractions. Enjoy the spectacular Alcazar Sh"},
    {"name": "Saudi Arabia", "group": "Middle East & Gulf", "duration": "Duration on request", "duration_days": 0, "summary": "Experience a spiritually fulfilling Umrah journey with comfortable accommodation in Makkah and Madinah, daily breakfast and essential airport transfers. Customi"},
    {"name": "Indonesia (Bali)", "group": "Asia & Pacific", "duration": "Duration on request", "duration_days": 0, "summary": "Experience the beauty of Bali, from its stunning beaches and dramatic cliffs to its lush rice terraces, volcanic landscapes, and iconic temples. This sample 7-d"},
    {"name": "Vietnam", "group": "Asia & Pacific", "duration": "9 Days / 8 Nights", "duration_days": 9, "summary": "Explore Hanoi's historic landmarks and vibrant Old Quarter."},
    {"name": "Singapore", "group": "Asia & Pacific", "duration": "5 Days / 4 Nights", "duration_days": 5, "summary": "Experience the best of Singapore with a memorable holiday combining city sightseeing, thrilling attractions and exciting island experiences."},
    {"name": "Sri Lanka", "group": "Asia & Pacific", "duration": "6 Days / 5 Nights", "duration_days": 6, "summary": "Discover the charm of Sri Lanka, an island blessed with lush landscapes, cultural heritage, golden beaches and vibrant cities. From the elephants of Pinnawala a"},
    {"name": "Maldives", "group": "Asia & Pacific", "duration": "4 Days / 3 Nights", "duration_days": 4, "summary": "Escape to the breathtaking Maldives, where turquoise waters, pristine white-sand beaches and luxurious island resorts create the perfect setting for a relaxing "},
    {"name": "Mauritius", "group": "Africa & Indian Ocean", "duration": "5 Days / 4 Nights", "duration_days": 5, "summary": "Discover the tropical beauty of Mauritius, an island of turquoise lagoons, lush landscapes, scenic viewpoints and beautiful beaches. Explore the vibrant capital"},
    {"name": "Seychelles", "group": "Africa & Indian Ocean", "duration": "4 Days / 3 Nights", "duration_days": 4, "summary": "Escape to the tropical paradise of Seychelles! Enjoy pristine beaches, turquoise waters, and a relaxing island stay in Mahé. This short getaway is perfect for c"},
    {"name": "Oman", "group": "Middle East & Gulf", "duration": "6 Days / 5 Nights", "duration_days": 6, "summary": "OMAN – KHAREEF SEASON ESCAPE ( Check Availability & Get Quote)"},
    {"name": "Kenya", "group": "Africa & Indian Ocean", "duration": "7 Days / 6 Nights", "duration_days": 7, "summary": "7 Days / 6 Nights | Nairobi – Mt. Kenya – Aberdares – Lake Naivasha – Masai Mara"},
    {"name": "South Africa", "group": "Africa & Indian Ocean", "duration": "6 Days / 5 Nights", "duration_days": 6, "summary": "Discover the beauty of South Africa on this memorable journey through Cape Town and the Garden Route. Enjoy spectacular views from Table Mountain, explore the s"},
    {"name": "Nepal", "group": "Asia & Pacific", "duration": "6 Days / 5 Nights", "duration_days": 6, "summary": "Discover the charm of ancient temples, breathtaking mountain scenery, peaceful lakes, and Nepalese culture."},
    {"name": "Kazakhstan", "group": "Asia & Pacific", "duration": "5 Days / 4 Nights", "duration_days": 5, "summary": "Experience the charm of Almaty, Kazakhstan's vibrant cultural and commercial capital. Discover beautiful city landmarks, enjoy spectacular mountain scenery, rid"},
    {"name": "Uzbekistan", "group": "Asia & Pacific", "duration": "6 Days / 5 Nights", "duration_days": 6, "summary": "Journey through ancient cities, magnificent architecture and the timeless beauty of the Silk Road."},
    {"name": "Australia", "group": "Asia & Pacific", "duration": "15 Days / 14 Nights", "duration_days": 15, "summary": "Experience Australia's iconic cities, spectacular coastlines, thrilling theme parks and unforgettable natural wonders."},
    {"name": "China", "group": "Asia & Pacific", "duration": "6 Days / 5 Nights", "duration_days": 6, "summary": "Discover the wonders of China – from ancient imperial landmarks to spectacular modern cityscapes."},
    {"name": "Japan", "group": "Asia & Pacific", "duration": "7 Days / 6 Nights", "duration_days": 7, "summary": "Discover Japan's perfect blend of modern city life, ancient traditions, scenic landscapes and unforgettable experiences."},
    {"name": "South Korea", "group": "Asia & Pacific", "duration": "7 Days / 6 Nights", "duration_days": 7, "summary": "Discover the charm of South Korea – from royal palaces and traditional villages to vibrant shopping streets, modern city attractions and beautiful coastal lands"},
    {"name": "Europe (Grand Tours)", "group": "Europe & Caucasus", "duration": "12 Days / 11 Nights", "duration_days": 12, "summary": "Three Countries. Iconic Cities. Majestic Alps. One Unforgettable European Journey."},
    {"name": "Western Europe", "group": "Europe & Caucasus", "duration": "12 Days / 11 Nights", "duration_days": 12, "summary": "Explore Europe's Iconic Cities, Alpine Wonders & Timeless Heritage at Your Own Pace."},
    {"name": "Central Europe", "group": "Europe & Caucasus", "duration": "9 Days / 8 Nights", "duration_days": 9, "summary": "Discover Historic Capitals, Imperial Grandeur & Beautiful European Landscapes."},
    {"name": "UK & France", "group": "Europe & Caucasus", "duration": "7 Days / 6 Nights", "duration_days": 7, "summary": "Discover the timeless charm of Paris and the vibrant energy of London in one memorable European getaway. From the magnificent Eiffel Tower and romantic Seine Ri"},
    {"name": "USA & Canada", "group": "Americas", "duration": "14 Days / 13 Nights", "duration_days": 14, "summary": "Explore the best of North America on an unforgettable holiday through vibrant cities, spectacular natural attractions and scenic coastal landscapes. From the fa"},
    {"name": "Czech Republic", "group": "Europe & Caucasus", "duration": "4 Days / 3 Nights", "duration_days": 4, "summary": "Discover the timeless charm of Prague, one of Europe's most beautiful historic cities. Explore its magnificent architecture, picturesque Old Town, iconic Charle"},
    {"name": "Italy", "group": "Europe & Caucasus", "duration": "8 Days / 7 Nights", "duration_days": 8, "summary": "Rome – Assisi – Siena – Florence – Bologna – Padua – Venice – Montepulciano"},
    {"name": "Greece", "group": "Europe & Caucasus", "duration": "8 Days / 7 Nights", "duration_days": 8, "summary": "Discover the magic of Greece with an unforgettable island-hopping holiday. Explore the historic wonders of Athens, experience the vibrant atmosphere of Mykonos "},
    {"name": "Spain", "group": "Europe & Caucasus", "duration": "9 Days / 8 Nights", "duration_days": 9, "summary": "Barcelona – Zaragoza – Madrid – Mérida – Seville – Córdoba – Granada"},
    {"name": "Switzerland", "group": "Europe & Caucasus", "duration": "7 Days / 6 Nights", "duration_days": 7, "summary": "Zurich – Lucerne – Mount Titlis – Interlaken – Jungfrau Region"},
]


def slugify_destination(name):
    return "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-").replace("--", "-")
