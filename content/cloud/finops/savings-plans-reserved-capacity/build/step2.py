"""Step 2: the same question without any thinking. Try every order from 0 to 600."""
import sys
from step1 import DAYS, LIST, ORDER, best


def cost(order, sizes, rate=ORDER, price=LIST):
    """What all days cost: the order is paid every day, what's missing is bought at list price."""
    return sum(order * rate + max(0, size - order) * price for size in sizes)


if __name__ == "__main__":
    if "ward" in sys.argv:                           # a ward moves out: three of ten guests are gone
        DAYS = [round(day * 0.7) for day in DAYS]
    average = round(sum(DAYS) / len(DAYS))
    print("order      cost   thrown away")
    for order in (0, 100, 150, 200, 250, average, 300, 400):
        left = sum(max(0, order - day) for day in DAYS)
        print(f"{order:5}  {cost(order, DAYS):8.2f}  {left:6} rolls{'   <- the average day' if order == average else ''}")
    winner = min(range(601), key=lambda order: cost(order, DAYS))
    print("cheapest of all 601 orders:", winner)
    assert winner == best(DAYS, ORDER / LIST)
