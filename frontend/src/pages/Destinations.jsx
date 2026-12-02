import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import WhatsAppButton from "../components/WhatsAppButton";
import { useDocumentTitle } from "../hooks";
import { DEPARTURE_CITIES, DESTINATIONS, GROUP_ORDER, slugOf } from "../data/destinations";

export default function Destinations() {
  useDocumentTitle("Destinations", "Fifteen destinations for independent and group travellers, available from several Indian cities.");
  const [group, setGroup] = useState("All");
  const shown = group === "All" ? DESTINATIONS : DESTINATIONS.filter((d) => d.group === group);

  // Scroll to the destination named in the link (e.g. /destinations#malaysia).
  useEffect(() => {
    const id = window.location.hash.slice(1);
    if (id) {
      const el = document.getElementById(id);
      if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }, []);

  return (
    <section className="section">
      <div className="wrap">
        <h1 className="h2">Destinations</h1>
        <p className="lead-dark">Independent (FIT) holidays and fixed group tours, departing from {DEPARTURE_CITIES}.</p>
        <p><Link className="link" to="/find">Search by length, budget and departure city</Link></p>

        <div className="dest-filter" role="group" aria-label="Filter by region">
          {["All", ...GROUP_ORDER].map((g) => (
            <button key={g} type="button" aria-pressed={group === g} className={group === g ? "active" : ""} onClick={() => setGroup(g)}>
              {g}
            </button>
          ))}
        </div>

        <div className="grid">
          {shown.map((d) => (
            <article className="card dest-card" id={slugOf(d.name)} key={d.name}>
              <div className="card-body">
                <p className="muted-light">{d.group}</p>
                <h2 className="h3">{d.name}</h2>
                <p><strong>{d.duration}</strong> (indicative)</p>
                <p>{d.summary}</p>
                <p className="muted-light dest-note">Available from {DEPARTURE_CITIES}.</p>
                <p><Link className="link" to={`/destinations/${slugOf(d.name)}`}>View details</Link></p>
                <WhatsAppButton
                  variant="outline"
                  label="Enquire on WhatsApp"
                  message={`Hi ASI Global Travel, I'm interested in a ${d.name} holiday (${d.duration}). Please share the options.`}
                />
              </div>
            </article>
          ))}
        </div>

        <p className="muted-light dest-note">
          Durations are indicative. The itinerary, price, airfare, departure city and visa rules are confirmed before you book.
        </p>
      </div>
    </section>
  );
}
