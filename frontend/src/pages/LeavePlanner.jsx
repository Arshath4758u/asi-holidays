import { useState } from "react";
import { getLeavePlan } from "../api";
import { useDocumentTitle } from "../hooks";

const thisYear = new Date().getFullYear();

function fmt(iso) {
  return new Date(iso + "T00:00:00").toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" });
}

function Break({ item }) {
  return (
    <article className="card">
      <div className="card-body">
        <h3 className="h3">{fmt(item.start)} to {fmt(item.end)}</h3>
        <p><strong>{item.days_off} days off</strong> · {item.leave_days_needed} leave day{item.leave_days_needed === 1 ? "" : "s"}</p>
        {item.public_holidays.length > 0 && <p className="muted-light">{item.public_holidays.join(", ")}</p>}
      </div>
    </article>
  );
}

export default function LeavePlanner() {
  useDocumentTitle("Plan a long weekend", "Find the best breaks for the leave days you have.");
  const [form, setForm] = useState({ leave_days: 3, year: thisYear, country: "IN", state: "" });
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });

  const onSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      setResult(await getLeavePlan({ ...form, leave_days: Number(form.leave_days), year: Number(form.year) }));
    } catch (ex) {
      setResult(null);
      setError(Object.values(ex.data || {}).flat().join(" ") || "Please check your entries.");
    }
  };

  return (
    <section className="section">
      <div className="wrap">
        <h1 className="h2">Plan a long weekend</h1>
        <p className="lead-dark">Enter the leave days you can take. We check every month of the year and show the longest breaks you can make, counting weekends and public holidays, with the holidays named for each break.</p>

        <div className="side-card narrow">
          <form className="form" onSubmit={onSubmit}>
            <div className="row3">
              <label>Leave days you have<input type="number" min="0" max="60" value={form.leave_days} onChange={set("leave_days")} required /></label>
              <label>Year
                <select value={form.year} onChange={set("year")}>
                  {[thisYear, thisYear + 1, thisYear + 2].map((y) => <option key={y} value={y}>{y}</option>)}
                </select>
              </label>
              <label>State (optional)<input value={form.state} onChange={set("state")} placeholder="e.g. TN, KL" maxLength={5} /></label>
            </div>
            <button className="btn btn-gold" type="submit">Find breaks</button>
          </form>
          {error && <p className="err">{error}</p>}
        </div>

        {result && (
          <>
            <h2 className="h3">Best breaks for {result.leave_days_available} leave days</h2>
            <div className="grid">
              {result.suggestions.length === 0 && <p className="muted-light">No breaks fit that many leave days. Try a few more.</p>}
              {result.suggestions.map((s) => <Break key={s.start} item={s} />)}
            </div>
            <h2 className="h3">Long weekends that need no leave</h2>
            <div className="grid">
              {result.long_weekends.length === 0 && <p className="muted-light">No long weekends in this year for this calendar.</p>}
              {result.long_weekends.map((w) => <Break key={w.start} item={w} />)}
            </div>
          </>
        )}
      </div>
    </section>
  );
}
