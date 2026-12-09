import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { getEstimate, getPackages } from "../api";
import { formatAmount, useCurrency, useRates } from "../currency";
import { useDocumentTitle } from "../hooks";

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
  "October", "November", "December"];


export default function CostSimulator() {
  const code = useCurrency();
  const rates = useRates();
  const money = (n) => formatAmount(n, result?.currency || "INR", code, rates);
  useDocumentTitle("Trip cost estimate", "See an indicative price for your trip.");
  const [packages, setPackages] = useState([]);
  const [form, setForm] = useState({ slug: "", days: "", hotel: "standard", month: "", adults: 2, children: 0, single_rooms: 0 });
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    getPackages()
      .then((data) => setPackages(Array.isArray(data) ? data : data.results || []))
      .catch(() => setPackages([]));
  }, []);

  const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });

  const onSubmit = async (e) => {
    e.preventDefault();
    setError("");
    const body = {
      slug: form.slug,
      hotel: form.hotel,
      adults: Number(form.adults),
      children: Number(form.children),
      single_rooms: Number(form.single_rooms),
    };
    if (form.days) body.days = Number(form.days);
    if (form.month) body.month = Number(form.month);
    try {
      setResult(await getEstimate(body));
    } catch (ex) {
      setResult(null);
      setError(ex.data?.detail || Object.values(ex.data || {}).flat().join(" ") || "Please check your entries.");
    }
  };

  return (
    <section className="section">
      <div className="wrap narrow">
        <h1 className="h2">Trip cost estimate</h1>
        <p className="lead-dark">Change the days, hotel level and travellers to see an indicative price. A consultant confirms the final quote.</p>

        <div className="side-card">
          <form className="form" onSubmit={onSubmit}>
            <label>Package
              <select value={form.slug} onChange={set("slug")} required>
                <option value="">Choose a package</option>
                {packages.map((p) => <option key={p.slug} value={p.slug}>{p.title}</option>)}
              </select>
            </label>
            <div className="row3">
              <label>Days (optional)<input type="number" min="1" max="60" value={form.days} onChange={set("days")} placeholder="Package length" /></label>
              <label>Hotel
                <select value={form.hotel} onChange={set("hotel")}>
                  <option value="standard">Standard</option>
                  <option value="comfort">Comfort</option>
                  <option value="premium">Premium</option>
                </select>
              </label>
              <label>Month (optional)
                <select value={form.month} onChange={set("month")}>
                  <option value="">Any month</option>
                  {MONTHS.map((m, i) => <option key={m} value={i + 1}>{m}</option>)}
                </select>
              </label>
            </div>
            <div className="row3">
              <label>Adults<input type="number" min="0" max="50" value={form.adults} onChange={set("adults")} /></label>
              <label>Children<input type="number" min="0" max="50" value={form.children} onChange={set("children")} /></label>
              <label>Travellers in single rooms<input type="number" min="0" max="50" value={form.single_rooms} onChange={set("single_rooms")} /></label>
            </div>
            <button className="btn btn-gold" type="submit" disabled={!form.slug}>Estimate price</button>
          </form>
          {error && <p className="err">{error}</p>}
        </div>

        {result && (
          <div className="answer-box">
            <h2 className="h3">Estimated total: {money(result.total)}</h2>
            <ul>
              <li>Per adult: {money(result.per_adult)}</li>
              <li>Adults: {money(result.adult_total)}</li>
              {result.children > 0 && <li>Children: {money(result.child_total)}</li>}
              {result.single_supplement_total > 0 && <li>Single room supplement: {money(result.single_supplement_total)}</li>}
              {result.group_discount_amount > 0 && <li>Group discount ({result.group_discount_percent}%): -{money(result.group_discount_amount)}</li>}
            </ul>
            {result.note && <p className="muted-light">{result.note}</p>}
            <p className="muted-light">{result.disclaimer}</p>
            <p><Link className="link" to="/contact">Ask a consultant to confirm this price</Link></p>
          </div>
        )}
      </div>
    </section>
  );
}
