import { useState } from "react";
import { Link } from "react-router-dom";
import Brand from "./Brand";
import CurrencySelect from "./CurrencySelect";
import DestinationsMenu from "./DestinationsMenu";
import WhatsAppButton from "./WhatsAppButton";

const LINKS = [
  ["India holidays", "/packages?region=india"],
  ["International", "/packages?region=international"],
  ["Honeymoon", "/packages?category=honeymoon"],
  ["Group tours", "/packages?category=group"],
  ["Plan with AI", "/plan"],
  ["Contact", "/contact"],
  ["My account", "/account"],
];

export default function Header() {
  const [open, setOpen] = useState(false);
  return (
    <header className="header">
      <div className="wrap header-row">
        <Brand />
        <nav className={open ? "nav open" : "nav"} aria-label="Main">
          <DestinationsMenu onNavigate={() => setOpen(false)} />
          {LINKS.map(([label, to]) => (
            <Link key={label} to={to} onClick={() => setOpen(false)}>{label}</Link>
          ))}
        </nav>
        <CurrencySelect />
        <WhatsAppButton className="header-wa" message="Hi ASI Global Travel, I'd like help planning a holiday." />
        <button className="burger" aria-label="Menu" aria-expanded={open} onClick={() => setOpen(!open)}>≡</button>
      </div>
    </header>
  );
}
