"""Check the method against a real system: WhatsApp, early 2014. Run: python3 whatsapp.py"""
import random
from ranges import guess, spread

random.seed(6)
monthly = 465e6                                        # published
daily = guess(0.7, 1.3)                                # share of them who come on a day
sent = guess(40, 2)                                    # messages each of them sends
peak = guess(3, 1.5)
day = daily * sent * monthly
second = day / 86400 * peak
for name, q, real in (("messages in a day", day, 19e9), ("in the peak second", second, 342e3)):
    low, middle, high, factor = spread(q)
    print(f"{name:20} {low:>16,.0f} {middle:>16,.0f} {high:>16,.0f}   published {real:>14,.0f}")
print(f"real peak factor: {342e3 / (19e9 / 86400):.2f}, per monthly user and day: {19e9 / monthly:.0f} messages")
