import { useEffect, useRef } from "react";

// Rough land areas: [longitude, latitude, width, height] in degrees
const LAND = [[80, 52, 75, 22], [100, 32, 30, 18], [78, 22, 11, 15], [103, 15, 8, 11], [47, 25, 13, 13], [15, 50, 25, 14], [18, 8, 28, 28], [115, -2, 18, 5], [134, -25, 19, 13]];
const CITIES = [["Chennai", 80, 13], ["Bangkok", 100.5, 13.7], ["Singapore", 104, 1.3], ["Bali", 115, -8.4]];

export default function Globe() {
  const ref = useRef(null);
  useEffect(() => {
    const c = ref.current, g = c.getContext("2d"), still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let id;
    const draw = (t) => {
      const turn = 135 + (still ? 0 : Math.sin(t / 5000) * 14);
      const at = (lon, lat) => {
        const a = ((lon - turn) * Math.PI) / 180, b = (lat * Math.PI) / 180;
        return [400 + 300 * Math.cos(b) * Math.sin(a), 400 - 300 * Math.sin(b), Math.cos(b) * Math.cos(a)];
      };
      g.clearRect(0, 0, 800, 800);
      const fill = g.createRadialGradient(300, 330, 20, 400, 400, 300);
      fill.addColorStop(0, "#3a2418"); fill.addColorStop(1, "#0d0705");
      g.fillStyle = fill; g.shadowColor = "#d9a873"; g.shadowBlur = 40;
      g.beginPath(); g.arc(400, 400, 300, 0, 7); g.fill(); g.shadowBlur = 0;
      g.fillStyle = "#e8cba6";
      for (let lat = -60; lat < 75; lat += 2.4)
        for (let lon = -20; lon < 180; lon += 2.4) {
          if (!LAND.some(([x, y, w, h]) => ((lon - x) / w) ** 2 + ((lat - y) / h) ** 2 < 1)) continue;
          const [x, y, z] = at(lon, lat);
          if (z > 0) { g.globalAlpha = 1 - z * 0.6; g.fillRect(x, y, 2.5, 2.5); }
        }
      g.globalAlpha = 1; g.font = "15px Archivo, sans-serif"; g.fillStyle = "#fff";
      CITIES.forEach(([name, lon, lat]) => {
        const [x, y, z] = at(lon, lat);
        if (z > 0) { g.fillRect(x - 2, y - 2, 5, 5); g.fillText(name, x + 9, y + 5); }
      });
      if (!still) id = requestAnimationFrame(draw);
    };
    id = requestAnimationFrame(draw);
    return () => cancelAnimationFrame(id);
  }, []);
  return <canvas ref={ref} width="800" height="800" className="globe" aria-hidden="true" />;
}
