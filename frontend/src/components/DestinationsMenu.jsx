import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { DESTINATION_GROUPS } from "../data/destinations";

// Desktop: opens on hover (and keyboard focus). Phones: opens when tapped.
function canHover() {
  return typeof window !== "undefined" && window.matchMedia("(hover: hover)").matches;
}

export default function DestinationsMenu({ onNavigate }) {
  const [open, setOpen] = useState(false);
  const ref = useRef(null);

  useEffect(() => {
    function onDocClick(e) {
      if (ref.current && !ref.current.contains(e.target)) setOpen(false);
    }
    function onKey(e) {
      if (e.key === "Escape") setOpen(false);
    }
    document.addEventListener("mousedown", onDocClick);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("mousedown", onDocClick);
      document.removeEventListener("keydown", onKey);
    };
  }, []);

  return (
    <div
      className="dest"
      ref={ref}
      onMouseEnter={() => canHover() && setOpen(true)}
      onMouseLeave={() => canHover() && setOpen(false)}
      onFocus={() => canHover() && setOpen(true)}
      onBlur={(e) => {
        if (!e.currentTarget.contains(e.relatedTarget)) setOpen(false);
      }}
    >
      <button
        type="button"
        className="dest-trigger"
        aria-haspopup="true"
        aria-expanded={open}
        onClick={() => {
          if (!canHover()) setOpen((o) => !o);
        }}
      >
        Destinations
      </button>
      {open && (
        <div className="dest-panel" role="menu">
          {DESTINATION_GROUPS.map((group) => (
            <div className="dest-col" key={group.title}>
              <h4>{group.title}</h4>
              <ul>
                {group.items.map((place) => (
                  <li key={`${group.title}-${place}`}>
                    <Link
                      to={`/search?q=${encodeURIComponent(place)}`}
                      onClick={() => {
                        setOpen(false);
                        onNavigate?.();
                      }}
                    >
                      {place}
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
