// The 15 launch destinations for ASI Global Travel. Mirrors backend/packages/destinations.py.
// Durations are indicative. Itinerary, price, airfare and visa rules are confirmed before booking.
export const DEPARTURE_CITIES = "Trichy, Chennai, Bengaluru and Coimbatore";

export const GROUP_ORDER = [
  "Southeast Asia & Asia",
  "Middle East & nearby",
  "Cultural & experience tours",
  "Europe & long-haul",
];

export const DESTINATIONS = [
  { name: "Malaysia", group: "Southeast Asia & Asia", duration: "4N/5D", summary: "Affordable short international holiday; family and group packages." },
  { name: "Singapore", group: "Southeast Asia & Asia", duration: "4N/5D", summary: "City attractions; family and first-time outbound travellers." },
  { name: "Thailand", group: "Southeast Asia & Asia", duration: "4N/5D or 5N/6D", summary: "Beach, city and family holidays; varied price points." },
  { name: "Vietnam", group: "Southeast Asia & Asia", duration: "5N/6D or 6N/7D", summary: "Scenic and cultural group tours." },
  { name: "Bali", group: "Southeast Asia & Asia", duration: "5N/6D or 6N/7D", summary: "Leisure, couples and family holidays in Indonesia." },
  { name: "Sri Lanka", group: "Southeast Asia & Asia", duration: "4N/5D or 5N/6D", summary: "Short scenic, cultural and family tour." },
  { name: "Nepal", group: "Southeast Asia & Asia", duration: "4N/5D", summary: "Nature, culture and mountain experiences." },
  { name: "Dubai / UAE", group: "Middle East & nearby", duration: "4N/5D or 5N/6D", summary: "City experiences, family holidays and shopping." },
  { name: "Azerbaijan", group: "Middle East & nearby", duration: "4N/5D", summary: "Baku city break and culture-led holiday." },
  { name: "Turkey", group: "Middle East & nearby", duration: "6N/7D or 7N/8D", summary: "Istanbul and Cappadocia; a cultural experience." },
  { name: "Egypt", group: "Middle East & nearby", duration: "5N/6D or 6N/7D", summary: "History and iconic sightseeing." },
  { name: "Japan", group: "Cultural & experience tours", duration: "6N/7D or 7N/8D", summary: "Premium cultural and seasonal group tour." },
  { name: "Uzbekistan", group: "Cultural & experience tours", duration: "5N/6D", summary: "Silk Road heritage and cultural tour." },
  { name: "Georgia", group: "Cultural & experience tours", duration: "5N/6D", summary: "Scenic, culture and value-oriented tour." },
  { name: "Switzerland / Europe", group: "Europe & long-haul", duration: "7N/8D or 9N/10D", summary: "Premium Europe; curated itineraries (single or multi-country)." },
];

// Menu groups: each destination name, in the order shown in the menu.
export const DESTINATION_GROUPS = GROUP_ORDER.map((title) => ({
  title,
  items: DESTINATIONS.filter((d) => d.group === title).map((d) => d.name),
}));

// Turns a destination name into the anchor id used on the Destinations page, e.g. "Dubai / UAE" -> "dubai-uae".
export const slugOf = (name) =>
  name.toLowerCase().split("").map((c) => (/[a-z0-9]/.test(c) ? c : "-")).join("").replace(/-+/g, "-").replace(/^-|-$/g, "");
