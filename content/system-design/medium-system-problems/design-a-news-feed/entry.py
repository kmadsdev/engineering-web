# One note of a tray in bytes, the cursor, and the time inside a post ID. Run: python3 entry.py | bluesky
import base64, datetime as dt, struct, sys
START = dt.datetime(2018, 3, 1, tzinfo=dt.timezone.utc)
def post_id(when, count, server):                         # 48 bits of time, 5 of counter, 10 for the server's number
    return (when - START) // dt.timedelta(milliseconds=1) << 15 | count << 10 | server
def when(pid): return START + dt.timedelta(milliseconds=pid >> 15)
at = dt.datetime(2026, 12, 22, 20, 0, 0, 19_000, tzinfo=dt.timezone.utc)
ana = post_id(at, 0, 5)

if len(sys.argv) == 1:
    note = struct.pack(">QII", ana, 31_787_888, 1)       # post, author, kind: 1 = photo
    print("post ID   ", ana, "=", when(ana).isoformat(timespec="milliseconds"))
    print("            made by write server", ana & 1023, "- its post number", ana >> 10 & 31, "in this millisecond")
    print("16 bytes  ", note.hex(" ", 4))
    cur = struct.pack(">Q", ana)
    print("cursor    ", base64.urlsafe_b64encode(cur).decode().rstrip("="), "= the 8 bytes of the last post shown")
    print("exact in JavaScript up to", 2 ** 53, "- this ID is larger:", ana > 2 ** 53, "- as a double it becomes", int(float(ana)))
    assert struct.unpack(">QII", note)[0] == ana and when(ana) == at
else:                                                     # the IDs of a real answer, saved on 23 December 2026
    abc = "234567abcdefghijklmnopqrstuvwxyz"
    for name, tid in (("post  ", "3n5bsz26p2h22"), ("repost", "3n5bt42kpwb2j")):
        n = 0
        for c in tid: n = n * 32 + abc.index(c)
        t = dt.datetime.fromtimestamp((n >> 10) // 1_000_000, dt.timezone.utc)
        print(name, tid, "=", t.strftime("%Y-%m-%dT%H:%M:%S") + f".{(n >> 10) % 1_000_000:06d}Z")
    print("cursor in the answer   2026-12-22T19:49:00.744Z")
