# Step 3: one address, many spellings. Then the column with 15 characters.
# Run: python3 step3.py, or python3 step3.py cut
import sys
from step1 import read, show

SPELLINGS = ["2001:db8:20::5c2a:91ff", "2001:DB8:20::5C2A:91FF", "2001:0db8:0020::5c2a:91ff",
             "2001:db8:20:0:0:0:5c2a:91ff", "2001:db8:20::0:5c2a:91ff", "2001:db8:20::92.42.145.255"]

def compare():
    print("as text:   ", len(set(SPELLINGS)), "different visitors")
    print("as numbers:", len({read(s) for s in SPELLINGS}), "visitor,", show(*read(SPELLINGS[0])))

def cut():
    for text in ["198.51.100.80", "255.255.255.255", "2001:db8:20::10", "2001:db8:20::5c2a:91ff",
                 "2001:db8:20:4:8d1f:5c2a:91ff:3e07"]:
        stored = text[:15]                      # a column VARCHAR(15) that cuts silently
        try:
            verdict = "right" if read(stored) == read(text) else "WRONG: a valid address of somebody else"
        except ValueError:
            verdict = "broken: no address at all"
        print("%-34s %2d -> %-15s %s" % (text, len(text), stored, verdict))

if __name__ == "__main__":
    cut() if sys.argv[1:] == ["cut"] else compare()
