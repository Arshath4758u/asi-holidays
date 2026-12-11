import { useEffect, useRef, useState } from "react";

// Photos: public/destinations/<slug>.jpg, <slug>-2.jpg ... <slug>-6.jpg. Missing ones are skipped.
export default function Gallery3D({ slug, name }) {
  const [photos, setPhotos] = useState([]);
  const [turn, setTurn] = useState(0);
  const [drag, setDrag] = useState(0);
  const startX = useRef(null);
  const tapped = useRef(null);

  useEffect(() => {
    let live = true;
    setPhotos([]);
    setTurn(0);
    const check = (src) => new Promise((done) => {
      const img = new Image();
      img.onload = () => done(src);
      img.onerror = () => done(null);
      img.src = src;
    });
    Promise.all([1, 2, 3, 4, 5, 6].map((i) => check(`/destinations/${slug}${i > 1 ? `-${i}` : ""}.jpg`)))
      .then((found) => live && setPhotos(found.filter(Boolean)));
    return () => { live = false; };
  }, [slug]);

  const n = photos.length;
  if (!n) return null;
  const active = ((turn % n) + n) % n;
  // Shortest distance round the loop from the big photo: 0 is the middle, -1 left, 1 right.
  const offset = (i) => { const d = (i - active + n) % n; return d > n / 2 ? d - n : d; };

  const start = (e) => {
    startX.current = e.clientX;
    tapped.current = e.target.dataset.i ?? null;
    e.currentTarget.setPointerCapture(e.pointerId);
  };
  const move = (e) => { if (startX.current !== null) setDrag(e.clientX - startX.current); };
  const end = (e) => {
    if (startX.current === null) return;
    const dx = e.clientX - startX.current;
    if (e.type !== "pointercancel") {
      if (Math.abs(dx) > 40) setTurn((t) => t + (dx < 0 ? 1 : -1));
      else if (Math.abs(dx) < 8 && tapped.current !== null) setTurn((t) => t + offset(Number(tapped.current)));
    }
    startX.current = null;
    setDrag(0);
  };
  const onKey = (e) => {
    if (e.key === "ArrowRight") setTurn((t) => t + 1);
    if (e.key === "ArrowLeft") setTurn((t) => t - 1);
  };
  const place = (d) => {
    const side = Math.sign(d);
    const x = d ? side * (35 + Math.abs(d) * 45) : 0;
    const size = d ? 0.85 - Math.abs(d) * 0.12 : 1.3;
    return {
      transform: `translateX(calc(${x}% + ${drag / 3}px)) rotateY(${-side * 28}deg) scale(${size})`,
      zIndex: 10 - Math.abs(d),
      transition: drag ? "none" : undefined,
    };
  };

  return (
    <div className="g3d">
      <div className="g3d-view" tabIndex={0} role="group" aria-label={`${name} photos. Tap, swipe or use arrow keys.`}
        onPointerDown={start} onPointerMove={move} onPointerUp={end} onPointerCancel={end} onKeyDown={onKey}>
        {photos.map((src, i) => (
          <img key={src} data-i={i} src={src} alt={`${name} photo ${i + 1}`} draggable="false" style={place(offset(i))} />
        ))}
      </div>
      {n > 1 && <p className="g3d-hint">Tap a photo to see it bigger, or swipe</p>}
    </div>
  );
}
