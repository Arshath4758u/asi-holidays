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

// Active rates from the server (always includes INR).
export function useRates() {
  const [rates, setRates] = useState([]);
  useEffect(() => {
    getCurrencies().then(setRates).catch(() => setRates([]));
  }, []);
  return rates;
}

// Converts an INR amount to the chosen currency, e.g. "USD 540". Falls back to INR if no rate is set.
export function formatPrice(inrAmount, code, rates) {
  const amount = Number(inrAmount) || 0;
  const rate = (rates || []).find((r) => r.code === code);
  if (!rate || code === "INR") return `INR ${Math.round(amount).toLocaleString("en-IN")}`;
  return `${code} ${Math.round(amount * rate.per_inr).toLocaleString("en-US")}`;
}

// Converts an amount typed in the chosen currency back to INR (for searching).
export function toInr(amount, code, rates) {
  const rate = (rates || []).find((r) => r.code === code);
  if (!rate || code === "INR" || !rate.per_inr) return amount;
  return amount / rate.per_inr;
}
