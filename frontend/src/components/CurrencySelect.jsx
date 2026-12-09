import { setCurrencyCode, useCurrency, useRates } from "../currency";

// Shows only currencies that have a rate. INR is the base currency, so it is not listed.
// The menu is hidden when there is nothing else to choose.
export default function CurrencySelect() {
  const code = useCurrency();
  const rates = useRates();
  const options = rates.filter((r) => r.code !== "INR" && r.has_rate);
  if (options.length === 0) return null;
  const value = options.some((o) => o.code === code) ? code : "INR";
  return (
    <div className="currency-select">
      <select value={value} aria-label="Choose currency for prices" onChange={(e) => setCurrencyCode(e.target.value)}>
        <option value="INR">Show prices in INR</option>
        {options.map((o) => (
          <option key={o.code} value={o.code}>{o.code} · {o.name}</option>
        ))}
      </select>
    </div>
  );
}
