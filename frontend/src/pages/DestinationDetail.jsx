import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import Gallery3D from "../components/Gallery3D";
import WhatsAppButton from "../components/WhatsAppButton";
import { getDestination } from "../api";
import { useDocumentTitle } from "../hooks";
import { packagePrice, useCurrency, useRates } from "../currency";

export default function DestinationDetail() {
  const { slug } = useParams();
  const [d, setD] = useState(null);
  const [missing, setMissing] = useState(false);
  const code = useCurrency();
  const rates = useRates();
  useDocumentTitle(d ? `${d.name} holidays` : "Destination", d ? d.summary : "");

  useEffect(() => {
    setD(null);
    setMissing(false);
    getDestination(slug).then(setD).catch(() => setMissing(true));
  }, [slug]);

  if (missing) {
    return (
      <div className="wrap section">
        <p>This destination is not available. <Link className="link" to="/destinations">See all destinations</Link></p>
      </div>
    );
  }
  if (!d) return <div className="wrap section"><p className="muted-light" role="status">Loading...</p></div>;

  return (
    <section className="section">
      <div className="wrap">
        <nav aria-label="Breadcrumb" className="muted-light">
          <Link className="link" to="/destinations">Destinations</Link> / {d.name}
        </nav>
        <h1 className="h2">{d.name}</h1>
        <p className="lead-dark">{d.overview}</p>
        <Gallery3D slug={slug} name={d.name} />

        <dl className="dest-facts">
          <div><dt>Group</dt><dd>{d.group}</dd></div>
          <div><dt>Indicative duration</dt><dd>{d.duration}</dd></div>
          <div><dt>Best time to visit</dt><dd>{d.best_time}</dd></div>
          <div><dt>Time zone</dt><dd>{d.time_zone}</dd></div>
          <div><dt>Currency</dt><dd>{d.currency_note}</dd></div>
          <div><dt>Language</dt><dd>{d.language}</dd></div>
          <div><dt>Available from</dt><dd>{d.departure_cities}</dd></div>
        </dl>

        <h2 className="h3">Visa</h2>
        <p>{d.visa_note}</p>

        <h2 className="h3">Packages</h2>
        {d.packages.length === 0 ? (
          <p className="muted-light">Packages for {d.name} are being prepared. Enquire and we will send the options.</p>
        ) : (
          <div className="grid">
            {d.packages.map((p) => (
              <article className="card" key={p.slug}>
                <div className="card-body">
                  <h3 className="h3"><Link className="link" to={`/packages/${p.slug}`}>{p.title}</Link></h3>
                  <p>{p.duration_label || `${p.duration_days} days`} · {p.price_on_request ? "Price on request" : `from ${packagePrice(p, code, rates)} per person`}</p>
                  <p className="muted-light">
                    {p.tour_type === "group" ? "Fixed group departure" : "Independent (FIT)"}
                    {p.departure_cities && ` · Available from ${p.departure_cities}`}
                  </p>
                </div>
              </article>
            ))}
          </div>
        )}

        <div className="dest-cta">
          <WhatsAppButton
            variant="gold"
            label={`Enquire about ${d.name}`}
            message={`Hi ASI Global Travel, I'd like details of a ${d.name} holiday.`}
          />
        </div>
      </div>
    </section>
  );
}
