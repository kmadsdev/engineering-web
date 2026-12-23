"""Which part of the hosts still has room for a machine of half a host?
Run: python3 packing.py         60 hosts with 48 slots, small machines come and go."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent / "build"))
from step5 import pack
LEVELS = [30, 40, 50, 60, 70, 80, 85, 90]

def share(rule, level):
    return sum(f >= 24 for f in pack(rule, target=level / 100)) / 60

def main():
    print("slots used   emptiest first   fullest first")
    for level in LEVELS:
        print(f"{level:>8} % {share(max, level):>14.0%} {share(min, level):>15.0%}")

if __name__ == "__main__":
    main()
