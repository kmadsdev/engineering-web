"""Answers of the exercises. Run: python3 answers.py 1   (or 2, 3, 4)"""
import math, sys

def festival(guests, hours, rush=3):
    busiest = guests / hours * rush
    grills, windows, fridges = math.ceil(busiest / 300) + 2, math.ceil(busiest / 600) + 1, math.ceil(guests * 0.1 / 100)
    euros = guests * 1 + grills * 50 + fridges * 40
    print(f"{busiest:,.0f} an hour, {grills} grills, {windows} windows, {fridges} fridges, {euros:,} euros, {euros / guests:.2f} a guest")

def photos(kb=40 + 5 * 200):
    average = 50e6 * 10 / 86400
    gb = average * kb * 730 * 3600 / 1e6
    dollars = 10240 * .09 + 40960 * .085 + 102400 * .07 + (gb - 153600) * .05
    print(f"{17000 * kb * 8 / 1e6:.0f} Gbit/s at the peak, {gb / 1000:,.0f} TB and {dollars:,.0f} dollars a month")

def combine(*estimates):
    weights = [1 / math.log(factor) ** 2 for middle, factor in estimates]        # a narrow range counts more
    middle = sum(w * math.log(m) for w, (m, f) in zip(weights, estimates)) / sum(weights)
    print(f"{math.exp(middle):.0f} machines within a factor of {math.exp(1 / math.sqrt(sum(weights))):.2f}")

def after_counting(opens=8):
    middle = 50e6 * opens / 86400 * 2.94 * 0.005 / 0.6 * 3 / 2 / 4
    doubt = math.sqrt(sum(math.log(f) ** 2 for f in (1.2, 1.5, 2)))              # users, peak and CPU stay unsure
    safe = middle * math.exp(1.2816 * doubt / 1.645)                             # 90 of 100 worlds lie below
    machines = math.ceil(safe / 3) * 3
    print(f"middle {middle:.1f}, enough in 90 of 100 worlds: {safe:.1f}, so {machines} machines instead of 123")
    print(f"saved: {(123 - machines) * 0.192 * 730:,.0f} dollars a month")

{"1": lambda: festival(8000, 4), "2": photos, "3": lambda: combine((53, 2.93), (40, 1.5)), "4": after_counting}[sys.argv[1]]()
