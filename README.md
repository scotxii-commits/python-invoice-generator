# Python Invoice Generator

Self-made demo / sample project with synthetic data only. Not accounting software; contains no private data or secrets.

Python CLI that reads invoice items from JSON, applies discount before tax using decimal rounding, and writes CSV and printable HTML invoices.

## Usage

```bash
python3 invoice.py sample.json --csv invoice.csv --html invoice.html
python3 -m pytest -q
```

## Acceptance example

`sample.json` totals: subtotal `45.00`, discount `4.50`, tax `6.48`, total `46.98 USD`.
