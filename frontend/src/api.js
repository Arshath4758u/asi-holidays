const BASE = import.meta.env.VITE_API_URL || "/api";

async function request(path, options) {
  const res = await fetch(`${BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw Object.assign(new Error("Request failed"), { status: res.status, data });
  return data;
}

export const getPackages = (params = {}) => {
  const clean = Object.fromEntries(Object.entries(params).filter(([, v]) => v));
  const qs = new URLSearchParams(clean).toString();
  return request(`/packages/${qs ? `?${qs}` : ""}`);
};
export const getPackage = (slug) => request(`/packages/${slug}/`);
export const getSite = () => request("/site/");
export const getPolicies = () => request("/policies/");
export const submitEnquiry = (body) => request("/enquiries/", { method: "POST", body: JSON.stringify(body) });
export const trackWhatsAppClick = (body) =>
request("/whatsapp-click/", { method: "POST", body: JSON.stringify(body) }).catch(() => {});


// Phase 2
export const planTrip = (query) => request("/ai/plan/", { method: "POST", body: JSON.stringify({ query }) });
export const getQuiz = () => request("/quiz/");
export const quizResult = (answers) => request("/quiz/result/", { method: "POST", body: JSON.stringify({ answers }) });
export const createRoom = (body) => request("/rooms/", { method: "POST", body: JSON.stringify(body) });
export const getRoom = (code) => request(`/rooms/${code}/`);
export const voteRoom = (code, body) => request(`/rooms/${code}/vote/`, { method: "POST", body: JSON.stringify(body) });
export const submitQuoteCheck = (body) => request("/ai/quote-check/", { method: "POST", body: JSON.stringify(body) });

// Phase 3
export const smartSearch = (body) => request("/search/", { method: "POST", body: JSON.stringify(body) });
// Phase C / D / E (backend-only features, now used by pages)
export const getFaqAnswer = (question) => request("/faq/", { method: "POST", body: JSON.stringify({ question }) });
export const getReviews = () => request("/reviews/");
export const submitReview = (body) => request("/reviews/", { method: "POST", body: JSON.stringify(body) });
export const getConsultants = () => request("/consultants/");
export const getCallSlots = () => request("/call-slots/");
export const bookCall = (body) => request("/book-call/", { method: "POST", body: JSON.stringify(body) });
export const getSeoPage = (slug) => request(`/seo/${slug}/`);
export const getOffers = () => request("/offers/");
export const getOffer = (slug) => request(`/offers/${slug}/`);
export const unsubscribe = (whatsapp_number) =>
  request("/unsubscribe/", { method: "POST", body: JSON.stringify({ whatsapp_number }) });
export const getLeavePlan = (params) => {
  const clean = Object.fromEntries(Object.entries(params).filter(([, v]) => v !== "" && v != null));
  return request(`/leave-plan/?${new URLSearchParams(clean).toString()}`);
};

// Cost simulator (indicative prices from admin-set pricing rules)
export const getEstimate = (body) => request("/pricing/estimate/", { method: "POST", body: JSON.stringify(body) });

// International: currencies, destination pages and the mobile finder
export const getCurrencies = () => request("/currencies/");
export const getDestinations = () => request("/destinations/");
export const getDestination = (slug) => request(`/destinations/${slug}/`);
export const getFinder = (params) => {
  const clean = Object.fromEntries(Object.entries(params).filter(([, v]) => v !== "" && v != null));
  return request(`/finder/?${new URLSearchParams(clean).toString()}`);
};
