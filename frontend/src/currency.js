import { useEffect, useState } from "react";
import { getCurrencies } from "./api";

// The visitor's chosen currency is remembered in this browser. Default is INR.
const KEY = "asi_currency";

export function getCurrencyCode() {
  try {
    return localStorage.getItem(KEY) || "INR";
  } catch {
    return "INR";
  }
}

export function setCurrencyCode(code) {
  try {
    localStorage.setItem(KEY, code);
  } catch {
    /* storage unavailable: the choice lasts for this page only */
  }
  window.dispatchEvent(new Event("currencychange"));
}

// Returns the chosen currency code and updates when it changes anywhere on the site.
export function useCurrency() {
  const [code, setCode] = useState(getCurrencyCode());
  useEffect(() => {
    const update = () => setCode(getCurrencyCode());
    window.addEventListener("currencychange", update);
    return () => window.removeEventListener("currencychange", update);
  }, []);
  return code;
}

// All currencies from the server, each with has_rate true or false.
export function useRates() {
  const [rates, setRates] = useState([]);
  useEffect(() => {
    getCurrencies().then(setRates).catch(() => setRates([]));
  }, []);
  return rates;
}

const rateFor = (code, rates) =>
  code === "INR" ? { code: "INR", per_inr: 1 } : (rates || []).find((r) => r.code === code && r.has_rate);

const fmt = (n, code) => Math.round(n).toLocaleString(code === "INR" ? "en-IN" : "en-US");

// Converts an amount from one currency to another, e.g. KWD 85 -> "USD 276".
// If either currency has no rate set, the original amount is shown unchanged.
export function formatAmount(amount, fromCode, toCode, rates) {
  const n = Number(amount) || 0;
  if (fromCode === toCode) return `${toCode} ${fmt(n, toCode)}`;
  const from = rateFor(fromCode, rates);
  const to = rateFor(toCode, rates);
  if (!from || !to) return `${fromCode} ${fmt(n, fromCode)}`;
  return `${toCode} ${fmt((n / from.per_inr) * to.per_inr, toCode)}`;
}

// Price of a package in the chosen currency. Tours priced "on request" show that instead.
export function packagePrice(pkg, toCode, rates) {
  if (pkg.price_on_request) return "Request a quote";
  const from = pkg.price_currency || "INR";
  const shown = formatAmount(pkg.price_from, from, toCode, rates);
  if (from === toCode || shown.startsWith(`${from} `)) return shown; // same currency, or no rate: show as stated
  return `${shown} (${formatAmount(pkg.price_from, from, from, rates)})`; // converted, original kept beside it
}

// Price from an INR amount (kept for older callers).
export function formatPrice(inrAmount, code, rates) {
  return formatAmount(inrAmount, "INR", code, rates);
}

// Converts an amount typed in the chosen currency back to INR (for searching).
export function toInr(amount, code, rates) {
  const rate = rateFor(code, rates);
  if (!rate || code === "INR") return amount;
  return amount / rate.per_inr;
}
