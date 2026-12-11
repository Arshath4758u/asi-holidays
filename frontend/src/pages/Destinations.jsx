import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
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
              <img src={`/destinations/${slugOf(d.name)}.jpg`} alt={d.name} loading="lazy" onError={(e) => e.currentTarget.remove()} />
              <div className="card-body">
                <p className="muted-light">{d.group}</p>
                <h2 className="h3">{d.name}</h2>
                <p><strong>{d.duration}</strong> (indicative)</p>
                <p>{d.summary}</p>
                <p className="muted-light dest-note">Available from {DEPARTURE_CITIES}.</p>
                <Link className="btn btn-gold btn-block" to={`/destinations/${slugOf(d.name)}`}>View details</Link>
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
