import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { DESTINATION_GROUPS, slugOf } from "../data/destinations";

// Desktop: opens on hover (and keyboard focus). Phones: opens when tapped.
function canHover() {
  return typeof window !== "undefined" && window.matchMedia("(hover: hover)").matches;
}

export default function DestinationsMenu({ onNavigate }) {
  const [open, setOpen] = useState(false);
  const ref = useRef(null);
  const closeTimer = useRef(null);

  // Keep the menu open for a moment after the pointer leaves, so the mouse can cross the gap.
  const cancelClose = () => {
    if (closeTimer.current) {
      clearTimeout(closeTimer.current);
      closeTimer.current = null;
    }
  };
  const openNow = () => {
    cancelClose();
    setOpen(true);
  };
  const closeSoon = () => {
    cancelClose();
    closeTimer.current = setTimeout(() => setOpen(false), 300);
  };

  useEffect(() => {
    function onDocClick(e) {
      if (ref.current && !ref.current.contains(e.target)) {
        cancelClose();
        setOpen(false);
      }
    }
    function onKey(e) {
      if (e.key === "Escape") {
        cancelClose();
        setOpen(false);
      }
    }
    document.addEventListener("mousedown", onDocClick);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("mousedown", onDocClick);
      document.removeEventListener("keydown", onKey);
      cancelClose();
    };
  }, []);

  return (
    <div
      className="dest"
      ref={ref}
      onMouseEnter={() => canHover() && openNow()}
      onMouseLeave={() => canHover() && closeSoon()}
      onFocus={() => canHover() && openNow()}
      onBlur={(e) => {
        if (!e.currentTarget.contains(e.relatedTarget)) {
          cancelClose();
          setOpen(false);
        }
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
        <div className="dest-panel" role="menu" onMouseEnter={cancelClose} onMouseLeave={() => canHover() && closeSoon()}>
          {DESTINATION_GROUPS.map((group) => (
            <div className="dest-col" key={group.title}>
              <h4>{group.title}</h4>
              <ul>
                {group.items.map((place) => (
                  <li key={`${group.title}-${place}`}>
                    <Link
                      to={`/destinations#${slugOf(place)}`}
                      onClick={() => {
                        cancelClose();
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
