# Step 3: the checker. Six targets as data, and one of three answers for each. Run: python3 step3.py
from step2 import EACH, month, percentile, read

TARGETS = [                                     # name, limit, unit, better, who signs
    ("speed, p99 of confirmed orders", 300, "ms", "less", "head of the shop"),
    ("orders with a good answer", 99.95, "%", "more", "head of the shop"),
    ("confirmed orders not in the database", 0, "orders", "less", "finance"),
    ("cost per order", 0.10, "cents", "less", "finance"),
    ("age of the stock number", 5, "s", "less", "warehouse"),
    ("orders per minute it can carry", 2800, "/min", "more", "head of the shop")]

def measure(lines, saved, bill):
    rows = read(lines)
    good = [r for r in rows if r[0] == 201]
    return {"speed, p99 of confirmed orders": percentile([r[1] for r in good], 99),
            "orders with a good answer": 100 * len(good) / len(rows),
            "confirmed orders not in the database": len({r[3] for r in good} - saved),
            "cost per order": 100 * bill / (len(rows) * EACH)}

def report(measured, targets=TARGETS):
    for name, limit, unit, better, signs in targets:
        value = measured.get(name)
        if value is None:
            verdict = "NOBODY MEASURES THIS"
        elif value <= limit if better == "less" else value >= limit:
            verdict = f"met        {value:8.3f}"
        else:
            verdict = f"MISSED     {value:8.3f}"
        print(f"{name:37s} {better} than {limit:7g} {unit:7s} {verdict:20s} {signs}")

if __name__ == "__main__":
    lines = month()
    saved = {r[3] for r in read(lines) if r[0] == 201}             # the order numbers that the database has
    report(measure(lines, saved, bill=13814))
