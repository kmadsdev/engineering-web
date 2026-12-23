"""One hour of three m6i.xlarge under a promise of $0.30 an hour, as rows of AWS's cost report. Run: python3 rows.py"""
LIST, RATE, PROMISE, RUNNING = 0.192, 0.14106, 0.30, 3.0

covered = min(RUNNING, PROMISE / RATE)         # machine hours that the promise can pay for
rows = [  # line item type, hours, unblended cost, effective cost
    ("SavingsPlanCoveredUsage", covered, covered * LIST, covered * RATE),
    ("SavingsPlanNegation", -covered, -covered * LIST, 0.0),
    ("Usage", RUNNING - covered, (RUNNING - covered) * LIST, 0.0),
    ("SavingsPlanRecurringFee", 1.0, PROMISE, 0.0),
]
print(f"{'line_item_line_item_type':26}{'usage_amount':>13}{'unblended_cost':>16}{'effective_cost':>16}")
for name, hours, cost, effective in rows:
    print(f"{name:26}{hours:13.5f}{cost:16.5f}{effective or '':>16.7}" if effective else f"{name:26}{hours:13.5f}{cost:16.5f}")
paid = sum(row[2] for row in rows)
print(f"on the invoice {paid:.5f}, at list price {RUNNING * LIST:.5f}")
assert abs(paid - (PROMISE + (RUNNING - covered) * LIST)) < 1e-9
