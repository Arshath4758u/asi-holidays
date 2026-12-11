from django.db import migrations, models

TERMS = """TERMS & CONDITIONS

Hotel Rate Fluctuations: Hotel rates may vary at any time of the year due to several factors, including holiday weekends, conventions, festivals, special events, blackout dates, weather conditions, and seasonal demand.

Package Pricing: The quoted price is on a per-person basis, based on twin-sharing accommodation, and is subject to availability at the time of booking.

Hotel Changes & Peak Periods: Any hotel changes or travel during peak periods will involve additional costs.

Alternative Arrangements: Travel Club Holidays reserves the right to provide alternative hotel accommodation and transfers of an equivalent or higher standard, subject to availability.

Wi-Fi: Wi-Fi availability is at the discretion of the hotel. If additional charges apply, the guest must pay directly to the hotel.

Hotel Incidentals: Guests may be required to provide a credit card or cash deposit at the hotel towards incidental expenses. No charges will be levied unless guests use services not included in the package. Any incidental expenses must be settled directly by the guest with the hotel.

Unused Services: No refunds, either in part or in full, will be provided for any unused services included in the package, such as ground transportation, meals, accommodation or sightseeing tours.

Governing Law & Jurisdiction: Any complaints, disputes or claims arising from this package or the services provided by Travel Club Holidays shall be handled in accordance with the applicable laws of the State of Kuwait and shall be subject to the jurisdiction of the competent courts of Kuwait.

TRAVEL CLUB HOLIDAYS"""


def terms_only(apps, schema_editor):
    PolicyPage = apps.get_model("content", "PolicyPage")
    PolicyPage.objects.update_or_create(slug="terms", defaults={"body": TERMS})
    PolicyPage.objects.exclude(slug="terms").delete()


class Migration(migrations.Migration):
    dependencies = [("content", "0003_faq")]
    operations = [
        migrations.AlterField(
            model_name="policypage",
            name="slug",
            field=models.CharField(choices=[("terms", "Terms and conditions")], max_length=20, unique=True),
        ),
        migrations.RunPython(terms_only, migrations.RunPython.noop),
    ]