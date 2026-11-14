import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { getOffers } from "../api";
import { useDocumentTitle } from "../hooks";

export default function Offers() {
  useDocumentTitle("Current offers", "Seasonal holiday offers from ASI Global Travel.");
  const [offers, setOffers] = useState(null);

  useEffect(() => {
    getOffers().then(setOffers).catch(() => setOffers([]));
  }, []);

  return (
    <section className="section">
      <div className="wrap">
        <h1 className="h2">Current offers</h1>
        <p className="lead-dark">Limited-time holiday offers. Each one shows its end date.</p>
        <div className="grid">
          {offers && offers.length === 0 && <p className="muted-light">No offers running right now.</p>}
          {(offers || []).map((o) => (
            <article className="card" key={o.slug}>
              <div className="card-body">
                <h2 className="h3">{o.title}</h2>
                {o.discount_text && <p className="offer-tag">{o.discount_text}</p>}
                {o.summary && <p>{o.summary}</p>}
                {o.valid_until && <p className="muted-light">Ends {new Date(o.valid_until + "T00:00:00").toLocaleDateString("en-IN")}</p>}
                <Link className="link" to={`/offers/${o.slug}`}>View offer</Link>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
