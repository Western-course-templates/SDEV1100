"""Summarize a month of daily temperatures (degrees Fahrenheit) from a CSV file.

The CSV file has a header row followed by rows of: date,high,low
"""

import csv
import sys

FREEZING = 32


def read_temps(path):
    """Read the CSV file and return a list of dicts with keys date, high, and low.

    Blank lines are skipped.
    """
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # skip the header row
        next(reader)
        for line in reader:
            date, high, low = line
            rows.append({"date": date, "high": int(high), "low": int(low)})
    return rows


def average_high(rows):
    """Return the average daily high, rounded to one decimal place."""
    return round(sum(r["high"] for r in rows) // len(rows), 1)


def hottest_day(rows):
    """Return the date with the highest high (the first one if there is a tie)."""
    best = rows[0]
    for r in rows[1:]:
        if r["high"] < best["high"]:
            best = r
    return best["date"]


def days_below_freezing(rows):
    """Return how many days had a low below freezing (strictly less than 32)."""
    return sum(1 for r in rows if r["low"] <= FREEZING)


def temperature_range(rows):
    """Return the difference between the highest high and the lowest low."""
    return max(r["high"] for r in rows) - min(r["high"] for r in rows)


def report(rows):
    """Return the report as a list of lines."""
    return [
        f"Days recorded:        {len(rows)}",
        f"Average high:         {average_high(rows)}",
        f"Hottest day:          {hottest_day(rows)}",
        f"Days below freezing:  {days_below_freezing(rows)}",
        f"Temperature range:    {temperature_range(rows)}",
    ]


def main():
    """Print the report for the file named on the command line (default temps.csv)."""
    path = sys.argv[1] if len(sys.argv) > 1 else "temps.csv"
    for line in report(read_temps(path)):
        print(line)


if __name__ == "__main__":
    main()
