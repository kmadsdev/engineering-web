# Step 3: change one thing after the other and price the whole diagram again.
from step2 import marola, total

now = dict(marola)
SEATMAPS = 150e6 * 1.450284e-3                          # 150 million views, GB on the wire

def endpoints():
    now["NAT to the bucket"] = ("free", 300_000)
    now["NAT to the queue"] = ("endpoint", 60_000)
    return 3 * .01 * 730                                # hours of the queue's endpoint in 3 zones

def kafka():                                            # 3 zones: writers 2/3, copies 2, readers 3 x 2/3
    written = 900_000 / (2/3 + 2 + 3 * 2/3)
    now["Kafka"] = ("zones", written * (2/3 + 2) / 3)

def same_zone():                                        # three quarters of the calls that cross stay at home
    now["service calls"] = ("zones", 800_000 / 4)

def smaller():                                          # seat maps shrink to a quarter
    kind, gb = now["internet"]
    now["internet"] = (kind, gb - SEATMAPS * 3 / 4)

def cdn():                                              # 4.5 billion requests at $1 per million
    now["internet"] = ("cdn", now["internet"][1])
    return 4_500

if __name__ == "__main__":
    extra, before = 0, total(now)
    print(f"{'today':<30}{'':>17}${before:>8,.0f}")
    for name, change in [("open the endpoints", endpoints), ("Kafka: read nearby, compress", kafka),
                         ("calls stay in their zone", same_zone), ("compress the seat maps", smaller),
                         ("CDN for the internet", cdn)]:
        extra += change() or 0
        after = total(now) + extra
        print(f"{name:<30} saves ${before - after:>7,.0f}  ${after:>8,.0f}")
        before = after
