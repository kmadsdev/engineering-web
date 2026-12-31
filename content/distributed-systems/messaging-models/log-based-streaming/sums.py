# The sums of the page about the reference log. Run: python3 sums.py
DAY, RATE, PARTS = 86_400, 1e9 / 86_400, 64
PEAK = 10 * RATE                                                 # 115,741 clicks/s, 116,000 on the page
per = RATE / PARTS                                              # clicks per second in one partition
print("one partition: %.2f clicks/s on average, %.0f at the peak" % (per, PEAK / PARTS))

at = 5_000_000 / per
clock = lambda s: "%02d:%02d:%02d" % (s // 3600 % 24, s // 60 % 60, s % 60)
print("click 5,000,000 is written on Monday at", clock(at))
print("bookmarks of one group: %d bytes, a state of 32 bytes for each click: %.0f GB a day, %.0f GB in 7 days" % (PARTS * 8, 32, 7 * 32))

segment = 2**30 // 1000                                         # whole clicks in a file of 1 GiB
full = segment / per
print("a file of 1 GiB holds %.0f clicks and is full after %.0f s = %.2f h" % (segment, full, full / 3600))
k = int(5_000_000 // segment)
print("click 5,000,000 lies in file %d, clicks %.0f to %.0f, full at %s" % (k + 1, k * segment, (k + 1) * segment - 1, clock((k + 1) * full)))
gone = int(7 * 3600 // full)                                    # a week later at 07:00: files whose last click is older than 7 days
print("a week later at 07:00, %d files are gone, and the oldest click is %.0f, written at %s" % (gone, gone * segment, clock(gone * full)))

for name, s in (("minute", 60), ("hour", 3600), ("7 days", 7 * DAY)):
    print("partition 12 blocked for 1 %s: %.0f clicks wait, at the peak rate %.0f" % (name, per * s, PEAK / PARTS * s) if s < DAY
          else "partition 12 blocked for %s: %.0f million clicks wait" % (name, per * s / 1e6))
for name, r in (("average", per), ("peak", PEAK / PARTS)):
    print("time for each click, if one reader does one after the other, %s: %.2f ms" % (name, 1000 / r))
print("at the peak 64 readers of 500/s fall behind by %.0f clicks a second" % (PEAK - 64 * 500))
print("6 sources and 5 targets: %d pipelines directly, %d through a log. 20 and 20: %d and %d" % (6 * 5, 6 + 5, 20 * 20, 20 + 20))
shards = -(-PEAK // 1000)
print("Kinesis at the peak: %d shards, 7 TB at 2 MB/s each in %.1f h" % (shards, 7e12 / (shards * 2e6) / 3600))
print("the whole log read once: 7 TB / 640 MB/s = %.1f h" % (7e12 / 640e6 / 3600))
assert round(at) == 27_648 and segment * 1000 <= 2**30 < (segment + 1) * 1000 and abs(per * full - segment) < 1e-6
