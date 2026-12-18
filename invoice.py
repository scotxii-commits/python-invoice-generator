#!/usr/bin/env python3
"""Self-made demo invoice generator using synthetic data only."""
import argparse, csv, html, json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

CENT = Decimal("0.01")

def money(value):
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)

def calculate(invoice):
    rows = []
    subtotal = Decimal("0")
    for item in invoice["items"]:
        qty = Decimal(str(item["quantity"]))
        price = Decimal(str(item["unit_price"]))
        line = money(qty * price)
        subtotal += line
        rows.append({**item, "quantity": str(qty), "unit_price": str(money(price)), "line_total": str(line)})
    discount_rate = Decimal(str(invoice.get("discount_percent", 0))) / Decimal("100")
    tax_rate = Decimal(str(invoice.get("tax_percent", 0))) / Decimal("100")
    discount = money(subtotal * discount_rate)
    taxable = subtotal - discount
    tax = money(taxable * tax_rate)
    total = money(taxable + tax)
    return rows, {
        "subtotal": str(money(subtotal)), "discount": str(discount),
        "tax": str(tax), "total": str(total),
        "currency": invoice.get("currency", "USD")
    }

def write_csv(path, rows, totals):
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["description", "quantity", "unit_price", "line_total"])
        writer.writeheader(); writer.writerows({k: r[k] for k in writer.fieldnames} for r in rows)
        for label in ("subtotal", "discount", "tax", "total"):
            writer.writerow({"description": label.upper(), "line_total": totals[label]})

def write_html(path, invoice, rows, totals):
    body_rows = "".join(
        f"<tr><td>{html.escape(str(r['description']))}</td><td>{r['quantity']}</td>"
        f"<td>{r['unit_price']}</td><td>{r['line_total']}</td></tr>" for r in rows)
    doc = f"""<!doctype html><html><head><meta charset='utf-8'><title>Invoice {html.escape(invoice['invoice_number'])}</title>
<style>body{{font-family:Arial,sans-serif;max-width:760px;margin:40px auto}}table{{width:100%;border-collapse:collapse}}th,td{{border-bottom:1px solid #ddd;padding:10px;text-align:left}}.total{{font-weight:bold;font-size:1.2em}}</style></head>
<body><h1>Invoice {html.escape(invoice['invoice_number'])}</h1><p>{html.escape(invoice['seller'])} → {html.escape(invoice['buyer'])}</p>
<table><tr><th>Description</th><th>Qty</th><th>Unit</th><th>Total</th></tr>{body_rows}</table>
<p>Subtotal: {totals['subtotal']} {totals['currency']}<br>Discount: -{totals['discount']}<br>Tax: {totals['tax']}</p>
<p class='total'>Total: {totals['total']} {totals['currency']}</p></body></html>"""
    Path(path).write_text(doc, encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description="Generate invoice CSV and HTML from JSON")
    parser.add_argument("input"); parser.add_argument("--csv", default="invoice.csv"); parser.add_argument("--html", default="invoice.html")
    args = parser.parse_args()
    invoice = json.loads(Path(args.input).read_text(encoding="utf-8"))
    rows, totals = calculate(invoice)
    write_csv(args.csv, rows, totals); write_html(args.html, invoice, rows, totals)
    print(json.dumps(totals, indent=2))

if __name__ == "__main__":
    main()
