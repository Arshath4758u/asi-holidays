import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { getMe, getSavedTrips, signIn, signOut, signUp, unsaveTrip, useSignedIn } from "../auth";
import { useDocumentTitle } from "../hooks";

function messages(data) {
  if (!data || typeof data !== "object") return "Something went wrong. Please try again.";
  return Object.values(data).flat().join(" ");
}

function SignInForm({ onDone }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const submit = async (e) => {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      await signIn(email, password);
      onDone();
    } catch (ex) {
      setError(messages(ex.data));
    } finally {
      setBusy(false);
    }
  };
  return (
    <form className="form" onSubmit={submit}>
      <label>Email<input type="email" autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} required /></label>
      <label>Password<input type="password" autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)} required /></label>
      {error && <p className="err" role="alert">{error}</p>}
      <button className="btn btn-gold" type="submit" disabled={busy}>{busy ? "Signing in..." : "Sign in"}</button>
    </form>
  );
}

function SignUpForm({ onDone }) {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const submit = async (e) => {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      await signUp(name, email, password);
      onDone();
    } catch (ex) {
      setError(messages(ex.data));
    } finally {
      setBusy(false);
    }
  };
  return (
    <form className="form" onSubmit={submit}>
      <label>Your name<input autoComplete="name" value={name} onChange={(e) => setName(e.target.value)} required /></label>
      <label>Email<input type="email" autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} required /></label>
      <label>Password<input type="password" autoComplete="new-password" value={password} onChange={(e) => setPassword(e.target.value)} required />
        <small className="muted-light">At least 8 characters. Avoid passwords that are common or too simple.</small>
      </label>
      {error && <p className="err" role="alert">{error}</p>}
      <button className="btn btn-gold" type="submit" disabled={busy}>{busy ? "Creating account..." : "Create account"}</button>
    </form>
  );
}

function SignedIn() {
  const [user, setUser] = useState(null);
  const [trips, setTrips] = useState([]);
  const [name, setName] = useState("");
  const [saved, setSaved] = useState("");

  const load = () => {
    getMe().then((u) => { setUser(u); setName(u.name); }).catch(() => {});
    getSavedTrips().then(setTrips).catch(() => setTrips([]));
  };
  useEffect(load, []);

  const remove = async (slug) => {
    await unsaveTrip(slug);
    setTrips((t) => t.filter((x) => x.slug !== slug));
  };

  return (
    <>
      <div className="side-card">
        <h2 className="h3">Hello{user ? `, ${user.name}` : ""}</h2>
        <p className="muted-light">{user?.email}</p>
        <p className="muted-light">Your saved trips are listed below. Trips are never booked from here. A consultant confirms every booking.</p>
        <button className="btn btn-navy" onClick={async () => { await signOut(); }}>Sign out</button>
      </div>

      <h2 className="h3">Saved trips</h2>
      {trips.length === 0 && <p className="muted-light">You have not saved any trips yet. Open a tour and press Save this trip.</p>}
      <div className="grid">
        {trips.map((t) => (
          <article className="card" key={t.slug}>
            <div className="card-body">
              <h3 className="h3"><Link className="link" to={`/packages/${t.slug}`}>{t.title}</Link></h3>
              <p className="muted-light">{t.destination}{t.duration_label && ` · ${t.duration_label}`}</p>
              <button className="btn btn-outline" onClick={() => remove(t.slug)}>Remove</button>
            </div>
          </article>
        ))}
      </div>
      {saved && <p>{saved}</p>}
    </>
  );
}

export default function Account() {
  useDocumentTitle("My account", "Sign in or create an account to save trips.");
  const signedIn = useSignedIn();
  const [tab, setTab] = useState("signin");
  return (
    <section className="section">
      <div className="wrap narrow">
        <h1 className="h2">My account</h1>
        {signedIn ? (
          <SignedIn />
        ) : (
          <div className="side-card">
            <div className="chips" role="tablist">
              <button className={`chip ${tab === "signin" ? "on" : ""}`} onClick={() => setTab("signin")} role="tab" aria-selected={tab === "signin"}>Sign in</button>
              <button className={`chip ${tab === "signup" ? "on" : ""}`} onClick={() => setTab("signup")} role="tab" aria-selected={tab === "signup"}>Create account</button>
            </div>
            {tab === "signin" ? <SignInForm onDone={() => {}} /> : <SignUpForm onDone={() => {}} />}
          </div>
        )}
      </div>
    </section>
  );
}
