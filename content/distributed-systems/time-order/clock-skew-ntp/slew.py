# How long does a correction take, and how far does a clock drift? Run: python3 slew.py
DAY = 86_400
print("off by       at 500 ppm (ntpd)   at 83,333 ppm (chrony)")
for ms in (50.55, 200, 1000):
    print(f"{ms:8,.2f} ms {ms/500e-6/1000:12,.1f} s {ms/83_333e-6/1000:20.2f} s")
print("\ndrift       in 64 s     in 14 h      in a day")
for ppm in (0.1, 1, 20, 200):
    print(f"{ppm:5} ppm {64*ppm/1000:8.4f} ms {14*3600*ppm/1000:9.1f} ms {DAY*ppm/1000:9.1f} ms")
print("\nbattery clock (32,768 Hz, turnover 25 C, -0.04 ppm per C squared)")
for c in (5, 25, 45):
    ppm = 0 - 0.04 * (c - 25) ** 2
    print(f"{c:3d} C {ppm:6.1f} ppm {ppm*DAY/1e6:6.2f} s a day")
assert abs(50.55e-3 / 500e-6 - 101.1) < 1e-9
