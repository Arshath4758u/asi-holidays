import { TOOLS, ToolCards } from "./PlanningTools";
import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { getPackages } from "../api";
import { useDocumentTitle } from "../hooks";
import PackageCard from "../components/PackageCard";
import WhatsAppButton from "../components/WhatsAppButton";
import SearchBox from "../components/SearchBox";
import Globe from "../components/Globe";
import { DESTINATIONS, slugOf } from "../data/destinations";
const KINDS = [
  ["India holidays", "/packages?region=india", "india"],
  ["International tours", "/packages?region=international", "switzerland"],
  ["Honeymoon packages", "/packages?category=honeymoon", "maldives"],
  ["Family holidays", "/packages?category=family", "singapore"],
  ["Group tours", "/packages?category=group", "europe-grand-tours"],
  ["Corporate travel", "/packages?category=corporate", "uae"],
];

export default function Home() {
  useDocumentTitle("", "Personal holiday planning across India and abroad for families, couples, groups and companies.");
  const navigate = useNavigate();
  const [popular, setPopular] = useState([]);
  const [q, setQ] = useState({ destination: "", month: "", travellers: "" });
  const [oneLine, setOneLine] = useState("");

  useEffect(() => {
    getPackages({ featured: "1" })
      .then((f) => (f.length ? setPopular(f.slice(0, 3)) : getPackages().then((a) => setPopular(a.slice(0, 3)))))
      .catch(() => {});
  }, []);

  useEffect(() => {
    const run = () => document.querySelectorAll("[data-pin]").forEach((el) => {
      const r = el.getBoundingClientRect();
      el.style.setProperty("--p", Math.min(1, Math.max(0, -r.top / (r.height - window.innerHeight))));
    });
    run();
    window.addEventListener("scroll", run, { passive: true });
    return () => window.removeEventListener("scroll", run);
  }, []);

  const onSearch = (e) => {
    e.preventDefault();
    const p = new URLSearchParams();
    if (q.destination) p.set("destination", q.destination);
    if (q.month) p.set("month", q.month);
    if (q.travellers) p.set("travellers", q.travellers);
    navigate(`/contact?${p}`);
  };

  const onPlan = (e) => {
    e.preventDefault();
    if (oneLine.trim().length >= 3) navigate(`/plan?q=${encodeURIComponent(oneLine.trim())}`);
  };

  return (
    <>
      <section className="fly" data-pin data-tone="dark">
        <div className="stage">
          <div className="porthole" aria-hidden="true"><div className="sky"><i className="trail" /><i className="wing" /><i className="shade" /></div></div>
          <h1><span className="h-left">Holidays<br />planned</span> <span className="h-right">personally.</span></h1>
          <div className="intro">
            <p className="eyebrow">Your global travel partner</p>
            <p>Personally planned holidays, in your language. India and abroad, for families, couples, groups and companies.</p>
          </div>
            <form className="pill quote" onSubmit={onSearch}>
              <label>Destination<input value={q.destination} onChange={(e) => setQ({ ...q, destination: e.target.value })} placeholder="e.g. Kerala" /></label>
              <label>Month<input value={q.month} onChange={(e) => setQ({ ...q, month: e.target.value })} placeholder="e.g. December" /></label>
              <label>Travellers<input type="number" min="1" value={q.travellers} onChange={(e) => setQ({ ...q, travellers: e.target.value })} placeholder="e.g. 4" /></label>
              <button className="btn btn-gold">Get a quote</button>
            </form>
        </div>
      </section>

      <section className="why" data-tone="dark">
        <div className="why-grid">
          <div><h3>Personal service</h3><p>Your holiday planned for you, not picked from a list.</p></div>
          <div><h3>Any-language support</h3><p>Message us on WhatsApp in your own language.</p></div>
          <div><h3>Every quote checked</h3><p>A consultant reviews each quote before it reaches you.</p></div>
          <div><h3>India and abroad</h3><p>Honeymoons, families, groups and companies, planned around you.</p></div>
        </div>
      </section>

      <section className="explore" data-pin data-tone="light">
        <div className="stage">
          <svg className="plane" viewBox="0 0 320 720" aria-hidden="true">
            <defs><linearGradient id="body" x1="0" x2="1"><stop offset="0" stopColor="#cdb48c" /><stop offset=".5" stopColor="#fbefd8" /><stop offset="1" stopColor="#c3a77d" /></linearGradient></defs>
            <path d="M138 270 8 365v28l130-40ZM182 270l130 95v28l-130-40Z" fill="#d9cbb0" />
            <path d="M8 350 60 340v37L8 393ZM312 350l-52-10v37l52 16Z" fill="#9fb2c8" />
            <ellipse cx="124" cy="420" rx="12" ry="48" fill="url(#body)" /><ellipse cx="196" cy="420" rx="12" ry="48" fill="url(#body)" />
            <path d="M160 0c20 0 28 40 28 90v470c0 60-14 130-28 156-14-26-28-96-28-156V90c0-50 8-90 28-90Z" fill="url(#body)" />
            {/* tail: back wings and fin */}
            <path d="M142 612 72 668v22l78-22ZM178 612l70 56v22l-78-22Z" fill="#d9cbb0" />
            <path d="M160 600c4 30 5 70 3 112h-6c-2-42-1-82 3-112Z" fill="#9fb2c8" />
            <path d="m146 38 14-6 14 6-5 24h-18Z" fill="#2a2430" />
            {Array.from({ length: 14 }, (_, i) => <path key={i} d={`M150 ${100 + i * 20}v5M170 ${100 + i * 20}v5`} stroke="#2a2430" strokeWidth="5" strokeLinecap="round" />)}
          </svg>
          <h2><span>Explore</span><span>anywhere</span></h2>
          <p className="tagline">Holidays that move with you.</p>
          <Link to="/packages" className="btn btn-dark">Browse all packages</Link>
        </div>
      </section>

      <section className="facts" data-tone="light">
        <dl>
          {[["Where", "India · International"], ["Trip types", "Honeymoon · Family · Group · Corporate"], ["Food needs", "Vegetarian · Jain · Halal"], ["Quotes", "Checked by a consultant"], ["Support", "WhatsApp, in your language"]].map(([k, v]) => <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}
        </dl>
        <b aria-hidden="true">01</b>
        <div className="block" aria-hidden="true" />
      </section>

      <section className="chooser" data-tone="light">
        <label htmlFor="pick">Holiday anywhere →</label>
        <select id="pick" value="" onChange={(e) => navigate(`/destinations/${slugOf(e.target.value)}`)}>
          <option value="" disabled>Choose a destination</option>
          {DESTINATIONS.map((x) => <option key={x.name}>{x.name}</option>)}
        </select>
      </section>

      <section className="global" data-tone="dark">
        <h2 aria-label="Plan with AI">Global</h2>
        <Globe />
        <div className="intro">
          <p className="eyebrow">Plan with AI</p>
          <p>Describe your trip in one line. A consultant confirms every quote.</p>
        </div>
        <WhatsAppButton variant="ghost" label="Chat on WhatsApp" message="Hi ASI Global Travel, I'd like to plan a trip." />
        <form className="pill ask" onSubmit={onPlan}>
          <input value={oneLine} onChange={(e) => setOneLine(e.target.value)} placeholder="5 days in Kerala for a family of 4 in December" aria-label="Describe your trip" maxLength={300} />
          <button className="btn btn-gold">Plan my trip</button>
        </form>
      </section>

      <div data-tone="light">
      <section className="section">
        <div className="wrap">
          <h2>Find your kind of holiday</h2>
          <SearchBox />
          <div className="kinds">
            {KINDS.map(([label, to, photo]) => (
              <Link key={label} to={to} className="kind"><div className="ph" style={{ background: `url(/destinations/${photo}.jpg) center / cover` }} /><h3>{label}</h3></Link>
            ))}
          </div>
        </div>
      </section>

      <section className="section">
        <div className="wrap">
          <h2>Plan your trip</h2>
          <ToolCards tools={TOOLS.slice(0, 3)} />
          <p><Link className="link" to="/planning-tools">See all planning tools</Link></p>
        </div>
      </section>

      <section className="section alt">
        <div className="wrap">
          <h2>Popular packages</h2>
          {popular.length ? <div className="grid">{popular.map((p) => <PackageCard key={p.id} pkg={p} />)}</div> : <p>Packages coming soon.</p>}
          <p><Link to="/packages" className="link">Browse all packages</Link></p>
        </div>
      </section>

      </div>

      <section className="band">
        <div className="wrap band-row">
          <div>
            <h2>Plan your trip on WhatsApp</h2>
            <p>Message us in your own language. A consultant checks every quote before it reaches you.</p>
          </div>
          <WhatsAppButton variant="gold" label="Chat on WhatsApp" message="Hi ASI Global Travel, I'd like to plan a trip." />
        </div>
      </section>
    </>
  );
}