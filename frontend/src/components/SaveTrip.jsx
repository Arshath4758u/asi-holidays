import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { getSavedTrips, saveTrip, unsaveTrip, useSignedIn } from "../auth";

export default function SaveTrip({ slug }) {
  const signedIn = useSignedIn();
  const [saved, setSaved] = useState(false);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    if (!signedIn) return;
    getSavedTrips().then((list) => setSaved(list.some((t) => t.slug === slug))).catch(() => {});
  }, [signedIn, slug]);

  if (!signedIn) {
    return <p><Link className="link" to="/account">Sign in to save this trip</Link></p>;
  }
  const toggle = async () => {
    setBusy(true);
    try {
      if (saved) await unsaveTrip(slug);
      else await saveTrip(slug);
      setSaved(!saved);
    } finally {
      setBusy(false);
    }
  };
  return (
    <button className="btn btn-outline" onClick={toggle} disabled={busy}>
      {saved ? "Saved (remove)" : "Save this trip"}
    </button>
  );
}
