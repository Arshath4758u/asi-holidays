import { useEffect, useState } from "react";
import { Link, useLocation } from "react-router-dom";
import Brand from "./Brand";
import CurrencySelect from "./CurrencySelect";
import DestinationsMenu from "./DestinationsMenu";
import WhatsAppButton from "./WhatsAppButton";

const LINKS = [["India holidays", "/packages?region=india"], ["International", "/packages?region=international"], ["Plan with AI", "/plan"], ["Contact", "/contact"]];
const MORE = [["All planning tools", "/planning-tools"], ["Honeymoon", "/packages?category=honeymoon"], ["Group tours", "/packages?category=group"], ["My account", "/account"]];

export default function Header() {
  const [open, setOpen] = useState(false);
  const home = useLocation().pathname === "/";
  const [tone, setTone] = useState("dark");
  useEffect(() => {
    if (!home) return setTone("light");
    const check = () => {
      const el = [...document.querySelectorAll("[data-tone]")].find((n) => { const r = n.getBoundingClientRect(); return r.top <= 40 && r.bottom > 40; });
      if (el) setTone(el.dataset.tone);
    };
    check();
    window.addEventListener("scroll", check, { passive: true });
    return () => window.removeEventListener("scroll", check);
  }, [home]);
  return (
    <header className={`header tone-${tone}${home ? " on-home" : ""}`}>
      <div className="wrap header-row">
        <nav className={open ? "nav open" : "nav"} aria-label="Main">
          <DestinationsMenu onNavigate={() => setOpen(false)} />
          {LINKS.map(([label, to]) => (
            <Link key={label} to={to} onClick={() => setOpen(false)}>{label}</Link>
          ))}
          <details className="more" onClick={(e) => { if (e.target.closest("a")) { e.currentTarget.open = false; setOpen(false); } }}>
            <summary>More</summary>
            <div>{MORE.map(([label, to]) => <Link key={to} to={to}>{label}</Link>)}<CurrencySelect /></div>
          </details>
        </nav>
        <Brand />
        <WhatsAppButton className="header-wa" message="Hi ASI Global Travel, I'd like help planning a holiday." />
        <button className="burger" aria-label="Menu" aria-expanded={open} onClick={() => setOpen(!open)}>≡</button>
      </div>
    </header>
  );
}
