# Exercise 1: the outage lasts 30 minutes instead of 10. How long is the drain with 32 and with 40 workers?
for workers in (32, 40):
    line = 116 * 30 * 60
    spare = workers / 0.2 - 116
    print(f"{workers} workers: {line:,} receipts, {spare:.0f}/s to spare, {line / spare / 60:.0f} minutes")
