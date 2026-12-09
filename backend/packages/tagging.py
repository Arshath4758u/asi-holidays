"""Category, mood and food tags for the catalogue tours.

These are starting values set from each destination. Staff can change them in the admin,
and the import command only sets them when the tour is created or re-imported.
"""

# Destination -> (category, moods, vegetarian, jain, halal, kids, seniors)
RULES = {
    "Maldives":            ("honeymoon", "relax,honeymoon", False, False, False, False, False),
    "Seychelles":          ("honeymoon", "relax,honeymoon", False, False, False, False, False),
    "Mauritius":           ("honeymoon", "relax,honeymoon", False, False, False, False, False),
    "Indonesia (Bali)":    ("honeymoon", "relax,honeymoon,culture", False, False, True, False, False),
    "Switzerland":         ("honeymoon", "honeymoon,adventure,culture", False, False, False, False, True),
    "Greece":              ("honeymoon", "honeymoon,relax,culture", False, False, False, False, False),
    "UK & France":         ("honeymoon", "honeymoon,culture", False, False, False, False, False),
    "Italy":               ("honeymoon", "honeymoon,culture", False, False, False, False, False),
    "Malaysia":            ("family", "family,relax,culture", True, False, True, True, False),
    "Singapore":           ("family", "family,culture", True, False, False, True, False),
    "Thailand":            ("family", "family,relax", False, False, False, True, False),
    "UAE":                 ("family", "family,culture", True, False, True, True, False),
    "Sri Lanka":           ("family", "family,culture,relax", True, False, False, True, True),
    "India":               ("family", "family,culture,relax", True, True, False, True, True),
    "Nepal":               ("holiday", "adventure,culture", True, False, False, False, False),
    "Kenya":               ("holiday", "adventure", False, False, False, False, False),
    "South Africa":        ("holiday", "adventure,culture", False, False, False, False, False),
    "Georgia":             ("holiday", "adventure,culture", False, False, False, False, False),
    "Kazakhstan":          ("holiday", "adventure,culture", False, False, False, False, False),
    "Australia":           ("holiday", "adventure,culture", False, False, False, False, False),
    "Japan":               ("holiday", "culture", False, False, False, False, False),
    "China":               ("holiday", "culture", False, False, False, False, False),
    "South Korea":         ("holiday", "culture", False, False, False, False, False),
    "Egypt":               ("holiday", "culture,adventure", False, False, True, False, False),
    "Turkey":              ("holiday", "culture", False, False, True, False, False),
    "Azerbaijan":          ("holiday", "culture", False, False, True, False, False),
    "Uzbekistan":          ("holiday", "culture", False, False, False, False, False),
    "Vietnam":             ("holiday", "relax,culture", False, False, False, False, False),
    "Oman":                ("holiday", "culture,relax", False, False, True, False, False),
    "Saudi Arabia":        ("holiday", "culture", False, False, True, False, True),
    "Czech Republic":      ("holiday", "culture", False, False, False, False, False),
    "Spain":               ("holiday", "culture", False, False, False, False, False),
    "Central Europe":      ("holiday", "culture", False, False, False, False, False),
    "Western Europe":      ("holiday", "culture", False, False, False, False, False),
    "Europe (Grand Tours)":("group", "culture,adventure", False, False, False, False, False),
    "USA & Canada":        ("group", "adventure,culture", False, False, False, False, False),
}


def tags_for(tour):
    """tour: a dict from catalogue.json. Returns the Package field values to set."""
    category, moods, veg, jain, halal, kids, seniors = RULES.get(
        tour["destination"], ("holiday", "culture", False, False, False, False, False))
    if tour["tour_type"] == "group":
        category = "group"
    return {
        "category": category,
        "moods": moods,
        "suits_vegetarian": veg,
        "suits_jain": jain,
        "suits_halal": halal,
        "suits_kids": kids,
        "suits_seniors": seniors,
    }
