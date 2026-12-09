"""General travel facts per destination. Used when staff have not written a destination guide yet.
These are general, widely known details. Check them before publishing, and override them in the
destination guides admin whenever needed. Visa information is never filled in here.

(best time to visit, time zone, currency, languages)
"""

FACTS = {
    "UAE": ("October to April", "GMT+4", "UAE Dirham (AED)", "Arabic, English"),
    "Georgia": ("April to June, September to October", "GMT+4", "Georgian Lari (GEL)", "Georgian, Russian, English"),
    "Azerbaijan": ("April to June, September to November", "GMT+4", "Azerbaijani Manat (AZN)", "Azerbaijani, Russian, English"),
    "Egypt": ("October to April", "GMT+2", "Egyptian Pound (EGP)", "Arabic, English"),
    "Turkey": ("April to June, September to November", "GMT+3", "Turkish Lira (TRY)", "Turkish, English"),
    "India": ("October to March", "GMT+5:30", "Indian Rupee (INR)", "Hindi, English and regional languages"),
    "Malaysia": ("December to April", "GMT+8", "Malaysian Ringgit (MYR)", "Malay, English"),
    "Singapore": ("Year-round", "GMT+8", "Singapore Dollar (SGD)", "English, Malay, Mandarin, Tamil"),
    "Thailand": ("November to February", "GMT+7", "Thai Baht (THB)", "Thai, English"),
    "Indonesia (Bali)": ("April to October", "GMT+8", "Indonesian Rupiah (IDR)", "Indonesian, English"),
    "Vietnam": ("February to April, September to November", "GMT+7", "Vietnamese Dong (VND)", "Vietnamese, English"),
    "Sri Lanka": ("December to March", "GMT+5:30", "Sri Lankan Rupee (LKR)", "Sinhala, Tamil, English"),
    "Maldives": ("November to April", "GMT+5", "Maldivian Rufiyaa (MVR)", "Dhivehi, English"),
    "Mauritius": ("May to December", "GMT+4", "Mauritian Rupee (MUR)", "English, French, Creole"),
    "Seychelles": ("April to May, October to November", "GMT+4", "Seychellois Rupee (SCR)", "English, French, Creole"),
    "Oman": ("October to April", "GMT+4", "Omani Rial (OMR)", "Arabic, English"),
    "Saudi Arabia": ("October to March", "GMT+3", "Saudi Riyal (SAR)", "Arabic"),
    "Kenya": ("June to October, January to February", "GMT+3", "Kenyan Shilling (KES)", "English, Swahili"),
    "South Africa": ("May to September", "GMT+2", "South African Rand (ZAR)", "English and other official languages"),
    "Nepal": ("October to November, March to May", "GMT+5:45", "Nepalese Rupee (NPR)", "Nepali, English"),
    "Kazakhstan": ("April to June, September to October", "GMT+5", "Kazakhstani Tenge (KZT)", "Kazakh, Russian"),
    "Uzbekistan": ("April to May, September to October", "GMT+5", "Uzbekistani Som (UZS)", "Uzbek, Russian"),
    "Australia": ("September to November, March to May", "GMT+8 to GMT+11", "Australian Dollar (AUD)", "English"),
    "China": ("April to June, September to October", "GMT+8", "Chinese Yuan (CNY)", "Mandarin"),
    "Japan": ("March to May, October to November", "GMT+9", "Japanese Yen (JPY)", "Japanese"),
    "South Korea": ("April to June, September to November", "GMT+9", "South Korean Won (KRW)", "Korean"),
    "Europe (Grand Tours)": ("April to October", "GMT+1 to GMT+2", "Euro (EUR) and other currencies", "Local languages, English"),
    "Western Europe": ("April to October", "GMT+1 to GMT+2", "Euro (EUR)", "French, Dutch, German, English"),
    "Central Europe": ("April to October", "GMT+1 to GMT+2", "Euro (EUR), Czech Koruna, Hungarian Forint", "Local languages, English"),
    "UK & France": ("April to September", "GMT (UK), GMT+1 (France)", "Pound Sterling (GBP), Euro (EUR)", "English, French"),
    "USA & Canada": ("April to June, September to October", "GMT-5 to GMT-8", "US Dollar (USD), Canadian Dollar (CAD)", "English, French (Canada)"),
    "Czech Republic": ("April to June, September to October", "GMT+1", "Czech Koruna (CZK)", "Czech, English"),
    "Italy": ("April to June, September to October", "GMT+1", "Euro (EUR)", "Italian"),
    "Greece": ("April to June, September to October", "GMT+2", "Euro (EUR)", "Greek, English"),
    "Spain": ("April to June, September to October", "GMT+1", "Euro (EUR)", "Spanish"),
    "Switzerland": ("June to September (hiking), December to March (snow)", "GMT+1", "Swiss Franc (CHF)", "German, French, Italian, English"),
}
