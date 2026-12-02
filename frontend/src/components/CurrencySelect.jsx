import { setCurrencyCode, useCurrency, useRates } from "../currency";

export default function CurrencySelect() {
  const code = useCurrency();
  const rates = useRates();
  const options = rates.length ? rates : [{ code: "INR", name: "Indian Rupee", has_rate: true }];
  return (
    <div className="currency-select">
      <select value={code} aria-label="Choose currency for prices" onChange={(e) => setCurrencyCode(e.target.value)}>
        {options.map((o) => (
          <option key={o.code} value={o.code}>
            {o.code} · {o.name}{o.code !== "INR" && !o.has_rate ? " (rate not set)" : ""}
          </option>
        ))}
      </select>
    </div>
  );
}
