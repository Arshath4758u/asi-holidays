from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from content.models import SiteSettings

NAVY = colors.HexColor("#0a1a44")
GOLD = colors.HexColor("#f2a51a")


def _lines(text):
    return [line.strip() for line in (text or "").splitlines() if line.strip()]


def build_quote_pdf(quote):
    """Return the PDF bytes for one quote. Money is written as 'INR' because the
    built-in PDF fonts do not include the rupee symbol."""
    site = SiteSettings.load()
    styles = getSampleStyleSheet()
    body = styles["BodyText"]
    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=16 * mm, bottomMargin=16 * mm, title=f"ASI Global Travel quote {quote.pk}")
    story = [
        Paragraph('<font color="#0a1a44" size="20"><b>ASI Global Travel</b></font>', body),
        Paragraph("Indicative quote", styles["Heading3"]),
        Spacer(1, 6),
        Paragraph(f"<b>Prepared for:</b> {escape(quote.enquiry.name)}", body),
        Spacer(1, 10),
    ]

    amount = lambda value: f"INR {int(value):,}"  # noqa: E731
    rows = [
        ["Trip", Paragraph(escape(quote.title), body)],
        ["Price per person", amount(quote.price_per_person)],
        ["Travellers", str(quote.travellers)],
        ["Total", amount(quote.total)],
    ]
    table = Table(rows, colWidths=[55 * mm, 110 * mm])
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#e4dcc8")),
        ("BACKGROUND", (0, -1), (-1, -1), GOLD),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story += [table, Spacer(1, 12)]

    for heading, text in (("Included", quote.inclusions), ("Not included", quote.exclusions)):
        items = _lines(text)
        if items:
            story.append(Paragraph(f"<b>{heading}</b>", body))
            story += [Paragraph("&bull; " + escape(item), body) for item in items]
            story.append(Spacer(1, 8))

    if quote.notes:
        story += [Paragraph("<b>Notes</b>", body), Paragraph(escape(quote.notes).replace("\n", "<br/>"), body), Spacer(1, 8)]

    validity = f"Valid until {quote.valid_until:%d %b %Y}." if quote.valid_until else "Subject to availability."
    story.append(Paragraph(f"{validity} This is an indicative quote and is confirmed by a consultant before booking.", body))
    story.append(Spacer(1, 14))

    contact = " | ".join(p for p in [site.phone_display, site.email, site.address] if p)
    if contact:
        story.append(Paragraph(f"<font color='#55608a'>{escape(contact)}</font>", body))

    doc.build(story)
    return buf.getvalue()
