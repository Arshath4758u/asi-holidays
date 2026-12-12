import { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";
import { getPolicies } from "../api";
import { useDocumentTitle } from "../hooks";
import { TERMS_TEXT } from "../data/terms";

// Turns policy text into readable paragraphs. Removes the title if it is repeated in the text,
// removes paragraphs that appear more than once, and makes "Label: text" labels bold.
function paragraphsOf(p) {
  const title = (p.title || "").trim().toUpperCase();
  const seen = new Set();
  const out = [];
  for (const raw of (p.body || "").split(/\n\s*\n/)) {
    const text = raw.replace(/\s+/g, " ").trim();
    if (!text) continue;
    const upper = text.toUpperCase();
    if (upper === title || upper === "TERMS & CONDITIONS") continue;
    if (seen.has(upper)) continue;
    seen.add(upper);
    out.push(text);
  }
  return out;
}

function Paragraph({ text }) {
  const i = text.indexOf(":");
  if (i > 0 && i < 45) {
    return <p><strong>{text.slice(0, i + 1)}</strong>{text.slice(i + 1)}</p>;
  }
  return <p>{text}</p>;
}

export default function Policies() {
  useDocumentTitle("Policies");
  const { hash } = useLocation();
  const [items, setItems] = useState([]);

  // A page that still holds the placeholder text is not shown to customers. The Terms page falls back to the built-in terms.
  const showable = (list) => list
    .map((p) => (/TO BE SUPPLIED/i.test(p.body || "") ? (p.slug === "terms" ? { ...p, body: TERMS_TEXT } : null) : p))
    .filter(Boolean);
  useEffect(() => { getPolicies().then((list) => setItems(showable(list))).catch(() => {}); }, []);
  useEffect(() => {
    if (items.length && hash) document.getElementById(hash.slice(1))?.scrollIntoView({ behavior: "smooth" });
  }, [items, hash]);

  return (
    <section className="section">
      <div className="wrap">
        <h1 className="h2">Policies</h1>
        <div className="layout-policies">
          <nav className="policy-nav">
            {items.map((p) => <a key={p.slug} href={`#${p.slug}`}>{p.title}</a>)}
          </nav>
          <div>
            {items.map((p) => (
              <article key={p.slug} id={p.slug} className="policy">
                <h2 className="h3">{p.title}</h2>
                {paragraphsOf(p).map((text, i) => <Paragraph key={i} text={text} />)}
              </article>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
