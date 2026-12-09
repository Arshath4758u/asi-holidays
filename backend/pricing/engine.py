"""Price estimates from PricingRule. Pure arithmetic, no guessing: every number comes from the rule."""
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

HOTEL_LEVELS = ("standard", "comfort", "premium")
DISCLAIMER = "This is an indicative price. A consultant confirms the final quote before booking."


def _round(value):
    return int(Decimal(value).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def _peak_months(rule):
    return {int(m) for m in (rule.peak_months or "").split(",") if m.strip().isdigit()}


def estimate(rule, package, adults=2, children=0, single_rooms=0, days=None, hotel="standard", month=None):
    if hotel not in HOTEL_LEVELS:
        raise ValueError("Choose standard, comfort or premium.")
    days = days or package.duration_days
    if not 1 <= days <= 60:
        raise ValueError("Days must be between 1 and 60.")
    if adults < 0 or children < 0 or adults + children < 1:
        raise ValueError("Enter at least one traveller.")
    if single_rooms > adults + children:
        raise ValueError("Single rooms cannot be more than travellers.")
    if month is not None and not 1 <= month <= 12:
        raise ValueError("Month must be between 1 and 12.")

    base = Decimal(package.price_from) + Decimal(rule.extra_day_rate) * (days - package.duration_days)
    hotel_mult = Decimal(getattr(rule, f"{hotel}_multiplier"))
    season_mult = Decimal(rule.peak_multiplier) if month and month in _peak_months(rule) else Decimal(1)
    per_adult = base * hotel_mult * season_mult

    travellers = adults + children
    adult_total = per_adult * adults
    child_total = per_adult * children * Decimal(rule.child_fare_percent) / Decimal(100)
    supplement = Decimal(rule.single_supplement) * single_rooms
    subtotal = adult_total + child_total + supplement

    discount_pct = Decimal(0)
    if rule.group_discount_from and travellers >= rule.group_discount_from:
        discount_pct = Decimal(rule.group_discount_percent)
    discount = subtotal * discount_pct / Decimal(100)
    total = subtotal - discount

    return {
        "package": package.slug,
        "currency": package.price_currency,
        "days": days,
        "hotel": hotel,
        "per_adult": _round(per_adult),
        "adults": adults,
        "children": children,
        "single_rooms": single_rooms,
        "adult_total": _round(adult_total),
        "child_total": _round(child_total),
        "single_supplement_total": _round(supplement),
        "group_discount_percent": float(discount_pct),
        "group_discount_amount": _round(discount),
        "total": _round(total),
        "configured": rule.configured,
        "note": "" if rule.configured else "Prices for this package are not yet confirmed. Indicative only.",
        "disclaimer": DISCLAIMER,
    }
