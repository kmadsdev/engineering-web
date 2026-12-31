# Six famous tests in three models, or a test of your own.
# Run: python3 step4.py      or: python3 step4.py "x = 1; r1 = y | y = 1; r2 = x"
import sys
from step2 import results
from step3 import MODELS

TESTS = (                                        # name, program, the result in question, what the literature says (typed by hand)
    ("message passing", "x = 1; y = 1 | r1 = y; r2 = x", "r1=1 r2=0", "no  no  yes"),
    ("store buffering", "x = 1; r1 = y | y = 1; r2 = x", "r1=0 r2=0", "no  yes yes"),
    ("load buffering", "r1 = x; y = 1 | r2 = y; x = 1", "r1=1 r2=1", "no  no  yes"),
    ("two observers", "x = 1 | y = 1 | r1 = x; r2 = y | r3 = y; r4 = x", "r1=1 r2=0 r3=1 r4=0", "no  no  yes"),
    ("own pocket (n6)", "x = 1; r1 = x; r2 = y | y = 1; x = 2", "r1=1 r2=0 x=1", "no  yes yes"),
    ("one place", "x = 1 | x = 2 | r1 = x; r2 = x | r3 = x; r4 = x", "r1=1 r2=2 r3=2 r4=1", "no  no  no"),
)

def show(end): return " ".join(f"{k}={v}" for k, v in end)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        try: found = [results(sys.argv[1], m) for m in MODELS]
        except ValueError as problem: sys.exit(f"{problem}. Example: x = 1; r1 = y | y = 1 release; r2 = x")
        print(f"{'result':28}", *(f"{m.__name__:>11}" for m in MODELS))
        for end in sorted(found[2] | found[1]):
            print(f"{show(end):28}", *(f"{'possible' if end in f else '-':>11}" for f in found))
        sys.exit()
    print(f"{'':16} {'result in question':20}", *(f"{m.__name__:>11}" for m in MODELS))
    for name, text, wanted, book in TESTS:
        ask = {k: int(v) for k, v in (pair.split("=") for pair in wanted.split())}
        got = ["yes" if any(ask.items() <= dict(end).items() for end in results(text, m)) else "no" for m in MODELS]
        assert got == book.split(), (name, got, book)
        print(f"{name:16} {wanted:20}", *(f"{g:>11}" for g in got))
