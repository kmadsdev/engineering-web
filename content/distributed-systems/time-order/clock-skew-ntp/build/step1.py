# Step 1: two towers, two clocks, two wills. Nothing is measured yet.
class Clock:
    def __init__(self, ahead, ppm=0):                 # seconds ahead of the right time, and its drift
        self.ahead, self.ppm = ahead, ppm
    def read(self, true_time):                        # what the clock shows at a moment that nobody sees
        return true_time + self.ahead + true_time * self.ppm / 1e6

upper = Clock(ahead=0.0001)                           # server A, 0.1 ms ahead
lower = Clock(ahead=0, ppm=-1)                        # server B, loses 1 us in each second

for hours in (0, 8, 9, 14):
    now = hours * 3600.0                              # B had the right time at 0
    milk = upper.read(now)
    coupon = lower.read(now + 0.030)                  # 30 ms later, on the other server
    winner = "coupon, the later one" if coupon > milk else "milk, the earlier one"
    print(f"after {hours:2d} h: coupon's stamp minus milk's stamp = {(coupon - milk) * 1000:6.1f} ms, the newest stamp has the {winner}")
