import { useEffect, useState } from "react";
import { getConsultants } from "../api";
import { useDocumentTitle } from "../hooks";
import { Link } from "react-router-dom";

export default function Consultants() {
  useDocumentTitle("Our consultants", "Meet the people who plan your holiday.");
  const [people, setPeople] = useState(null);

  useEffect(() => {
    getConsultants().then(setPeople).catch(() => setPeople([]));
  }, []);

  return (
    <section className="section">
      <div className="wrap">
        <h1 className="h2">Our consultants</h1>
        <p className="lead-dark">A named person plans your trip and answers your calls.</p>
        <div className="grid">
          {people && people.length === 0 && <p className="muted-light">Our team profiles will appear here soon.</p>}
          {(people || []).map((c) => (
            <article className="card" key={c.name}>
              <div className="card-body">
                {c.photo_url && <img className="consultant-photo" src={c.photo_url} alt={c.name} loading="lazy" />}
                <h2 className="h3">{c.name}</h2>
                {c.role && <p className="muted-light">{c.role}</p>}
                {c.languages && <p className="muted-light">Languages: {c.languages}</p>}
                {c.bio && <p>{c.bio}</p>}
              </div>
            </article>
          ))}
        </div>
        <p><Link className="link" to="/book-call">Book a call with a consultant</Link></p>
      </div>
    </section>
  );
}
