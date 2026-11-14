import { useState } from "react";
import { unsubscribe } from "../api";
import { useDocumentTitle } from "../hooks";

export default function Unsubscribe() {
  useDocumentTitle("Stop messages", "Stop receiving broadcast messages from ASI Global Travel.");
  const [number, setNumber] = useState("");
  const [message, setMessage] = useState("");

  const onSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await unsubscribe(number);
      setMessage(res.message);
    } catch {
      setMessage("Something went wrong. Please try again.");
    }
  };

  return (
    <section className="section">
      <div className="wrap narrow">
        <h1 className="h2">Stop messages</h1>
        <div className="side-card">
          {message ? <p>{message}</p> : (
            <form className="form" onSubmit={onSubmit}>
              <label>WhatsApp number<input inputMode="tel" value={number} onChange={(e) => setNumber(e.target.value)} placeholder="+91" required /></label>
              <button className="btn btn-navy" type="submit">Stop messages</button>
            </form>
          )}
        </div>
      </div>
    </section>
  );
}
