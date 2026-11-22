"""Module 03: payment-method totals with cancelled orders excluded.

Run from the repository root:
    python3 week-03/payment_totals.py
"""

from pathlib import Path

import my_tools


def find_sales_file():
    """Find the instructor's data, or fall back to the included copy."""
    week_folder = Path(__file__).resolve().parent
    instructor_data = (
        week_folder.parent.parent
        / "ostad-de-bootcamp"
        / "module-02"
        / "data"
        / "raw_sales.txt"
    )
    included_data = week_folder / "data" / "raw_sales.txt"

    if instructor_data.is_file():
        return instructor_data
    if included_data.is_file():
        return included_data

    raise FileNotFoundError("Could not find module-02/data/raw_sales.txt")


def calculate_payment_totals(lines):
    """Return per-method order counts, totals, and the overall total."""
    bkash_count, bkash_total = 0, 0.0
    nagad_count, nagad_total = 0, 0.0
    card_count, card_total = 0, 0.0
    rocket_count, rocket_total = 0, 0.0
    cod_count, cod_total = 0, 0.0

    for line in lines:
        if not line.strip():
            continue

        parts = [part.strip() for part in line.split(";")]
        if len(parts) != 8:
            raise ValueError(f"Expected 8 fields, got {len(parts)}: {line.strip()}")

        status = parts[7].lower()
        if status == "cancelled":
            continue

        payment_method = parts[6].lower()
        amount = my_tools.clean_amount(parts[5])

        if payment_method == "bkash":
            bkash_count += 1
            bkash_total += amount
        elif payment_method == "nagad":
            nagad_count += 1
            nagad_total += amount
        elif payment_method == "card":
            card_count += 1
            card_total += amount
        elif payment_method == "rocket":
            rocket_count += 1
            rocket_total += amount
        elif payment_method == "cash on delivery":
            cod_count += 1
            cod_total += amount
        else:
            raise ValueError(f"Unknown payment method: {payment_method}")

    summary = [
        ("bkash", bkash_count, bkash_total),
        ("nagad", nagad_count, nagad_total),
        ("card", card_count, card_total),
        ("rocket", rocket_count, rocket_total),
        ("cash on delivery", cod_count, cod_total),
    ]
    grand_total = (
        bkash_total + nagad_total + card_total + rocket_total + cod_total
    )
    return summary, grand_total


def format_report(summary, grand_total):
    """Build the report text; calculations do not print anything."""
    report_lines = ["payment ধরে হিসাব (বাতিল বাদে)", ""]
    for method, count, amount in summary:
        report_lines.append(f"{method:<18} {count}টা   {my_tools.taka(amount)}")
    report_lines.append("")
    report_lines.append(f"সব মিলিয়ে: {my_tools.taka(grand_total)}")
    return "\n".join(report_lines)


def main():
    """Read data, calculate, and print the final report once."""
    source_file = find_sales_file()
    lines = my_tools.read_lines(source_file)
    summary, grand_total = calculate_payment_totals(lines)
    print(format_report(summary, grand_total))


if __name__ == "__main__":
    main()
