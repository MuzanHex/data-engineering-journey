# Module 03 Assignment — Payment Totals

**Course:** Ostad Data Engineering Bootcamp · Module 03 (Classes 05–06)  
**GitHub user:** [MuzanHex](https://github.com/MuzanHex)

## Completion status

- ✅ **Level 1:** Calculated payment-wise counts and amounts, excluding orders marked `cancelled`.
- ✅ **Level 2:** Refactored into functions that return values. `main()` prints the final report.
- ✅ **Level 3:** Moved reusable helpers to `my_tools.py` and imported the module.
- ✅ **Optional bonus:** Calculated the highest-sales date (excluding cancelled orders).
- **Blockers:** None.

## Files

- `payment_totals.py` — Main payment summary with functions and `main()`.
- `my_tools.py` — Reusable `clean_amount()`, `taka()`, and `read_lines()` functions.
- `bonus_daily_totals.py` — Optional date-wise sales analysis.
- `data/raw_sales.txt` — Copy of the official [Module 02 source data](https://github.com/sadathasan4/ostad-de-bootcamp/blob/main/module-02/data/raw_sales.txt) so the exercise can run independently.

The main program first looks for the source data in the instructor repository at `../ostad-de-bootcamp/module-02/data/raw_sales.txt`. If it is absent, the program uses the included `week-03/data/raw_sales.txt` copy. The included data has not been modified.

## Run from `data-engineering-journey` repository root

```bash
python3 week-03/my_tools.py
python3 week-03/payment_totals.py
python3 week-03/bonus_daily_totals.py
```

## Expected payment totals

```text
payment ধরে হিসাব (বাতিল বাদে)

bkash              3টা   ৳2484.00
nagad              2টা   ৳908.00
card               1টা   ৳812.00
rocket             1টা   ৳232.25
cash on delivery   2টা   ৳661.50

সব মিলিয়ে: ৳5097.75
```

Only `cancelled` orders are removed, as required. `returned` orders are included. Payment names are normalized using `.lower()` to combine values like `BKASH` and `bkash`.

**Bonus answer:** `2026-10-07`, with `৳1590.50` from non-cancelled orders.

## Assignment source

[Module 03 assignment instructions](https://github.com/sadathasan4/ostad-de-bootcamp/blob/main/module-03/assignments/module-03.md)
