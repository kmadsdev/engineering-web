# Step 4: Lerato's motorbike uses the same bridge, once an hour. Kenji begins two hours later than he could.
# Run: python3 step4.py 120     python3 step4.py 200     python3 step4.py 200 own
import heapq
import sys
from step2 import Lane
from step3 import BACK

RESERVE = 120                                   # minutes: two baskets behind the counter


def day(permits, own_lane=False):
    road = Lane(6, 354, room=80)
    events = [(6.0 * n, "van") for n in range(permits)]         # he sends them out one by one
    events += [(60.0 * n, "basket") for n in range(48)]
    heapq.heapify(events)
    trips = []
    while events and len(trips) < 48:
        now, what = heapq.heappop(events)
        if what == "van":
            arrival = road.send(now)
            if arrival:
                heapq.heappush(events, (arrival + BACK, "van"))
        elif own_lane:                          # waits only for the van that is on the bridge now
            trips.append(max(0.0, road.free - now) % 6 + 354)
        else:
            trips.append(road.send(now, size=0.01) - now)
    return trips


if __name__ == "__main__":
    if len(sys.argv) < 2 or not sys.argv[1].isdecimal() or not 1 <= int(sys.argv[1]) <= 200:
        sys.exit("Say how many permits, 1 to 200, and perhaps own: python3 step4.py 200 own")
    trips = day(int(sys.argv[1]), "own" in sys.argv[2:])
    late = [t for t in trips if t > trips[0] + RESERVE]
    print("hours on the way, every sixth basket:", " ".join(f"{t / 60:.1f}" for t in trips[::6]))
    print(f"{len(late)} of {len(trips)} baskets come too late for the show")
