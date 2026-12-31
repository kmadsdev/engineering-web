# What a failed trip costs, for each order of the first three steps. Run: python3 order.py [the hotel's fee]
import re
import sys
from itertools import permutations

if not all(re.fullmatch("[0-9]{1,6}", a) for a in sys.argv[1:]):
    sys.exit("usage: order.py [the hotel's fee]")
HOTEL_FEE = float(sys.argv[1]) if len(sys.argv) > 1 else 20.00
SAYS_NO = {"hotel": 1 / 200, "card": 1 / 100, "flight": 1 / 50, "hold": 1 / 100}
WAY_BACK = {"hotel": HOTEL_FEE, "card": 7.45, "flight": 200.00, "hold": 0.0}     # what a step costs when it's taken back

def loss(order):
    """The expected loss of one trip."""
    reached, spent, total = 1.0, 0.0, 0.0
    for step in order:
        total += reached * SAYS_NO[step] * spent
        reached *= 1 - SAYS_NO[step]
        spent += WAY_BACK[step]
    return total

HOLDS = [("hotel", "hold", "flight"), ("hold", "hotel", "flight"), ("hold", "flight", "hotel")]
ORDERS = sorted([*permutations(["hotel", "card", "flight"]), *HOLDS], key=loss)
if __name__ == "__main__":
    print("order of the steps            lost per 1,000 trips")
    for order in ORDERS:
        print(f"{' -> '.join(order):28} {1000 * loss(order):10,.2f}")
    def index(step):           # what the way back costs, times the chance of a yes, by the chance of a no
        return WAY_BACK[step] * (1 - SAYS_NO[step]) / SAYS_NO[step]
    assert min(permutations(["hotel", "card", "flight"]), key=loss) == tuple(sorted(["hotel", "card", "flight"], key=index))
    if HOTEL_FEE == 20:        # by hand: 1 card in 100 refused after the hotel, 1 flight in 50 after both
        assert abs(loss(("hotel", "card", "flight")) - (0.995 * 0.01 * 20 + 0.995 * 0.99 * 0.02 * 27.45)) < 1e-9
