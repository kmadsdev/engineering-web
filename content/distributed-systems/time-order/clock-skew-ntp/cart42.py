# Two edits of cart 42, 30 ms apart, stamped by two servers. The later stamp wins.
# Run: python3 cart42.py     (simulated clocks, all times in ms, values from the page's tables)
DRIFT_PPM, GAP = 1.0, 30.0                           # B falls behind by 1 us per second, time between the edits
A_ERROR = +0.1                                       # server A is synchronized
ROOT_DISTANCE, GROWTH_PPM = 1.8, 1.1                 # B's bound at its last answer, and chrony's growth of it

def hms(ms):                                         # ms relative to 12:00:00.000
    s, us = divmod(round((ms + 12 * 3600e3) * 1000), 10**6)
    return f"{s//3600:02d}:{s//60%60:02d}:{s%60:02d}.{us:06d}"

def error(hours): return -hours * 3600e3 * DRIFT_PPM / 1e6
def bound(hours): return ROOT_DISTANCE + hours * 3600e3 * GROWTH_PPM / 1e6

if __name__ == "__main__":
    print("hours without  error of B  B's bound  stamp of milk    stamp of coupon  the cart keeps")
    print("an answer           in ms      in ms  (server A)       (server B)")
    for hours in (0, 4, 8, 9, 14, 24):
        milk, coupon = A_ERROR, GAP + error(hours)
        keeps = "milk and coupon" if coupon > milk else "milk, the coupon is gone"
        print(f"{hours:13d} {error(hours):11.1f} {bound(hours):10.1f}  {hms(milk)}  {hms(coupon)}  {keeps}")
        assert abs(error(hours)) <= bound(hours)
    turn = (GAP - A_ERROR) / 1e3 / DRIFT_PPM * 1e6 / 3600
    alarm = (5 - ROOT_DISTANCE) / 1e3 / GROWTH_PPM * 1e6 / 60
    print(f"\nthe order turns after ({GAP} - {A_ERROR}) ms / 1 ppm = {turn:.2f} h")
    print(f"the bound passes 5 ms after (5 - {ROOT_DISTANCE}) ms / 1.1 ppm = {alarm:.0f} min")
    assert abs(error(14) + 50.4) < 1e-9 and abs(bound(14) - 57.24) < 1e-9
