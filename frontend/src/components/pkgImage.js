import { slugOf } from "../data/destinations";

// Photo for each package, matched to its own city. Add a file named like the first entry
// (for example public/destinations/kerala.jpg) and it is used automatically.
// If a file is missing the next one in the list is used, and last of all the destination photo.
const PACKAGE_PHOTOS = {
  "tour-1-discover-dubai-arabian-experiences": ["/destinations/uae.jpg"],
  "tour-2-uae-highlights-dubai-abu-dhabi": ["/destinations/uae-2.jpg"],
  "tour-8-incredible-india-the-kerala-experience": ["/destinations/kerala.jpg", "/destinations/india-4.jpg"],
  "tour-11-malaysia-wonders-kuala-lumpur-genting-highlands": ["/destinations/malaysia-4.jpg"],
  "tour-10-malaysia-singapore-delights": ["/destinations/singapore-2.jpg"],
  "tour-13-thailand-wonders-phuket-pattaya-bangkok": ["/destinations/thailand-2.jpg"],
  "tour-18-sri-lanka-best-of-the-island": ["/destinations/sri-lanka-6.jpg"],
  "tour-20-sri-lanka-maldives-two-islands-one-escape": ["/destinations/maldives-5.jpg"],
  "tour-24b-grand-kenya": ["/destinations/kenya-3.jpg"],
  "tour-26-south-africa-delights": ["/destinations/south-africa-5.jpg"],
  "tour-30-the-best-of-china": ["/destinations/china-2.jpg"],
  "tour-31-discover-china": ["/destinations/china-5.jpg"],
  "tour-34-european-grand-tour": ["/destinations/europe-grand-tours-3.jpg"],
  "tour-38-european-splendours": ["/destinations/europe-grand-tours-2.jpg"],
  "tour-36-central-europe-wonders": ["/destinations/central-europe-6.jpg"],
  "tour-37-central-europe-delights": ["/destinations/central-europe-5.jpg"],
  "tour-44-greek-island-escape": ["/destinations/greece-5.jpg"],
};

const photoList = (pkg) => {
  const dest = pkg.destination ? [`/destinations/${slugOf(pkg.destination)}.jpg`] : [];
  return [...(PACKAGE_PHOTOS[pkg.slug] || []), ...dest];
};

// A package's own uploaded photo wins. Otherwise its city photo, then its destination's photo.
export const packageImage = (pkg) => pkg.image || photoList(pkg)[0] || "";

// Use as onError on the <img>: moves to the next photo in the list when one is missing.
export const photoFallback = (e, pkg) => {
  const el = e.currentTarget;
  const list = [pkg.image, ...photoList(pkg)].filter(Boolean);
  const next = list[list.indexOf(el.getAttribute("src")) + 1];
  if (next) el.src = next;
  else el.onerror = null;
};
