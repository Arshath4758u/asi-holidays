import { Link } from "react-router-dom";
import Brand from "./Brand";
import { useSite } from "../site";

export default function Footer() {
  const s = useSite();
  return (
    <footer className="footer">
      <div className="wrap footer-grid">
        <div>
          <Brand onDark />
          <p className="muted-light">asiglobaltravel.com</p>
        </div>

        <div>
          <h4>Explore</h4>
          <p><Link to="/packages">All holiday packages</Link></p>
          <p><Link to="/destinations">Destinations</Link></p>
          <p><Link to="/about">About us</Link></p>
          <p><Link to="/reviews">Customer reviews</Link></p>
          <p><Link to="/offers">Current offers</Link></p>
          <p><Link to="/consultants">Our consultants</Link></p>
        </div>

        <div>
          <h4>Plan your trip</h4>
          <p><Link to="/plan">Plan with AI</Link></p>
          <p><Link to="/quiz">Find your travel style</Link></p>
          <p><Link to="/find">Search by length and budget</Link></p>
          <p><Link to="/cost-simulator">Estimate a trip cost</Link></p>
          <p><Link to="/rooms/new">Plan a group trip</Link></p>
          <p><Link to="/check-my-quote">Check another agency's quote</Link></p>
          <p><Link to="/leave-planner">Plan a long weekend</Link></p>
          <p><Link to="/faq">Questions and answers</Link></p>
        </div>

        <div>
          <h4>Contact</h4>
          {s.phone_display && <p>{s.phone_display}</p>}
          {s.email && <p>{s.email}</p>}
          {s.address && <p>{s.address}</p>}
          <p><Link to="/contact">Send us an enquiry</Link></p>
          <p><Link to="/account">My account</Link></p>
          <h4 className="footer-sub">Policies</h4>
          <p><Link to="/policies#privacy">Privacy policy</Link></p>
          <p><Link to="/policies#terms">Terms and conditions</Link></p>
          <p><Link to="/policies#cancellation">Cancellation and refunds</Link></p>
          <p><Link to="/unsubscribe">Stop messages</Link></p>
          <p><a href="/admin/">Staff login</a></p>
        </div>
      </div>
    </footer>
  );
}
