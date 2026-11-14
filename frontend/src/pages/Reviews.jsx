import { useEffect, useState } from "react";
import { getReviews, submitReview } from "../api";
import { useDocumentTitle } from "../hooks";

const EMPTY = { author_name: "", rating: 5, trip: "", text: "", consent_publish: false, website: "" };

function Stars({ value }) {
  return (
    <span className="stars" aria-label={`${value} out of 5`}>
      {"★".repeat(value)}{"☆".repeat(5 - value)}
    </span>
  );
}

export default function Reviews() {
  useDocumentTitle("Customer reviews", "What travellers say about trips planned with ASI Global Travel.");
  const [reviews, setReviews] = useState([]);
  const [form, setForm] = useState(EMPTY);
  const [state, setState] = useState({ status: "idle", errors: {}, message: "" });

  useEffect(() => {
    getReviews().then(setReviews).catch(() => {});
  }, []);

  const set = (k) => (e) => setForm({ ...form, [k]: e.target.type === "checkbox" ? e.target.checked : e.target.value });
  const err = (k) => state.errors[k] && <small className="err">{[].concat(state.errors[k]).join(" ")}</small>;

  const onSubmit = async (e) => {
    e.preventDefault();
    setState({ status: "sending", errors: {}, message: "" });
    try {
      const res = await submitReview({ ...form, rating: Number(form.rating) });
      setForm(EMPTY);
      setState({ status: "done", errors: {}, message: res.message });
    } catch (ex) {
      setState({ status: "error", errors: ex.data || {}, message: "" });
    }
  };

  return (
    <section className="section">
      <div className="wrap">
        <h1 className="h2">Customer reviews</h1>
        <p className="lead-dark">Reviews appear here after our team has checked them.</p>

        <div className="grid">
          {reviews.length === 0 && <p className="muted-light">No reviews published yet.</p>}
          {reviews.map((r, i) => (
            <article className="card" key={i}>
              <div className="card-body">
                <Stars value={r.rating} />
                <p>{r.text}</p>
                <p className="muted-light">
                  <strong>{r.author_name}</strong>{r.trip && ` · ${r.trip}`}{r.is_verified && " · Verified trip"}
                </p>
              </div>
            </article>
          ))}
        </div>

        <div className="side-card narrow">
          <h2 className="h3">Share your experience</h2>
          {state.message ? (
            <p>{state.message}</p>
          ) : (
            <form className="form" onSubmit={onSubmit}>
              <label>Your name<input value={form.author_name} onChange={set("author_name")} required />{err("author_name")}</label>
              <label>Rating
                <select value={form.rating} onChange={set("rating")}>
                  {[5, 4, 3, 2, 1].map((n) => <option key={n} value={n}>{n} stars</option>)}
                </select>
              </label>
              <label>Trip (optional)<input value={form.trip} onChange={set("trip")} placeholder="e.g. Kerala family trip" /></label>
              <label>Your review<textarea rows="4" value={form.text} onChange={set("text")} required />{err("text")}</label>
              <label className="check">
                <input type="checkbox" checked={form.consent_publish} onChange={set("consent_publish")} />
                I agree that ASI Global Travel may publish this review.
              </label>
              {err("consent_publish")}
              <input className="hp" tabIndex="-1" autoComplete="off" aria-hidden="true" value={form.website} onChange={set("website")} name="website" />
              <button className="btn btn-gold" type="submit" disabled={state.status === "sending"}>Send review</button>
              {state.status === "error" && !Object.keys(state.errors).length && <p className="err">Something went wrong. Please try again.</p>}
            </form>
          )}
        </div>
      </div>
    </section>
  );
}
