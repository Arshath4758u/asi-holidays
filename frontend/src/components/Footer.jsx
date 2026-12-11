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
          <p><Link to="/planning-tools">All planning tools</Link></p>
          <p><Link to="/faq">Questions and answers</Link></p>
        </div>

        <div>
          <h4>Contact</h4>
          {s.phone_display && <p>{s.phone_display}</p>}
          {s.email && <p>{s.email}</p>}
          {s.address && <p>{s.address}</p>}
          <p><Link to="/contact">Send us an enquiry</Link></p>
          <p><Link to="/account">My account</Link></p>
        </div>
      </div>

      <div className="wrap footer-legal">
        <Link className="terms" to="/policies#terms">Terms and conditions</Link>
        
        <a href="/admin/">Staff login</a>
      </div>
    </footer>
  );
}
