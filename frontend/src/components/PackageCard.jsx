import { Link } from "react-router-dom";
import { packagePrice, useCurrency, useRates } from "../currency";
import { packageImage, photoFallback } from "./pkgImage";

export default function PackageCard({ pkg, reason, badge }) {
  const code = useCurrency();
  const rates = useRates();
  const timing = pkg.duration_label || (pkg.duration_days ? `${pkg.duration_days} days` : "Duration on request");
  const price = pkg.price_on_request ? "Price on request" : `from ${packagePrice(pkg, code, rates)} per person`;
  return (
    <article className="card">
      <Link to={`/packages/${pkg.slug}`} className="card-link">
        {packageImage(pkg) ? <img src={packageImage(pkg)} alt={pkg.title} loading="lazy" onError={(e) => photoFallback(e, pkg)} /> : <div className="ph" />}
        <div className="card-body">
          {badge && <span className={`badge ${badge.tone}`}>{badge.text}</span>}
          <h3>{pkg.title}</h3>
          <p className="meta">{timing} · {price}</p>
          {reason ? <p className="sum"><b>Why it fits:</b> {reason}</p> : <p className="sum">{pkg.summary}</p>}
        </div>
      </Link>
      <Link className="btn btn-gold btn-block" to={`/packages/${pkg.slug}#enquire`}>Enquire now</Link>
    </article>
  );
}
