# Step 5: seats that belong to an office. Each holds one, handed out while the cable was whole.
import step2
from step2 import SEATS, TWO, report

HELD = 1


def held_seat(office, hears, offices):          # everybody hears you: sell. Otherwise only your own seat
    share = min(HELD, (SEATS - step2.SOLD) // offices)      # only free seats can be handed out
    mine = sum(1 for ticket in office.tickets if ticket[1] == office.name)
    return hears == offices or mine < share


if __name__ == "__main__":
    assert report(held_seat, TWO) == (39, 3)
    for sold in (38, 39, 40):                   # and if fewer than three seats were free?
        step2.SOLD = sold
        print(f"{SEATS - sold} free:", end=" ")
        assert report(held_seat, TWO)[0] <= SEATS
