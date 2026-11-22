"""Optional bonus: date with the highest non-cancelled sales amount."""

import my_tools
from payment_totals import find_sales_file


def calculate_daily_totals(lines):
    """Return a dictionary of dates and total non-cancelled order amounts."""
    daily_totals = {}

    for line in lines:
        if not line.strip():
            continue
        parts = [part.strip() for part in line.split(";")]
        if len(parts) != 8:
            raise ValueError(f"Expected 8 fields, got {len(parts)}: {line.strip()}")
        if parts[7].lower() == "cancelled":
            continue

        order_date = parts[1]
        amount = my_tools.clean_amount(parts[5])
        daily_totals[order_date] = daily_totals.get(order_date, 0.0) + amount

    return daily_totals


def format_daily_report(daily_totals):
    """Return a display-friendly date-wise report."""
    lines = ["Daily non-cancelled sales", ""]
    for order_date in sorted(daily_totals):
        lines.append(f"{order_date}: {my_tools.taka(daily_totals[order_date])}")

    if daily_totals:
        best_date = max(daily_totals, key=daily_totals.get)
        lines.extend(["", f"Highest sales: {best_date} ({my_tools.taka(daily_totals[best_date])})"])
    return "\n".join(lines)


def main():
    lines = my_tools.read_lines(find_sales_file())
    print(format_daily_report(calculate_daily_totals(lines)))


if __name__ == "__main__":
    main()
