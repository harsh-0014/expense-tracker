# Expense tracker

A command-line tool that records daily expenses in a CSV file and prints a monthly summary.

## Install
Needs Python 3.10 or newer.
```
pip install -r requirements.txt
```

## Run
Add an expense:
```
python tracker.py add --date 2026-12-07 --category Food --amount 120 --note "Lunch"
```
```
Saved: 2026-12-07  Food  Rs 120.00
```
A bad amount is rejected:
```
python tracker.py add --category Food --amount -5
```
```
Error: Amount must be a number more than zero.
```
Categories: Food, Travel, Books, Mobile, Rent, Fun, Other.

## Monthly summary (sample data)
```
python tracker.py --file sample_data/expenses_sample.csv summary --month 2026-11
```
```
Summary for 2026-11 (27 expenses)
Total spent: Rs 12026.00
By category:
  Rent     Rs   4500.00
  Travel   Rs   1962.00
  Fun      Rs   1762.00
  Food     Rs   1622.00
  Mobile   Rs   1146.00
  Books    Rs    710.00
  Other    Rs    324.00
Largest: 2026-11-01  Rent  Rs 4500.00  PG rent share
```

## Tests
```
python -m pytest -q
```
