# Step 3: Teodor and his receipts. He lets only so many vans be out without one.
# Run: python3 step3.py
import heapq
from step2 import Lane

BACK = 360                                      # minutes that a receipt needs to come home


def farm(permits, days=40, road=None):
    """Vans per day, hours until the receipt is back, share of vans lost. The first half is warm-up."""
    road = road or Lane(6, 354, room=80)
    home = [(0.0, None)] * permits              # when each permit is free again, and when its van had left
    end, sold, hours, sent, lost = days * 1440, 0, 0.0, 0, 0
    heapq.heapify(home)
    while home[0][0] < end:
        now, _ = heapq.heappop(home)
        arrival = road.send(now)
        back = arrival + BACK if arrival else now + 1440        # no receipt after a day: the van is lost
        heapq.heappush(home, (back, now))
        if now >= end / 2:
            sent, lost = sent + 1, lost + (arrival is None)
            if arrival:
                sold, hours = sold + 1, hours + (back - now) / 60
    return sold / (days / 2), hours / sold, lost / sent


if __name__ == "__main__":
    print("permits   vans a day   of 240   receipt after   lost")
    for permits in (2, 20, 120, 200, 300):
        a_day, hours, lost = farm(permits)
        print(f"{permits:7} {a_day:12.0f} {a_day / 240:8.1%} {hours:13.1f} h {lost:6.1%}")
