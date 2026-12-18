import json
from invoice import calculate

def test_calculate_discount_then_tax():
    invoice = json.load(open("sample.json", encoding="utf-8"))
    rows, totals = calculate(invoice)
    assert [r["line_total"] for r in rows] == ["25.00", "20.00"]
    assert totals == {
        "subtotal": "45.00", "discount": "4.50", "tax": "6.48",
        "total": "46.98", "currency": "USD"
    }

def test_no_discount_or_tax():
    rows, totals = calculate({"items": [{"description": "Demo", "quantity": 2, "unit_price": 3.5}]})
    assert rows[0]["line_total"] == "7.00"
    assert totals["total"] == "7.00"
