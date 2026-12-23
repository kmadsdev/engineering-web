# One order with its times, and how long it holds the lock. Run: python3 order_time.py    (all times are set values, in ms)
OWN, TRIP, FLUSH, BANK = 20, 0.5, 5, 160         # own work, statement and answer, log to disk at commit, card company
now, rows = 0.0, []
for what, takes in (("request arrives", 0), ("own work: address, price, tax", OWN), ("attempt 5001 noted, committed", TRIP + FLUSH),
                    ("bank: yes, 49.00 are held", BANK), ("BEGIN", TRIP), ("UPDATE stock, row 77 is locked", TRIP),
                    ("INSERT the order", TRIP), ("INSERT the payment", TRIP), ("COMMIT is on disk, lock is gone", TRIP + FLUSH)):
    now += takes
    rows.append((now, what))
for t, what in rows:
    print(f"{t:6.1f}  {what}")
at = {what.split()[0]: t for t, what in rows}
half = TRIP / 2                                   # the database acts half a trip before the program hears of it
held = (now - half) - (at["UPDATE"] - half)
assert held == 2 * TRIP + TRIP + FLUSH == 6.5 and now == 193
print(f"\nlock held {held} ms: at most {1000 / held:.0f} sales of one product a second")
print(f"with the bank inside {held + BANK} ms: at most {1000 / (held + BANK):.1f} a second")
hot = 11.6 * 0.05                                 # product 77 is in 5 % of the orders, 11.6 orders/s in the busiest hour of 2021
for title, sales in (("in 2021", hot), ("with ten times the orders", 10 * hot)):
    print(f"product 77 {title}, {sales:.2f} sales/s: {sales * held / 1000:.1%} busy, with the bank inside {sales * (held + BANK) / 1000:.1%}")
cores = 900 * 0.008                               # pages/s x 8 ms
print(f"\ncores busy: {cores:.1f} of 16 ({cores / 16:.0%}, {cores / 12:.0%} with one server gone)")
print(f"servers a month: 4 x ${0.192 * 730:.2f} = ${4 * 0.192 * 730:,.0f} | people: 14 x 160 h x $100 = ${14 * 16000:,}")
print(f"memory: 4 x 4 processes x 400 MB = {16 * .4:.1f} GB | connections: (16 + 4 + 1) x 5 = {21 * 5}")
