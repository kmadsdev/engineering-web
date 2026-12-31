# Step 3: money. The fee in whole cents, fifteen minutes to the barrier, and a payment that arrives twice.
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from step2 import Locked

TARIFF = (0, 500, 800, 1100, 1400, 1700, 2000, 2300, 2400)     # cents for 0, 1, 2 ... started hours, the last is a day
GRACE = 15 * 60                                                # seconds from the machine to the barrier
NEW_YORK = ZoneInfo("America/New_York")


def fee(start, end, tariff=TARIFF):
    """Cents for a stay. start and end are seconds since 1970, never what a wall clock shows."""
    minutes = max(0, int(end - start) // 60)                   # begun minutes are free
    days, rest = divmod(minutes, 1440)
    return days * tariff[-1] + tariff[min((rest + 59) // 60, len(tariff) - 1)]


class Paying(Locked):
    def __init__(self):
        super().__init__()
        self.tariff = TARIFF                                   # a new one is for new tickets
        self.entered, self.prices, self.paid = {}, {}, {}      # ticket -> second, ticket -> its tariff, ticket -> cents
        self.seen = {}                                         # payment -> what it said

    def park_at(self, now, size, permit=False):
        with self.lock:
            ticket = super(Locked, self).park(size, permit)
            if ticket:
                self.entered[ticket], self.prices[ticket], self.paid[ticket] = now, self.tariff, 0
            return ticket

    def due(self, ticket, now):
        return max(0, fee(self.entered[ticket], now, self.prices[ticket]) - self.paid[ticket])

    def pay(self, payment, ticket, cents):
        """True: counted, now or before. False: give the money back."""
        with self.lock:
            if payment in self.seen:
                return self.seen[payment] == (ticket, cents)   # the terminal repeats itself
            if ticket not in self.inside or cents <= 0:
                return False
            self.seen[payment] = (ticket, cents)
            self.paid[ticket] += cents
            return True

    def exit(self, ticket, now):
        """True: the barrier opens. What was due fifteen minutes ago must be paid."""
        with self.lock:
            if ticket not in self.inside or fee(self.entered[ticket], now - GRACE, self.prices[ticket]) > self.paid[ticket]:
                return False
            super(Locked, self).leave(ticket)
            return True


def test_fees():
    """Count every stay up to 49 hours minute by minute, from three evenings, and compare with fee()."""
    for evening in (datetime(2026, 6, 1, 19, 2), datetime(2026, 3, 7, 19, 2), datetime(2026, 10, 31, 19, 2)):
        start = evening.replace(tzinfo=NEW_YORK).astimezone(timezone.utc)
        closed = today = 0                                     # cents of the full days, and of the day that runs
        for minute in range(49 * 60 + 1):
            left = (start + timedelta(minutes=minute)).astimezone(NEW_YORK)       # what the clock on the wall shows
            assert fee(start.timestamp(), left.timestamp()) == closed + today, (evening, minute)
            if minute % 1440 == 0:                             # a new day begins with a new first hour
                closed, today = closed + today, 0
            if minute % 60 == 0:                               # a new hour begins: 5 dollars, then 3, never over 24
                today = min(2400, today + (300 if today else 500))
    print("3 evenings, 0 to 49 hours, minute by minute: 8,823 fees agree")


if __name__ == "__main__":
    if sys.argv[1:] == ["night"]:
        came, left = datetime(2026, 11, 1, 1, 50, tzinfo=NEW_YORK), datetime(2026, 11, 1, 1, 20, tzinfo=NEW_YORK, fold=1)
        print("clock on the wall:", (left - came).total_seconds() / 60, "minutes")
        print("real time:        ", (left.timestamp() - came.timestamp()) / 60, "minutes,", fee(came.timestamp(), left.timestamp()), "cents")
    else:
        test_fees()
        garage, hour, minute = Paying(), 3600, 60
        thabo = garage.park_at(0, 1)
        print("after 2 h 00 min:", garage.due(thabo, 2 * hour), "cents due, barrier opens:", garage.exit(thabo, 2 * hour))
        print("payment p1, sent twice:", garage.pay("p1", thabo, 800), garage.pay("p1", thabo, 800), " paid:", garage.paid[thabo])
        late = 2 * hour + 16 * minute
        print("after 2 h 16 min: barrier opens:", garage.exit(thabo, late), " due:", garage.due(thabo, late))
        print("payment p2:", garage.pay("p2", thabo, 300), " barrier opens:", garage.exit(thabo, late))
        garage.check()
