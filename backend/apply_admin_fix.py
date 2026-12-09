import pathlib

def sub(path, old, new, count=1):
    p = pathlib.Path(path)
    t = p.read_text(encoding="utf8")
    assert t.count(old) == count, (path, old[:60], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf8")
    print("updated", path)

sub("pricing/engine.py",
    '        "package": package.slug,\n',
    '        "package": package.slug,\n        "currency": package.price_currency,\n')

C = "../frontend/src/pages/CostSimulator.jsx"
sub(C,
    'import { getEstimate, getPackages } from "../api";\n',
    'import { getEstimate, getPackages } from "../api";\nimport { formatAmount, useCurrency, useRates } from "../currency";\n')
sub(C,
    'const inr = (n) => `INR ${Number(n).toLocaleString("en-IN")}`;\n',
    '')
sub(C,
    'export default function CostSimulator() {\n',
    'export default function CostSimulator() {\n  const code = useCurrency();\n  const rates = useRates();\n  const money = (n) => formatAmount(n, result?.currency || "INR", code, rates);\n')
p = pathlib.Path(C)
t = p.read_text(encoding="utf8")
p.write_text(t.replace("{inr(", "{money("), encoding="utf8")
print("cost simulator now uses the estimate's currency")
print("all updates applied")
