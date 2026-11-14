import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { getOffer } from "../api";
import { useDocumentTitle } from "../hooks";

export default function OfferDetail() {
  const { slug } = useParams();
  const [offer, setOffer] = useState(null);
  const [missing, setMissing] = useState(false);
  useDocumentTitle(offer ? offer.title : "Offer", offer ? offer.summary : "");

  useEffect(() => {
    getOffer(slug).then(setOffer).catch(() => setMissing(true));
  }, [slug]);

  if (missing) {
    return <div className="wrap section"><p>This offer has ended or does not exist. <Link className="link" to="/offers">See current offers</Link></p></div>;
  }
  if (!offer) return <div className="wrap section"><p className="muted-light">Loading...</p></div>;

  return (
    <section className="section">
      <div className="wrap narrow">
        <h1 className="h2">{offer.title}</h1>
        {offer.discount_text && <p className="offer-tag">{offer.discount_text}</p>}
        {offer.summary && <p className="lead-dark">{offer.summary}</p>}
        {offer.valid_until && <p className="muted-light">Valid until {new Date(offer.valid_until + "T00:00:00").toLocaleDateString("en-IN")}</p>}
        {offer.package && <p><Link className="btn btn-gold" to={`/packages/${offer.package}`}>See this package</Link></p>}
        <p><Link className="link" to="/contact">Enquire about this offer</Link></p>
      </div>
    </section>
  );
}
