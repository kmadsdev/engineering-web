# The clock of the Patriot at Dhahran: a tenth cut after 23 binary places. Run: python3 patriot.py
from fractions import Fraction
tenth = Fraction(1, 10)
stored = Fraction(int(tenth * 2**23), 2**23)            # cut, not rounded
error = tenth - stored
GAO = {1: (.0034, 7), 8: (.0275, 55), 20: (.0687, 137), 48: (.1648, 330), 72: (.2472, 494), 100: (.3433, 687)}

if __name__ == "__main__":
    print(f"0.1 cut to 23 places = {float(stored):.12f}, too small by {float(error):.4g}")
    print("hours     ticks   computed: slow by   report: slow by   report: off by")
    for hours, (seconds, meters) in GAO.items():
        ticks = hours * 36_000
        slow = float(ticks * error)
        assert abs(slow - seconds) < 0.0001
        print(f"{hours:5} {ticks:9,} {slow:17.4f} s {seconds:15.4f} s {meters:14} m")
