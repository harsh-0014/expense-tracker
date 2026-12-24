"""Run with: pytest -q   (they fail until tracker.py is finished)"""
import datetime

import pytest

from tracker import load_expenses, month_summary, parse_amount, parse_date, save_expense


def test_parse_amount_valid():
    assert parse_amount("250") == 250.0
    assert parse_amount(" 99.50 ") == 99.5


@pytest.mark.parametrize("bad", ["", "   ", "abc", "0", "-20"])
def test_parse_amount_rejects_bad_input(bad):
    with pytest.raises(ValueError):
        parse_amount(bad)


def test_parse_date():
    assert parse_date("2026-12-07") == datetime.date(2026, 12, 7)
    with pytest.raises(ValueError):
        parse_date("07/12/2026")


def test_missing_file_means_no_expenses(tmp_path):
    assert load_expenses(tmp_path / "does-not-exist.csv") == []


def test_save_then_load(tmp_path):
    f = tmp_path / "expenses.csv"
    save_expense(f, {"date": "2026-12-01", "category": "Food", "amount": 120.0, "note": "Lunch"})
    save_expense(f, {"date": "2026-12-02", "category": "Travel", "amount": 40.0, "note": "Bus"})
    rows = load_expenses(f)
    assert len(rows) == 2
    assert rows[0]["amount"] == 120.0 and rows[1]["category"] == "Travel"


def test_month_summary():
    data = [
        {"date": "2026-12-01", "category": "Food", "amount": 120.0, "note": ""},
        {"date": "2026-12-03", "category": "Food", "amount": 80.0, "note": ""},
        {"date": "2026-12-05", "category": "Books", "amount": 450.0, "note": ""},
        {"date": "2026-11-30", "category": "Fun", "amount": 999.0, "note": "other month"},
    ]
    s = month_summary(data, "2026-12")
    assert s["total"] == 650.0
    assert s["by_category"] == {"Food": 200.0, "Books": 450.0}
    assert s["largest"]["amount"] == 450.0
    assert s["count"] == 3


def test_empty_month():
    s = month_summary([], "2026-12")
    assert s["total"] == 0 and s["largest"] is None and s["count"] == 0
