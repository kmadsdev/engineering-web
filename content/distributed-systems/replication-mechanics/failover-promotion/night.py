# The sums of the reference night: positions in the log, what is lost, what is refused.
# python3 night.py positions, python3 night.py loss, python3 night.py patroni, or all three without a word
import sys
WANT = sys.argv[1:] or ["positions", "loss", "patroni"]
RATE, SIZE, JOB, FENCE, FIRST, BACK = 5000, 2000, 100, 12, 15, 35     # writes/s, bytes of log each, writes/s of the job, seconds
T1 = 0x5A3F8210                                      # T1's record was written 0.1 s before the line was cut
cut = T1 + round(0.1 * RATE) * SIZE                  # end of L's log at 03:12:00
at = lambda p: f"{p >> 32:X}/{p & 0xFFFFFFFF:X}"
if "positions" in WANT:
    print("server | behind | log ends at | missing commits")
    for name, behind in (("L", 0), ("F1", 0.2), ("F2", 3)):
        print(f"{name:<6} | {behind:>4} s | {at(cut - round(behind * RATE) * SIZE):>11} | {round(behind * RATE):>7,}")
assert cut - 1000 * SIZE < T1 < cut                  # T1 lies in the part that F1 doesn't have
if "loss" in WANT:
    tail = round(0.2 * RATE)
    print(f"fence at {FENCE} s:    {tail:,} + {FENCE} x {JOB} = {tail + FENCE * JOB:,} commits with a yes that F1 doesn't have")
    print(f"no fence, {BACK} s:  {tail:,} + {BACK} x {JOB} = {tail + BACK * JOB:,}, and F1 has {(BACK - FIRST) * (RATE - JOB):,} that L doesn't have")
    print(f"refused in {FIRST} s:  {FIRST} x {RATE - JOB:,} = {FIRST * (RATE - JOB):,} writes")
if "patroni" in WANT:
    lag, ttl = 1 << 20, 30
    print(f"Patroni's bound:  {lag:,} + {ttl} x {RATE * SIZE:,} = {lag + ttl * RATE * SIZE:,} bytes = {(lag + ttl * RATE * SIZE) // SIZE:,} commits")
