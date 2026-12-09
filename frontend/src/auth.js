import { useEffect, useState } from "react";

// Customer sign-in. The token is kept in this browser until the customer signs out.
const KEY = "asi_token";
const BASE = "/api";

export const getToken = () => {
  try {
    return localStorage.getItem(KEY) || "";
  } catch {
    return "";
  }
};

const setToken = (t) => {
  try {
    localStorage.setItem(KEY, t);
  } catch {
    /* storage unavailable: signed in for this page only */
  }
  window.dispatchEvent(new Event("authchange"));
};

const clearToken = () => {
  try {
    localStorage.removeItem(KEY);
  } catch {
    /* nothing to clear */
  }
  window.dispatchEvent(new Event("authchange"));
};

async function call(path, { method = "GET", body } = {}) {
  const headers = { "Content-Type": "application/json" };
  const t = getToken();
  if (t) headers.Authorization = `Token ${t}`;
  const res = await fetch(BASE + path, { method, headers, body: body ? JSON.stringify(body) : undefined });
  const data = res.status === 204 ? null : await res.json().catch(() => null);
  if (!res.ok) {
    const err = new Error("request failed");
    err.status = res.status;
    err.data = data;
    throw err;
  }
  return data;
}

export async function signUp(name, email, password) {
  const data = await call("/account/register/", { method: "POST", body: { name, email, password } });
  setToken(data.token);
  return data.user;
}

export async function signIn(email, password) {
  const data = await call("/account/login/", { method: "POST", body: { email, password } });
  setToken(data.token);
  return data.user;
}

export async function signOut() {
  try {
    await call("/account/logout/", { method: "POST" });
  } finally {
    clearToken();
  }
}

export const getMe = () => call("/account/me/");
export const getSavedTrips = () => call("/account/saved/");
export const saveTrip = (slug) => call("/account/saved/", { method: "POST", body: { slug } });
export const unsaveTrip = (slug) => call(`/account/saved/${slug}/`, { method: "DELETE" });

// True when a customer is signed in in this browser. Updates when signing in or out anywhere on the site.
export function useSignedIn() {
  const [on, setOn] = useState(!!getToken());
  useEffect(() => {
    const update = () => setOn(!!getToken());
    window.addEventListener("authchange", update);
    return () => window.removeEventListener("authchange", update);
  }, []);
  return on;
}
