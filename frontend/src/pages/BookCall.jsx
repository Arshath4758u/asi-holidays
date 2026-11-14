import { useEffect, useState } from "react";
import { bookCall, getCallSlots } from "../api";
import { useDocumentTitle } from "../hooks";

const EMPTY = { slot_id: "", name: "", whatsapp_number: "", topic: "", consent_followup: false, website: "" };

function when(iso) {
  return new Date(iso).toLocaleString("en-IN", { weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
}

export default function BookCall() {
  useDocumentTitle("Book a call", "Choose a time to speak with a consultant.");
  const [slots, setSlots] = useState(null);
  const [form, setForm] = useState(EMPTY);
  const [state, setState] = useState({ status: "idle", errors: {}, message: "" });

  const load = () => getCallSlots().then(setSlots).catch(() => setSlots([]));
  useEffect(() => {
    load();
  }, []);

  const set = (k) => (e) => setForm({ ...form, [k]: e.target.type === "checkbox" ? e.target.checked : e.target.value });
  const err = (k) => state.errors[k] && <small className="err">{[].concat(state.errors[k]).join(" ")}</small>;

  const byConsultant = {};
  (slots || []).forEach((s) => {
    if (!byConsultant[s.consultant]) byConsultant[s.consultant] = [];
    byConsultant[s.consultant].push(s);
  });

  const onSubmit = async (e) => {
    e.preventDefault();
    setState({ status: "sending", errors: {}, message: "" });
    try {
      const res = await bookCall({ ...form, slot_id: Number(form.slot_id) });
      setForm(EMPTY);
      setState({ status: "done", errors: {}, message: res.message });
      load();
    } catch (ex) {
      setState({ status: "error", errors: ex.data || {}, message: "" });
      if (ex.status === 409) load();
    }
  };

  return (
    <section className="section">
      <div className="wrap narrow">
        <h1 className="h2">Book a call</h1>
        <p className="lead-dark">Pick a time that suits you. Each slot can be booked once.</p>

        <div className="side-card">
          <h2 className="h3">Available times</h2>
          {slots === null && <p className="muted-light">Loading times...</p>}
          {slots && slots.length === 0 && <p className="muted-light">No times are open right now. Please check back soon.</p>}
          {Object.keys(byConsultant).map((name) => (
            <div className="slot-group" key={name}>
              <h3 className="h3">{name}</h3>
              <div className="slot-list">
                {byConsultant[name].map((s) => (
                  <label className="slot-option" key={s.id}>
                    <input type="radio" name="slot" value={s.id} checked={String(form.slot_id) === String(s.id)} onChange={set("slot_id")} />
                    {when(s.starts_at)} ({s.duration_minutes} min)
                  </label>
                ))}
              </div>
            </div>
          ))}
          {err("slot_id")}
        </div>

        <div className="side-card">
          {state.message ? (
            <p>{state.message}</p>
          ) : (
            <form className="form" onSubmit={onSubmit}>
              <label>Your name<input value={form.name} onChange={set("name")} required />{err("name")}</label>
              <label>WhatsApp number<input inputMode="tel" value={form.whatsapp_number} onChange={set("whatsapp_number")} placeholder="+91" required />{err("whatsapp_number")}</label>
              <label>What would you like to talk about? (optional)<input value={form.topic} onChange={set("topic")} placeholder="e.g. Family trip to Kerala" /></label>
              <label className="check">
                <input type="checkbox" checked={form.consent_followup} onChange={set("consent_followup")} />
                I agree to be contacted on WhatsApp about this call.
              </label>
              {err("consent_followup")}
              <input className="hp" tabIndex="-1" autoComplete="off" aria-hidden="true" value={form.website} onChange={set("website")} name="website" />
              <button className="btn btn-gold" type="submit" disabled={!form.slot_id || state.status === "sending"}>Book this time</button>
              {state.status === "error" && !Object.keys(state.errors).length && <p className="err">Something went wrong. Please try again.</p>}
            </form>
          )}
        </div>
      </div>
    </section>
  );
}
