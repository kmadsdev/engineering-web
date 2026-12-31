# Go's time.Time in memory (src/time/time.go, Go 1.27.5), built and taken apart in Python. Run: python3 gotime.py
import struct
from datetime import datetime, timezone
FLAG, MASK30 = 1 << 63, (1 << 30) - 1
DAYS_1885 = datetime(1885, 1, 1).toordinal() - 1                      # days since January 1 of year 1
TO_1885, TO_1970 = DAYS_1885 * 86400, (datetime(1970, 1, 1).toordinal() - 1) * 86400

def now(unix_ns, mono_ns):                                            # what time.Now() stores: wall and ext
    sec, ns = divmod(unix_ns, 10**9)
    return FLAG | (sec + TO_1970 - TO_1885) << 30 | ns, mono_ns
def sec1(t): return TO_1885 + (t[0] >> 30 & (1 << 33) - 1) if t[0] & FLAG else t[1]
def strip(t): return t[0] & MASK30, sec1(t)                           # Round(0), JSON, a trip to another machine
def sub(t, u):                                                        # t.Sub(u) in ms
    if t[0] & u[0] & FLAG: return (t[1] - u[1]) / 1e6
    return (sec1(t) - sec1(u)) * 1000 + ((t[0] & MASK30) - (u[0] & MASK30)) / 1e6
def show(name, t):
    print(f"{name:14s} wall {t[0]:016x}  ext {t[1]:016x}")
    print(f"{'':14s} flag {t[0] >> 63}, 33 bits {t[0] >> 30 & (1 << 33) - 1:,}, 30 bits {t[0] & MASK30:,}, ext {t[1]:,}")

noon = int(datetime(2026, 12, 23, 5, 0, 0, tzinfo=timezone.utc).timestamp()) * 10**9 + 250_000_000
start = now(noon, 12_500_000_000)                                     # the program runs for 12.5 s
end = now(noon + 200_000_000 - 1_300_000_000, 12_700_000_000)         # 200 ms later, after a step of -1,300 ms
show("start", start)
print("bytes in memory", struct.pack("<Qq", *start).hex(" "))
show("start.Round(0)", strip(start))
print(f"end.Sub(start)           {sub(end, start):8,.0f} ms")
print(f"end.Sub(start.Round(0))  {sub(end, strip(start)):8,.0f} ms")
print(f"start == start.Round(0)  {start == strip(start)}")
assert sub(end, start) == 200 and sub(end, strip(start)) == -1100
