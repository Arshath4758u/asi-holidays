import { useState } from "react";
import { Link } from "react-router-dom";
import { getFinder } from "../api";
import { useDocumentTitle } from "../hooks";
import { packagePrice, toInr, useCurrency, useRates } from "../currency";
import { GROUP_ORDER, slugOf } from "../data/destinations";

const EMPTY = { q: "", group: "", min_days: "", max_days: "", tour_type: "", departure: "", budget: "" };
const DEPARTURES = ["Trichy", "Chennai", "Bengaluru", "Coimbatore"];

export default function DestinationFinder() {
  useDocumentTitle("Find your holiday", "Search by destination, length, trip type, departure city and budget.");
  const code = useCurrency();
  const rates = useRates();
  const [form, setForm] = useState(EMPTY);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });

  const onSubmit = async (e) => {
    e.preventDefault();
    setError("");
    const budgetInr = form.budget ? Math.round(toInr(Number(form.budget), code, rates)) : "";
    try {
      setResult(await getFinder({
        q: form.q.trim(),
        group: form.group,
        min_days: form.min_days,
        max_days: form.max_days,
        tour_type: form.tour_type,
        departure: form.departure,
        max_price: budgetInr,
      }));
    } catch {
      setResult(null);
      setError("Something went wrong. Please try again.");
    }
  };

  return (
    <section className="section">
      <div className="wrap">
        <h1 className="h2">Find your holiday</h1>
        <p className="lead-dark">Tell us what you are looking for. Leave anything blank to see more options.</p>

        <form className="side-card finder-form" onSubmit={onSubmit} aria-label="Find a holiday">
          <label className="wide">
            Destination, mood or interest
            <input value={form.q} onChange={set("q")} placeholder="e.g. beaches, culture, family" autoComplete="off" />
          </label>
          <label>
            Region
            <select value={form.group} onChange={set("group")}>
              <option value="">Any region</option>
              {GROUP_ORDER.map((g) => <option key={g} value={g}>{g}</option>)}
            </select>
          </label>
          <label>
            Shortest trip (days)
            <input type="number" min="1" max="60" value={form.min_days} onChange={set("min_days")} />
          </label>
          <label>
            Longest trip (days)
            <input type="number" min="1" max="60" value={form.max_days} onChange={set("max_days")} />
          </label>
          <label>
            Trip type
            <select value={form.tour_type} onChange={set("tour_type")}>
              <option value="">Any</option>
              <option value="fit">Independent (FIT)</option>
              <option value="group">Fixed group departure</option>
            </select>
          </label>
          <label>
            Leaving from
            <select value={form.departure} onChange={set("departure")}>
              <option value="">Any city</option>
              {DEPARTURES.map((c) => <option key={c} value={c}>{c}</option>)}
            </select>
          </label>
          <label className="wide">
            Budget per person ({code})
            <input type="number" min="0" inputMode="numeric" value={form.budget} onChange={set("budget")} placeholder="Leave blank for any budget" />
          </label>
          <button className="btn btn-gold" type="submit">Show options</button>
        </form>

        {error && <p className="err" role="alert">{error}</p>}

        {result && (
          <div className="finder-results">
            <h2 className="h3">Destinations ({result.destinations.length})</h2>
            <div className="grid">
              {result.destinations.map((d) => (
                <article className="card" key={d.slug}>
                  <div className="card-body">
                    <h3 className="h3"><Link className="link" to={`/destinations/${slugOf(d.name)}`}>{d.name}</Link></h3>
                    <p className="muted-light">{d.group}</p>
                    <p><strong>{d.duration}</strong> (indicative) · {d.summary}</p>
                  </div>
                </article>
              ))}
              {result.destinations.length === 0 && <p className="muted-light">No destinations match. Try fewer filters.</p>}
            </div>

            <h2 className="h3">Packages ({result.packages.length})</h2>
            <div className="grid">
              {result.packages.map((p) => (
                <article className="card" key={p.slug}>
                  <div className="card-body">
                    <h3 className="h3"><Link className="link" to={`/packages/${p.slug}`}>{p.title}</Link></h3>
                    <p>{p.duration_label || `${p.duration_days} days`} · {p.price_on_request ? "Price on request" : `from ${packagePrice(p, code, rates)} per person`}</p>
                    <p className="muted-light">{p.tour_type === "group" ? "Fixed group departure" : "Independent (FIT)"}{p.departure_cities && ` · Available from ${p.departure_cities}`}</p>
                  </div>
                </article>
              ))}
              {result.packages.length === 0 && <p className="muted-light">Packages are being published. Enquire on WhatsApp and we will send the options.</p>}
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
